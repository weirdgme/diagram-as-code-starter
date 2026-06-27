#!/usr/bin/env python3
# Render diagram-template.html -> diagram.png with headless Chromium.
# Setup once:  pip install playwright  &&  playwright install chromium
# Run:         python3 render.py
import os
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "diagram-template.html")
OUT = os.path.join(HERE, "diagram.png")

with sync_playwright() as p:
    b = p.chromium.launch()
    # device_scale_factor=2 renders at 2x so text/logos stay crisp
    pg = b.new_page(viewport={"width": 1100, "height": 600}, device_scale_factor=2)
    pg.goto("file://" + SRC)
    pg.wait_for_timeout(1500)          # let the CDN logos load
    pg.locator("svg").screenshot(path=OUT)
    b.close()
print("wrote", OUT)
