"""Turns the blog pack (pandoc HTML of the .docx) into journal.json for build.py."""
import re, json, sys, html
src = open(sys.argv[1], encoding='utf-8').read()
parts = [p for p in re.split(r'(?=<h1)', src) if 'SEO field' in p]
txt = lambda s: html.unescape(re.sub(r'<[^>]+>', '', s)).strip()
posts = []
for p in parts:
    title = txt(re.search(r'<h1[^>]*>(.*?)</h1>', p, re.S).group(1))
    seo = dict((txt(a), txt(b)) for a, b in re.findall(r'<tr[^>]*>\s*<td>(.*?)</td>\s*<td>(.*?)</td>\s*</tr>', p[:p.find('</table>')], re.S))
    strip_n = lambda s: re.sub(r'\s*\(\d+ chars\)$', '', s)
    slug = seo['Slug'].split('/')[-1]
    # photo slots: alt, caption, filename
    photos = []
    for m in re.finditer(r'<p><img[^>]*alt="([^"]*)"[^>]*/></p>\s*<p><em>(.*?)</em></p>\s*<table>.*?<th>([^<]*\.webp)</th>.*?</table>(?:\s*<p><strong>[^<]*source[^<]*</strong>.*?</p>)?', p, re.S):
        photos.append({'alt': html.unescape(m.group(1)), 'caption': txt(m.group(2)), 'file': m.group(3).strip()})
    body = p[p.find('</table>') + 8:]
    n = [0]
    def slot(m):
        n[0] += 1
        return '' if n[0] == 1 else '<!--photo-->'      # first photo is the hero
    body = re.sub(r'<p><img[^>]*/></p>\s*<p><em>.*?</em></p>\s*<table>.*?</table>(?:\s*<p><strong>[^<]*source[^<]*</strong>.*?</p>)?', slot, body, flags=re.S)
    links = re.findall(r'<li><p>“(.*?)” → (/[^<\s]*)</p></li>', body)
    cut = re.search(r'<h2 id="internal-links-to-add[^"]*">', body)
    assert cut, title
    body = body[:cut.start()]
    body = body.replace('<p><em>Publish visibly on the page and mark up with FAQPage schema, word for word.</em></p>', '')
    body = re.sub(r'<colgroup>.*?</colgroup>', '', body, flags=re.S)
    body = re.sub(r' class="(header|odd|even)"', '', body)
    body = re.sub(r'</?u>', '', body)
    body = re.sub(r'<(/?)strong>', r'<\1b>', body) if False else body
    faq = [(txt(q), txt(a)) for q, a in re.findall(r'<h3[^>]*>(.*?)</h3>\s*<p>(.*?)</p>', body[body.find('frequently-asked-questions'):], re.S)]
    posts.append({'slug': slug, 'title': title, 'meta_title': strip_n(seo['Meta title']), 'desc': strip_n(seo['Meta description']),
                  'keyword': seo['Target keyword'], 'photos': photos, 'links': links, 'faq': faq, 'body': body.strip()})
# site edits: the founder's CV belongs in the bank plan, not on the site
for x in posts:
    if x['slug'] == 'the-hedgehog-story-what-jijo-means':
        a = x['body'].find('<h2 id="where-we-come-from">'); b = x['body'].find('<h2', a + 10)
        assert a > 0 and b > a
        cut = x['body'][a:b]
        x['body'] = x['body'][:a] + ('<!--photo-->' if '<!--photo-->' in cut else '') + x['body'][b:]
        x['desc'] = 'Jijo means hedgehog. Founder Mehmet Aslan on slow brewing, Turkish pastries and building a small, warm café for its neighbourhood in London.'
        for a_, b_ in [
            ('means hedgehog in Kurdish. That is', 'means hedgehog. That is'),
            (' In Kurdish it is written jîjo. We chose the simple spelling for the sign and the cup, but the meaning travels with it.', ' We kept the spelling simple for the sign and the cup, and the meaning travels with it.'),
            ('Jijo, written jîjo in Kurdish, means hedgehog.', 'Jijo means hedgehog.'),
        ]:
            assert a_ in x['body'], a_
            x['body'] = x['body'].replace(a_, b_)
        x['photos'][0]['caption'] = 'Jijo means hedgehog: small, unhurried, paying attention.'
    if x['slug'] == 'flat-white-vs-latte-vs-cappuccino':   # its first cover now heads the Menu page
        x['photos'][0] = {'alt': 'Barista steaming milk into silky microfoam for a flat white at the espresso machine',
                          'caption': 'Milk texture, not the name on the menu, is what separates the three drinks.',
                          'file': 'steaming-milk-flat-white-microfoam.webp'}
for x in posts:
    x['faq'] = [(q, a.replace('Jijo, written jîjo in Kurdish, means hedgehog.', 'Jijo means hedgehog.')) for q, a in x['faq']]
json.dump(posts, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for x in posts: print(x['slug'], len(x['photos']), len(x['faq']), len(x['links']), len(x['body']))
