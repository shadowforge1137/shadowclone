#!/usr/bin/env python3
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 💀 SHADOWCLONE V1.0 - WEB CLONER TOOL 💀
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# FITUR: Copy index.html, CSS, JS, gambar dari website
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

import requests
import os
import re
from urllib.parse import urljoin, urlparse

# ===================== WARNA =====================
R = "\033[91m"
G = "\033[92m"
Y = "\033[93m"
C = "\033[96m"
W = "\033[97m"
B = "\033[1m"

# ===================== INPUT =====================
url = input(f"{C}🌐 Masukkan URL target: {W}").strip()
if not url.startswith("http"):
    url = "https://" + url

# ===================== BANNER =====================
print(f"""
{C}{B}
╔══════════════════════════════════════════════════════════════════╗
║  💀 SHADOWCLONE V1.0 - WEB CLONER 💀                             ║
╠══════════════════════════════════════════════════════════════════╣
║  🎯 TARGET: {url}
║  📡 STATUS: CLONING...
╚══════════════════════════════════════════════════════════════════╝
{W}
""")

# ===================== BUAT FOLDER =====================
domain = urlparse(url).netloc.replace("www.", "")
folder = f"clone_{domain}"
os.makedirs(folder, exist_ok=True)
print(f"{G}✅ Folder: {folder}/{W}")

# ===================== DOWNLOAD HTML =====================
print(f"{Y}[*] Downloading index.html...{W}")
try:
    r = requests.get(url, timeout=10, verify=False)
    html = r.text
    with open(f"{folder}/index.html", "w", encoding="utf-8") as f:
        f.write(html)
    print(f"{G}✅ index.html saved{W}")
except Exception as e:
    print(f"{R}❌ Gagal: {e}{W}")
    exit()

# ===================== CARI & DOWNLOAD CSS =====================
print(f"{Y}[*] Looking for CSS...{W}")
css_links = re.findall(r'href=[\'"]([^\'"]+\.css[^\'"]*)[\'"]', html)
css_links += re.findall(r'link.*?href=[\'"]([^\'"]+\.css[^\'"]*)[\'"]', html)

for i, css_url in enumerate(css_links):
    try:
        full_url = urljoin(url, css_url)
        r = requests.get(full_url, timeout=10, verify=False)
        filename = f"style_{i+1}.css" if i > 0 else "style.css"
        with open(f"{folder}/{filename}", "w", encoding="utf-8") as f:
            f.write(r.text)
        print(f"{G}✅ {filename}{W}")
    except:
        print(f"{R}❌ Gagal: {css_url[:50]}{W}")

# ===================== CARI & DOWNLOAD JS =====================
print(f"{Y}[*] Looking for JavaScript...{W}")
js_links = re.findall(r'src=[\'"]([^\'"]+\.js[^\'"]*)[\'"]', html)

for i, js_url in enumerate(js_links):
    try:
        full_url = urljoin(url, js_url)
        r = requests.get(full_url, timeout=10, verify=False)
        filename = f"script_{i+1}.js" if i > 0 else "script.js"
        with open(f"{folder}/{filename}", "w", encoding="utf-8") as f:
            f.write(r.text)
        print(f"{G}✅ {filename}{W}")
    except:
        print(f"{R}❌ Gagal: {js_url[:50]}{W}")

# ===================== CARI & DOWNLOAD GAMBAR =====================
print(f"{Y}[*] Looking for images...{W}")
img_links = re.findall(r'src=[\'"]([^\'"]+\.(png|jpg|jpeg|gif|svg|webp)[^\'"]*)[\'"]', html, re.I)

for i, (img_url, ext) in enumerate(img_links):
    try:
        full_url = urljoin(url, img_url)
        r = requests.get(full_url, timeout=10, verify=False)
        filename = f"img_{i+1}.{ext}"
        with open(f"{folder}/{filename}", "wb") as f:
            f.write(r.content)
        print(f"{G}✅ {filename}{W}")
    except:
        print(f"{R}❌ Gagal: {img_url[:50]}{W}")

# ===================== SELESAI =====================
print(f"""
{G}{B}
╔══════════════════════════════════════════════════════════════════╗
║  ✅ CLONING SELESAI!                                              ║
╠══════════════════════════════════════════════════════════════════╣
║  📁 Folder: {folder}/
║  🎯 Target: {url}
╚══════════════════════════════════════════════════════════════════╝
{W}
""")