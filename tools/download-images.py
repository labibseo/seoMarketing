#!/usr/bin/env python3
"""ينزّل صور المشاريع من موقعك القديم (Base44) إلى مجلد images/works
حتى يصبح موقعك مستقلاً تماماً. شغّله على جهازك (يحتاج إنترنت):
    python3 download-images.py
"""
import os, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = "https://media.base44.com/images/public/6ac108dae5097feb6ee6a508/"
FILES = {1:"fb62f35d7_generated_image.png",2:"144963dc5_generated_image.png",3:"3e3e53cc0_generated_image.png",
         4:"72f35b472_generated_image.png",5:"4daf66f69_generated_image.png"}
out = os.path.join(ROOT, "images", "works"); os.makedirs(out, exist_ok=True)
# أغلفة المشاريع 6-9 من مواقعها
OTHER = {6:"https://digitalcarksa.com/public/storage/dbt-alsor-4-520x380.png",
         7:"https://www.digitalcar.sa/images/og/default-og.png",
         8:"https://www.dominos.sa/assets/2026.1207.3/assets/build/images/promo/dominos_social_logo.jpg",
         9:"https://www.romarestaurants.com/images/0F3A1854.jpg"}
URLS = {**{i: B + f for i, f in FILES.items()}, **OTHER}
for i, f in URLS.items():
    dest = os.path.join(out, f"work-{i}.png")
    try:
        req = urllib.request.Request(f, headers={"User-Agent": "Mozilla/5.0"})
        open(dest, "wb").write(urllib.request.urlopen(req, timeout=30).read())
        print("✓", dest)
    except Exception as ex:
        print("✗ فشل", f, ex)
