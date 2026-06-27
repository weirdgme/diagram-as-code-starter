# diagram-as-code starter

Homelab / infrastructure diagrams as **hand-coded SVG rendered to PNG**. No drag-and-drop app: you get full control of the layout, real service logos, and a file you can keep in git and regenerate whenever your setup changes.

![preview](preview.png)

## Why

GUI diagram tools are slow to tweak and impossible to version cleanly. This is one HTML file (inline SVG) plus a tiny render script. Edit text, run one command, get a crisp PNG.

## One-time setup

```
pip install playwright
playwright install chromium
```

## Use it

1. Edit `diagram-template.html`. It is plain SVG, heavily commented:
   - **Card** = a `<rect>` + a thin accent `<rect>` on top + an `<image>` logo + `<text>` lines. Copy a card block to add another.
   - **Logo** = `<image href="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/<name>.svg">`. Swap `<name>` for any service. Browse names at <https://dashboardicons.com>.
   - **Arrow** = `<path class="conn" d="M x,y H x V y" ... marker-end="url(#arrow)">`. `H` moves horizontally, `V` vertically, so arrows stay right-angled and tidy.
   - **Colours**: background `#0d1117`, card `#1b2230`, text `#e6edf3`, dim `#8b95a5`; each card has its own accent colour.
2. Render:

```
python3 render.py
```

That writes `diagram.png` at 2x scale. Re-run any time you edit the HTML.

## Tips

- Group related cards inside a container `<rect>` with a label above it.
- Keep arrows in the gaps between cards, not across them, so it stays readable.
- Want it fully offline? Download the logos next to the file and point each `href` at the local path instead of the CDN.
- Before sharing a diagram publicly, scrub real domains, public IP ranges, and any reachable handle.

## License

MIT. Use it however you like.
