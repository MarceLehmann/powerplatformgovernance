// Fremdkanaele in eigene Playlists uebernehmen (Marcel 20.12.2026): neue Videos der Kanaele aus publish.json
// "playlistFeeds" landen oben in der Ziel-Playlist auf PowerPlatformTip. Bereits enthaltene werden uebersprungen.
// Aufruf: node playlist-sync.mjs [--apply]. Secrets (nie ausgeben): YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const cfg = JSON.parse(fs.readFileSync(path.join(here, 'publish.json'), 'utf8'));
const apply = process.argv.includes('--apply');
const API = 'https://www.googleapis.com/youtube/v3/';

async function accessToken() {
  const { YT_CLIENT_ID: id, YT_CLIENT_SECRET: secret, YT_REFRESH_TOKEN: refresh } = process.env;
  if (!id || !secret || !refresh) throw new Error('YT_CLIENT_ID, YT_CLIENT_SECRET oder YT_REFRESH_TOKEN fehlt');
  const r = await fetch('https://oauth2.googleapis.com/token', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({ client_id: id, client_secret: secret, refresh_token: refresh, grant_type: 'refresh_token' }) });
  const j = await r.json();
  if (!j.access_token) throw new Error('OAuth fehlgeschlagen: ' + (j.error || r.status));
  return j.access_token;
}
async function yt(tok, url, init = {}) {
  const r = await fetch(url.startsWith('http') ? url : API + url, { ...init, headers: { Authorization: 'Bearer ' + tok, ...(init.headers || {}) } });
  if (!r.ok) throw new Error(`YouTube ${r.status}: ${(await r.text()).slice(0, 300)}`);
  return r.json();
}
async function allItems(tok, playlistId) {
  const out = [];
  let page = '';
  do {
    const j = await yt(tok, `playlistItems?part=contentDetails,snippet&maxResults=50&playlistId=${playlistId}${page ? '&pageToken=' + page : ''}`);
    out.push(...j.items);
    page = j.nextPageToken || '';
  } while (page);
  return out;
}

const feeds = cfg.playlistFeeds || [];
if (!feeds.length) { console.log('Keine playlistFeeds in publish.json.'); process.exit(0); }
const tok = await accessToken();
for (const f of feeds) {
  const have = new Set((await allItems(tok, f.playlist)).map((i) => i.contentDetails.videoId));
  const uploads = 'UU' + f.channelId.slice(2);
  const vids = (await allItems(tok, uploads))
    .filter((i) => (i.contentDetails.videoPublishedAt || '') >= (f.since || ''))
    // Gleiche Folge erscheint doppelt (Video und Podcast-Kopie): titleMatch waehlt eine Fassung.
    .filter((i) => !f.titleMatch || new RegExp(f.titleMatch).test(i.snippet.title))
    .sort((a, b) => (a.contentDetails.videoPublishedAt || '').localeCompare(b.contentDetails.videoPublishedAt || ''));
  let added = 0;
  for (const v of vids) {
    const id = v.contentDetails.videoId;
    if (have.has(id)) continue;
    console.log(`${f.name || f.channelId}: ${id} ${v.snippet.title} ${apply ? 'einfuegen' : '(Trockenlauf)'}`);
    if (apply) {
      await yt(tok, 'playlistItems?part=snippet', { method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ snippet: { playlistId: f.playlist, position: 0, resourceId: { kind: 'youtube#video', videoId: id } } }) });
    }
    added++;
  }
  console.log(`${f.name || f.channelId} -> ${f.playlist}: ${added} neu, ${have.size} schon drin`);
}
