"""Draws the plain illustrated tiles used as pictures for non-book products.

Amazon product photos can't be used before PA-API access, so each product in
site/products.json with kind "product" names a "tile" (an icon) and a
"coverColor". This writes site/images/tiles/<tile>-<colour>.svg for each pair.
Original line drawings in the site's colours. Replace a tile with a real photo by
saving site/images/<product id>.jpg and setting "photo": true on the product.
Run: python3 scripts/make_product_tiles.py
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "site", "images", "tiles")
COL = {"teal": ("#dcebe9", "#2c6a66"), "mustard": ("#f3e6c9", "#9a6d22"), "brown": ("#ecdfd5", "#6b4a36")}

# Icons drawn inside roughly x 55-145, y 55-145 so they survive a 2:3 crop
I = {
 "earmuffs": '<path d="M62 112V96a38 38 0 0 1 76 0v16"/><rect x="52" y="104" width="24" height="38" rx="11"/><rect x="124" y="104" width="24" height="38" rx="11"/>',
 "earplugs": '<path d="M70 120c-8-10-6-28 8-32s22 10 16 22l-8 14"/><circle cx="86" cy="128" r="7"/><path d="M114 120c-8-10-6-28 8-32s22 10 16 22l-8 14"/><circle cx="130" cy="128" r="7"/>',
 "blanket": '<path d="M58 70h84v60H58z"/><path d="M58 130c10 10 20 14 42 14s32-4 42-14"/><path d="M86 70v60M114 70v60M58 100h84"/>',
 "lappad": '<rect x="56" y="78" width="88" height="56" rx="14"/><path d="M68 92h64M68 106h64M68 120h64" stroke-dasharray="4 6"/>',
 "chew": '<path d="M64 60c4 30 16 46 36 52 20-6 32-22 36-52"/><path d="M100 112l-14 14 14 18 14-18z"/>',
 "fidget": '<path d="M70 100c0-16 14-26 26-18s8 26-6 26-20-24-2-34 36 6 30 24-24 18-28 6 10-22 24-14 10 30-8 32"/>',
 "cubes": '<rect x="58" y="96" width="36" height="36" rx="8"/><rect x="104" y="96" width="36" height="36" rx="8"/><rect x="81" y="58" width="36" height="36" rx="8"/><circle cx="76" cy="114" r="4"/><circle cx="122" cy="114" r="4"/><circle cx="99" cy="76" r="4"/>',
 "liquid": '<path d="M76 60h48M76 140h48M82 60v20c0 10 18 14 18 20s-18 10-18 20v20M118 60v20c0 10-18 14-18 20s18 10 18 20v20"/><circle cx="96" cy="124" r="3"/><circle cx="106" cy="130" r="4"/><circle cx="100" cy="74" r="3"/>',
 "tent": '<path d="M52 140l48-80 48 80z"/><path d="M100 60v80M86 140l14-26 14 26"/>',
 "bodysock": '<path d="M78 62h44l6 78H72z"/><circle cx="100" cy="86" r="10"/><path d="M84 112c10 6 22 6 32 0"/>',
 "timer": '<circle cx="100" cy="102" r="40"/><path d="M100 102V62a40 40 0 0 1 34.6 60z" fill="currentColor" opacity=".35"/><path d="M92 54h16"/>',
 "sand": '<path d="M70 58h60M70 146h60M78 58c0 30 22 34 22 44s-22 14-22 44M122 58c0 30-22 34-22 44s22 14 22 44"/><path d="M88 138c4-8 20-8 24 0" fill="currentColor" opacity=".35"/>',
 "chart": '<rect x="58" y="58" width="84" height="88" rx="8"/><path d="M70 78l5 5 9-10M92 78h38M70 102l5 5 9-10M92 102h38M70 126h14M92 126h38"/>',
 "planner": '<rect x="64" y="56" width="74" height="92" rx="6"/><path d="M64 70h-8M64 88h-8M64 106h-8M64 124h-8M78 76h46M78 92h46M78 108h30"/>',
 "tracker": '<rect x="70" y="70" width="44" height="44" rx="10"/><circle cx="92" cy="92" r="6"/><path d="M114 100l20 20M126 112l-6 6M134 120l-6 6"/><path d="M60 64a20 20 0 0 1 10-10M54 58a30 30 0 0 1 14-14"/>',
 "pillbox": '<rect x="52" y="84" width="96" height="36" rx="6"/><path d="M66 84v36M80 84v36M94 84v36M108 84v36M122 84v36M136 84v36"/><path d="M52 98h96"/>',
 "faces": '<circle cx="78" cy="88" r="22"/><path d="M70 84v2M86 84v2M70 96c5 5 11 5 16 0"/><circle cx="122" cy="118" r="22"/><path d="M114 114v2M130 114v2M114 128c5-5 11-5 16 0"/>',
 "cards": '<rect x="62" y="66" width="56" height="76" rx="8" transform="rotate(-10 90 104)"/><rect x="84" y="60" width="56" height="76" rx="8"/><circle cx="112" cy="90" r="10"/><path d="M98 116h28"/>',
 "wheel": '<circle cx="100" cy="100" r="44"/><circle cx="100" cy="100" r="18"/><path d="M100 56v26M100 118v26M56 100h26M118 100h26M69 69l18 18M113 113l18 18M131 69l-18 18M87 113l-18 18"/>',
 "keychain": '<circle cx="100" cy="66" r="12"/><circle cx="76" cy="112" r="14"/><circle cx="124" cy="112" r="14"/><circle cx="100" cy="132" r="14"/><path d="M92 76l-10 22M108 76l10 22M100 78v40"/>',
 "schedule": '<rect x="54" y="66" width="92" height="68" rx="8"/><rect x="64" y="80" width="30" height="30" rx="4"/><rect x="106" y="80" width="30" height="30" rx="4"/><path d="M96 95h8M64 122h30M106 122h30"/>',
 "conversation": '<path d="M56 70h56v36H78l-12 12v-12H56z"/><path d="M144 98H96v32h28l12 12v-12h8z"/>',
 "sunrise": '<path d="M54 128h92"/><path d="M72 128a28 28 0 0 1 56 0"/><path d="M100 82v-14M70 96l-10-10M130 96l10-10M58 116H46M154 116h-12"/><path d="M76 146h48"/>',
 "clock": '<rect x="62" y="62" width="76" height="80" rx="20"/><path d="M112 88a14 14 0 1 1-14-16 11 11 0 0 0 14 16z"/><path d="M82 122h36"/>',
 "noise": '<path d="M62 128c0-30 16-52 38-52s38 22 38 52z"/><path d="M62 128h76v10H62z"/><path d="M84 100c4-4 8-4 12 0s8 4 12 0 8-4 12 0"/>',
 "mask": '<path d="M52 92c0-10 22-16 48-16s48 6 48 16c0 18-14 30-28 30-12 0-14-10-20-10s-8 10-20 10c-14 0-28-12-28-30z"/><path d="M52 94l-6-2M148 94l6-2"/>',
 "socks": '<path d="M88 56h30v52l12 14c8 10 0 26-14 22l-30-10c-10-4-12-14-6-22l8-10z"/><path d="M88 70h30"/>',
 "headphones": '<path d="M60 116v-14a40 40 0 0 1 80 0v14"/><rect x="52" y="108" width="22" height="36" rx="9"/><rect x="126" y="108" width="22" height="36" rx="9"/><path d="M86 70c8-4 20-4 28 0"/>',
 "cushion": '<ellipse cx="100" cy="106" rx="46" ry="22"/><ellipse cx="100" cy="100" rx="46" ry="22"/><circle cx="84" cy="96" r="3"/><circle cx="100" cy="92" r="3"/><circle cx="116" cy="96" r="3"/><circle cx="100" cy="104" r="3"/>',
 "ballchair": '<circle cx="100" cy="90" r="32"/><path d="M68 122h64l-6 18H74zM76 140l-6 8M124 140l6 8"/>',
 "pedal": '<circle cx="100" cy="104" r="22"/><path d="M100 104l22-24M100 104l-22 24M114 72h18M68 136h18M72 132h-20l-6 10h108l-6-10h-20"/>',
 "desk": '<path d="M52 136h96M60 136V112h80v24M70 112l12-28h36l12 28M82 84h36"/><rect x="88" y="62" width="24" height="16" rx="2"/>',
}

def svg(icon, col):
    bg, fg = COL[col]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="400" height="400" color="{fg}">'
            f'<rect width="200" height="200" fill="{bg}"/>'
            f'<path d="M-5 150 C 45 125, 85 175, 205 140 M-5 166 C 50 141, 95 190, 205 156 M-5 182 C 55 160, 100 205, 205 172" stroke="{fg}" stroke-width="1.4" fill="none" opacity=".18"/>'
            f'<circle cx="100" cy="100" r="54" fill="#fff" opacity=".7"/>'
            f'<g transform="translate(100 100) scale(.78) translate(-100 -102)" fill="none" stroke="{fg}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">{I[icon]}</g></svg>\n')

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    products = json.load(open(os.path.join(ROOT, "site", "products.json")))
    pairs = sorted({(p["tile"], p.get("coverColor", "teal")) for p in products if p.get("kind") == "product" and p.get("tile")})
    for icon, col in pairs:
        open(os.path.join(OUT, f"{icon}-{col}.svg"), "w").write(svg(icon, col))
    print(f"Wrote {len(pairs)} tiles")
