"""অ্যাপ বানানো: dist-app/ = app/ (খোলস) + প্রতিটা organ পেজ dist-app/<id>/ (নতুন viewer সহ)।
ব্যবহার: python tools/make_app.py
তারপর dist-app/ যেকোনো স্ট্যাটিক হোস্টে (Cloudflare Pages, Firebase Hosting) তোলা যায়; লোকাল পরীক্ষা: cd dist-app && python -m http.server
Embryo stage 18 ডেমো (Azkue, CC BY-NC-ND) অ্যাপে নেই, কারণ license বাণিজ্যিক ব্যবহার দেয় না।"""
import os, re, shutil, subprocess, sys
root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
out = os.path.join(root, 'dist-app')
cat = open(os.path.join(root, 'app', 'catalog.js'), encoding='utf-8').read()
ids = re.findall(r"\{ id: '([a-z0-9-]+)', t: '[^']*', s: '", cat)
shutil.rmtree(out, ignore_errors=True)
shutil.copytree(os.path.join(root, 'app'), out)
for i in ids:
    subprocess.run([sys.executable, os.path.join(root, 'tools', 'make_artifact.py'), i], check=True, stdout=subprocess.DEVNULL)
    shutil.copytree(os.path.join(root, 'dist', i), os.path.join(out, i))
miss = [i for i in ids if not os.path.exists(os.path.join(out, 'thumbs', i + '.jpg'))]
size = sum(os.path.getsize(os.path.join(dp, f)) for dp, _, fs in os.walk(out) for f in fs)
print(f'{len(ids)}টা পেজ, মোট {size / 1e6:.1f} MB', '| thumb নেই:', miss or 'সব আছে')
