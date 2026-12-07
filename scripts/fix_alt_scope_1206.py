import json, base64, urllib.request
from pathlib import Path
ROOT = Path('/root/editorial-factory')
SLUG = 'your-99-99-scope-sees-the-wall-first'
MEDIA = 531
ROW = '75aa86d8-d4de-46ed-8cf5-46bf3325090a'
NEW_ALT = (
           "A black inspection-camera cable drops from a hand-held monitor through a drywall cutout into a dark wall cavity between two studs.")
NEW_CAP = ("The $99 Scope Wins The Drywall Inspection: A wall bay is a straight drop — reach and a "
           "second lens win it, not a $499 joystick.")
env = {}
for line in (ROOT/'.env').read_text().splitlines():
    if '=' in line and not line.strip().startswith('#'):
        k, v = line.split('=', 1); env[k.strip()] = v.strip().strip('"').strip("'")
side_path = ROOT/'context/assets/illustrations'/SLUG/'featured.json'
side = json.loads(side_path.read_text())
side['alt_text'] = NEW_ALT; side['caption'] = NEW_CAP
side['revision'] = int(side.get('revision',1))+1
side_path.write_text(json.dumps(side, indent=2, ensure_ascii=False)+"\n")
print('sidecar revision', side['revision'])
for path in [ROOT/'published'/f'2026-12-06_{SLUG}.md', ROOT/'context/drafts'/f'2026-12-06_{SLUG}_final.md']:
    lines = path.read_text().splitlines(keepends=True)
    for i,line in enumerate(lines):
        if line.startswith('image_alt:'): lines[i] = f'image_alt: "{NEW_ALT}"\n'
        if line.startswith('image_caption:'): lines[i] = f'image_caption: "{NEW_CAP}"\n'
    path.write_text(''.join(lines)); print('patched', path.name)
auth = base64.b64encode(f"{env['WP_WELLROOST_USER']}:{env['WP_WELLROOST_APP_PASSWORD']}".encode()).decode() \
    if 'WP_WELLROOST_USER' in env else base64.b64encode(f"{env['WP_USER']}:{env['WP_APP_PASSWORD']}".encode()).decode()
req = urllib.request.Request(f"https://cms.wellroost.com/wp-json/wp/v2/media/{MEDIA}",
    data=json.dumps({"alt_text": NEW_ALT, "caption": NEW_CAP}).encode(),
    headers={"Authorization": f"Basic {auth}", "Content-Type":"application/json"}, method="POST")
resp = json.load(urllib.request.urlopen(req, timeout=60))
print('media alt ->', resp['alt_text'])
url = env['SUPABASE_URL'].rstrip('/'); key = env['SUPABASE_SERVICE_ROLE_KEY']
req = urllib.request.Request(f"{url}/rest/v1/articles?id=eq.{ROW}&select=metadata",
    headers={"apikey": key, "Authorization": f"Bearer {key}"})
meta = json.load(urllib.request.urlopen(req, timeout=45))[0]['metadata'] or {}
meta.setdefault('illustration', {})['alt_text'] = NEW_ALT
meta.setdefault('illustration', {})['caption'] = NEW_CAP
meta.setdefault('wordpress', {})['media_alt'] = NEW_ALT
req = urllib.request.Request(f"{url}/rest/v1/articles?id=eq.{ROW}",
    data=json.dumps({"metadata": meta}).encode(),
    headers={"apikey": key, "Authorization": f"Bearer {key}", "Content-Type":"application/json", "Prefer":"return=minimal"}, method="PATCH")
urllib.request.urlopen(req, timeout=45); print('supabase row patched')
