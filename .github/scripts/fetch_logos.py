# One-time: download each school logo listed in site-test/assets/logos/index.js,
# shrink it to max 120x120, save as WebP next to it, and point index.js at the local file.
# A logo that fails keeps its old web address.
import json, re, subprocess, time, urllib.request, os
D = 'site-test/assets/logos'
src = open(f'{D}/index.js', encoding='utf-8').read()
m = json.loads(re.search(r'window\.US_LOGOS=(\{.*\});', src, re.S).group(1))
out, ok, bad = {}, 0, []
for slug, url in m.items():
    if not url.startswith('http'):
        out[slug] = url; continue
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'UniSmartLogoFetch/1.0 (github actions; one-time)'})
        data = urllib.request.urlopen(req, timeout=30).read()
        open('/tmp/in', 'wb').write(data)
        subprocess.run(['convert', '/tmp/in[0]', '-background', 'none', '-resize', '120x120>', '-strip', '/tmp/out.png'], check=True, capture_output=True)
        subprocess.run(['cwebp', '-quiet', '-q', '82', '-alpha_q', '90', '/tmp/out.png', '-o', f'{D}/{slug}.webp'], check=True, capture_output=True)
        out[slug] = 'webp'; ok += 1
    except Exception as e:
        out[slug] = url; bad.append(slug)
    time.sleep(0.4)
open(f'{D}/index.js', 'w', encoding='utf-8').write(
    "/* school logos: saved here as small WebP (max 120px); a few still load from the web. 22 Dec. Missing ones show an initials badge. */\n"
    "window.US_LOGOS=" + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + ";\n")
print('saved', ok, 'failed', len(bad), bad)
