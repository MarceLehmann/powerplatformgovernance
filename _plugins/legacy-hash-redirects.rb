# Weiterleitungen fuer alte Kennungs-Adressen kuratierter Beitraege.
#
# tools/migrate-curated-slugs.rb hat kuratierte Beitraege von /<lang>/posts/<curation_id>/
# auf /<lang>/posts/<slug>-<curation_id[0,8]>/ umbenannt, ohne die alten Adressen
# weiterzuleiten. Google meldet sie seither als 404 (Search Console, 26.12.2026).
# Dieser Generator erzeugt beim Build fuer jeden Beitrag mit curation_id eine
# Weiterleitungsseite unter der alten Adresse (Layout redirect, noindex, nicht in der
# Sitemap), sofern dort nicht schon eine Seite liegt (z. B. die Dateien in redirects/).
# Neue Beitraege aus tools/publish-curation.rb sind damit automatisch abgedeckt.

module LegacyHashRedirects
  class Generator < Jekyll::Generator
    safe true
    priority :lowest

    HASH = /\A[0-9a-f]{24}\z/

    def generate(site)
      taken = {}
      site.pages.each { |p| taken[p.url] = true }
      site.posts.docs.each { |d| taken[d.url] = true }
      base = site.config['url'].to_s.chomp('/')
      added = 0

      site.posts.docs.each do |post|
        id = post.data['curation_id'].to_s
        lang = post.data['lang'].to_s
        next unless id.match?(HASH) && %w[en de].include?(lang)

        old_url = "/#{lang}/posts/#{id}/"
        next if post.url == old_url || taken[old_url]

        target = "#{base}#{post.url}"
        page = Jekyll::PageWithoutAFile.new(site, site.source, old_url.delete_prefix('/'), 'index.html')
        page.content = ''
        page.data.merge!(
          'layout' => 'redirect',
          'permalink' => old_url,
          'redirect_to' => target,
          'canonical_url' => target,
          'title' => post.data['title'],
          'description' => post.data['description'],
          'lang' => lang,
          'robots' => 'noindex, follow',
          'sitemap' => false
        )
        site.pages << page
        taken[old_url] = true
        added += 1
      end

      Jekyll.logger.info 'LegacyHashRedirects:', "#{added} Weiterleitungen erzeugt"
    end
  end
end
