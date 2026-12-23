#!/usr/bin/env python3
"""Voice narration/narration.md, one clip per '## <id>' section, with Ava (Premium) through macOS `say`.

Writes media/narration/<id>.m4a and narration.js (each clip's length in seconds, for the app's play
mode). A clip is remade only when its text changed. Usage: python3 tools/narrate.py
"""
import hashlib, json, os, re, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'narration', 'narration.md')
OUT = os.path.join(ROOT, 'media', 'narration')
JS = os.path.join(ROOT, 'narration.js')
VOICE = 'Ava (Premium)'


def sections(text):
    """The '## id' sections, each as plain text with its line breaks joined."""
    out = {}
    for m in re.finditer(r'^## (\S+)\n(.*?)(?=^## |\Z)', text, re.S | re.M):
        body = re.sub(r'\s*\n\s*', ' ', m.group(2).strip())
        body = re.sub(r' {2,}', ' ', body)
        out[m.group(1)] = body
    return out


def seconds(path):
    info = subprocess.run(['afinfo', path], capture_output=True, text=True, check=True).stdout
    return round(float(re.search(r'estimated duration: ([\d.]+)', info).group(1)), 2)


def main():
    os.makedirs(OUT, exist_ok=True)
    meta_path = os.path.join(OUT, 'clips.json')
    meta = json.load(open(meta_path)) if os.path.exists(meta_path) else {}
    if isinstance(meta, list):   # the old format, from the earlier script
        meta = {}
    clips = {}
    for key, body in sections(open(SRC, encoding='utf-8').read()).items():
        h = hashlib.sha1(body.encode()).hexdigest()[:12]
        m4a = os.path.join(OUT, key + '.m4a')
        # Remade when its text changed, or missing; a clip with no record yet (a run cut short) is kept.
        if (key in meta and meta[key]['hash'] != h) or not os.path.exists(m4a):
            with tempfile.TemporaryDirectory() as d:
                aiff, txt = os.path.join(d, 'a.aiff'), os.path.join(d, 'a.txt')
                open(txt, 'w', encoding='utf-8').write(body)
                subprocess.run(['say', '-v', VOICE, '-f', txt, '-o', aiff], check=True, timeout=180)   # say can hang; rerun to resume
                subprocess.run(['afconvert', '-f', 'm4af', '-d', 'aac', '-b', '64000', '-c', '1', aiff, m4a], check=True)
            print('voiced', key, file=sys.stderr)
        clips[key] = {'hash': h, 'sec': seconds(m4a)}
        json.dump(dict(meta, **clips), open(meta_path, 'w'), indent=1)   # kept as it goes, so a rerun resumes
    json.dump(clips, open(meta_path, 'w'), indent=1)
    with open(JS, 'w') as f:
        f.write('// Built by tools/narrate.py from narration/narration.md. Do not edit.\n')
        f.write('window.NARRATION = ' + json.dumps({k: v['sec'] for k, v in clips.items()}) + ';\n')
    total = sum(v['sec'] for v in clips.values())
    print('%d clips, %.1f minutes' % (len(clips), total / 60))


if __name__ == '__main__':
    main()
