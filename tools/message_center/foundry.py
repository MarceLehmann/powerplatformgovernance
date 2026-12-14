#!/usr/bin/env python3
"""Kleiner Foundry-Client fuer das Importskript (Marcels eigenes Azure AI Foundry).

Auth nur per Entra-Token (`az account get-access-token`), nie ein API-Schluessel. Jeder echte HTTP-Versuch
(auch Wiederholungen) zaehlt gegen den Deckel. Kosten aus dem Antwortfeld usage mal Preis je Deployment.
Muster: .agent/scripts/foundry_review.py und foundry_modelle.py im Workspace ArbeitenMarcel.
"""
import json
import subprocess
import threading
import time
import urllib.error
import urllib.request

ENDPOINT = "https://foundry-10k.cognitiveservices.azure.com"
PREIS = {  # USD je 1 Mio. Token (rein, raus), Stand foundry_modelle.py 13.12.2026
    "gpt-62-sol": (2.4, 12.0),
    "gpt-62-astra": (8.0, 40.0),
}


class Deckel(Exception):
    pass


class Foundry:
    def __init__(self, cap):
        self.cap = cap
        self.lock = threading.Lock()
        self.versuche = 0
        self.stats = {}  # dep -> dict(calls, rein, raus, kosten)
        self._tok = None
        self._bis = 0

    def _token(self):
        with self.lock:
            if self._tok and time.time() + 300 < self._bis:
                return self._tok
            r = subprocess.run("az account get-access-token --resource https://cognitiveservices.azure.com -o json",
                               capture_output=True, text=True, shell=True, timeout=400)
            if r.returncode:
                raise RuntimeError("Kein Entra-Token (az account get-access-token fehlgeschlagen)")
            d = json.loads(r.stdout)
            self._tok = d["accessToken"].strip()
            self._bis = int(d.get("expires_on") or (time.time() + 1800))
            return self._tok

    def _zaehle(self):
        with self.lock:
            if self.versuche >= self.cap:
                raise Deckel("Foundry-Deckel von %d Versuchen erreicht" % self.cap)
            self.versuche += 1

    def chat(self, dep, system, user, max_tokens=6000, effort="low", timeout=300, json_mode=True):
        """Gibt (text, usage) zurueck. Wiederholt bei 429, 5xx und Timeout bis zu 3 Mal (jeder Versuch zaehlt)."""
        body = {"model": dep, "max_completion_tokens": max_tokens,
                "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}
        if effort:
            body["reasoning_effort"] = effort
        if json_mode:
            body["response_format"] = {"type": "json_object"}
        last = None
        for versuch in range(4):
            tok = self._token()  # Token zuerst holen: ein haengendes az zaehlt nicht gegen den Deckel
            self._zaehle()
            req = urllib.request.Request(ENDPOINT + "/openai/v1/chat/completions", json.dumps(body).encode(),
                                         {"Content-Type": "application/json", "Authorization": "Bearer " + tok})
            try:
                with urllib.request.urlopen(req, timeout=timeout) as r:
                    d = json.load(r)
            except urllib.error.HTTPError as e:
                detail = ""
                try:
                    detail = e.read().decode("utf-8", "replace")[:300]
                except Exception:
                    pass
                last = "HTTP %s %s" % (e.code, detail)
                if e.code == 400 and "reasoning_effort" in detail and "reasoning_effort" in body:
                    body.pop("reasoning_effort")
                    continue
                if e.code == 400 and "response_format" in detail and "response_format" in body:
                    body.pop("response_format")
                    continue
                if e.code in (429, 500, 502, 503, 504):
                    time.sleep(5 * (versuch + 1))
                    continue
                raise RuntimeError(last)
            except (TimeoutError, urllib.error.URLError, OSError) as e:
                last = "Netz/Timeout: %s" % e
                time.sleep(3)
                continue
            u = d.get("usage") or {}
            rein, raus = u.get("prompt_tokens", 0), u.get("completion_tokens", 0)
            p = PREIS.get(dep)
            kosten = (rein * p[0] + raus * p[1]) / 1e6 if p else 0.0
            with self.lock:
                s = self.stats.setdefault(dep, {"calls": 0, "rein": 0, "raus": 0, "kosten_usd": 0.0})
                s["calls"] += 1
                s["rein"] += rein
                s["raus"] += raus
                s["kosten_usd"] += kosten
            ch = (d.get("choices") or [{}])[0]
            text = (ch.get("message") or {}).get("content") or ""
            if not text.strip():
                last = "leere Antwort (finish_reason=%s)" % ch.get("finish_reason")
                max_tokens = int(max_tokens * 1.5)
                body["max_completion_tokens"] = max_tokens
                continue
            return text, u
        raise RuntimeError("Foundry fehlgeschlagen: %s" % last)

    def report(self):
        tot = sum(s["kosten_usd"] for s in self.stats.values())
        return {"http_versuche": self.versuche, "deckel": self.cap, "je_deployment": self.stats,
                "kosten_usd_geschaetzt": round(tot, 3)}
