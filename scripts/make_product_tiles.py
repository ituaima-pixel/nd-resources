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
 "blind": '<rect x="58" y="58" width="84" height="84" rx="4"/><path d="M58 100h84M100 58v84"/><path d="M62 62h76v50H62z" fill="currentColor" opacity=".3"/><circle cx="62" cy="62" r="5"/><circle cx="138" cy="62" r="5"/>',
 "headband": '<path d="M56 100c0-24 20-40 44-40s44 16 44 40"/><path d="M56 100c0 10 4 18 10 22h68c6-4 10-12 10-22"/><rect x="62" y="104" width="18" height="14" rx="4"/><rect x="120" y="104" width="18" height="14" rx="4"/><path d="M90 136c6-4 14-4 20 0"/>',
 "calendar": '<rect x="58" y="64" width="84" height="76" rx="8"/><path d="M58 84h84M78 56v16M122 56v16"/><path d="M70 98h12M94 98h12M118 98h12M70 114h12M94 114h12M118 114h12M70 128h12"/>',
 "dayclock": '<rect x="54" y="66" width="92" height="68" rx="8"/><path d="M68 84h64"/><path d="M72 104h10v14H72zM90 104h10v14H90z"/><circle cx="106" cy="108" r="1.5"/><path d="M112 104h10v14h-10z"/><path d="M76 144h48"/>',
 "smartclock": '<path d="M60 76h80l10 52H50z"/><rect x="66" y="84" width="46" height="34" rx="4"/><path d="M80 92v10l8 4"/><circle cx="128" cy="100" r="3"/><circle cx="128" cy="112" r="3"/>',
 "pants": '<path d="M58 72h84l-6 24c-10 4-18 14-22 30H86c-4-16-12-26-22-30z"/><path d="M58 82h84"/>',
 "periodpants": '<path d="M58 72h84l-6 24c-10 4-18 14-22 30H86c-4-16-12-26-22-30z"/><path d="M58 82h84"/><path d="M92 102c0 10 16 10 16 0 0-6-8-14-8-14s-8 8-8 14z" fill="currentColor" opacity=".35"/>',
 "shirt": '<path d="M78 58l22 10 22-10 24 16-10 18-12-6v58H76V86l-12 6-10-18z"/><path d="M90 62l10 16 10-16"/><circle cx="100" cy="96" r="2"/><circle cx="100" cy="110" r="2"/>',
 "trousers": '<path d="M70 58h60l6 88h-24l-12-62-12 62H64z"/><path d="M70 70h60" stroke-dasharray="3 5"/>',
 "laces": '<path d="M54 132c0-12 10-18 24-18l26-40c4-6 12-6 16 0l24 36c4 8 2 20-10 22z"/><path d="M90 96l18 10M84 106l18 10M96 86l18 10"/><circle cx="130" cy="128" r="5"/>',
 "bra": '<path d="M56 86c6 22 22 34 40 24l4-6 4 6c18 10 34-2 40-24"/><path d="M56 86l4-24M144 86l-4-24"/><path d="M60 112h80"/>',
 "heatpad": '<rect x="56" y="88" width="88" height="48" rx="14"/><path d="M68 104h64M68 120h64" stroke-dasharray="4 6"/><path d="M82 78c-6-8 6-12 0-22M100 78c-6-8 6-12 0-22M118 78c-6-8 6-12 0-22"/>',
 "coolpad": '<rect x="52" y="86" width="96" height="44" rx="18"/><path d="M100 62v28M88 68l12 8 12-8M88 84l12-8 12 8"/><path d="M70 112c10-6 20 6 30 0s20 6 30 0"/>',
 "fan": '<circle cx="100" cy="86" r="30"/><path d="M100 86c-4-14 4-22 12-20M100 86c14 0 18 10 14 16M100 86c-10 10-20 8-22 0"/><circle cx="100" cy="86" r="4"/><path d="M92 116h16l-2 30h-12z"/>',
 "bouncyband": '<path d="M64 60v84M136 60v84"/><path d="M54 60h92"/><path d="M64 120c20 14 52 14 72 0" stroke-width="10" opacity=".55"/><path d="M84 126l6 12M112 126l-4 12"/>',
 "stool": '<ellipse cx="100" cy="74" rx="36" ry="12"/><path d="M68 78l12 50M132 78l-12 50"/><path d="M80 128c6 12 34 12 40 0"/>',
 "footrest": '<path d="M54 128l12-36h68l12 36z"/><path d="M66 92c10 6 58 6 68 0"/><path d="M76 82c4-14 16-18 22-12M102 80c4-14 16-18 22-12"/>',
 "magnets": '<circle cx="80" cy="112" r="20"/><circle cx="120" cy="112" r="20"/><circle cx="100" cy="78" r="20"/><path d="M74 104a8 8 0 0 1 8-6M114 104a8 8 0 0 1 8-6M94 70a8 8 0 0 1 8-6"/>',
 "pen": '<path d="M70 140l8-22 52-52 14 14-52 52z"/><path d="M78 118l14 14"/><circle cx="122" cy="94" r="10"/><path d="M116 88l12 12"/>',
 "cutlery": '<path d="M72 58v30c0 8 12 8 12 0V58M78 88v56"/><path d="M78 124c-6 0-8 20 0 20s6-20 0-20z" fill="currentColor" opacity=".3"/><path d="M118 58c-12 0-14 30 0 32v54"/><path d="M118 124c-6 0-8 20 0 20s6-20 0-20z" fill="currentColor" opacity=".3"/>',
 "beanbag": '<path d="M58 138c-10-30 6-70 42-74 36 4 52 44 42 74z"/><path d="M74 112c16-12 36-12 52 0"/>',
 "bubbletube": '<rect x="84" y="54" width="32" height="80" rx="14"/><path d="M76 134h48v12H76z"/><circle cx="96" cy="74" r="4"/><circle cx="104" cy="92" r="5"/><circle cx="96" cy="112" r="4"/><path d="M100 100c6-4 10 0 6 4"/>',
 "fibre": '<path d="M84 140h32l-4-26H88z"/><path d="M100 114c-30-14-40-40-40-56M100 114c-16-20-20-44-18-60M100 114V54M100 114c16-20 20-44 18-60M100 114c30-14 40-40 40-56"/><circle cx="60" cy="58" r="3"/><circle cx="82" cy="54" r="3"/><circle cx="100" cy="52" r="3"/><circle cx="118" cy="54" r="3"/><circle cx="140" cy="58" r="3"/>',
 "projector": '<path d="M72 140c0-26 12-38 28-38s28 12 28 38z"/><path d="M100 102V88"/><path d="M62 70l4 4M80 58l2 6M100 54v6M120 58l-2 6M138 70l-4 4"/><path d="M60 92l2-2M140 92l-2-2"/>',
 "poster": '<rect x="62" y="56" width="76" height="92" rx="4"/><circle cx="100" cy="84" r="16"/><path d="M93 80v2M107 80v2M93 89c4 4 10 4 14 0"/><path d="M74 114h52M74 126h52M74 138h30"/>',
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
 "balanceboard": '<path d="M52 118q48 34 96 0"/><path d="M52 118h96"/><circle cx="100" cy="88" r="10"/><path d="M100 98v14M84 104l16-6 16 6"/>',
 "spinner": '<ellipse cx="100" cy="128" rx="42" ry="12"/><path d="M58 128v6c0 7 19 12 42 12s42-5 42-12v-6"/><path d="M78 118v-26h44v26"/><path d="M60 82a44 20 0 0 1 80 0"/><path d="M136 76l4 6-7 2"/>',
 "swing": '<path d="M100 54v18"/><path d="M100 72c-30 6-40 40-26 66h52c14-26 4-60-26-66z"/><path d="M80 112c12 8 28 8 40 0"/>',
 "stones": '<ellipse cx="68" cy="132" rx="16" ry="8"/><ellipse cx="102" cy="112" rx="16" ry="8"/><ellipse cx="134" cy="88" rx="16" ry="8"/><path d="M52 132v4c0 4 7 8 16 8s16-4 16-8v-4M86 112v4c0 4 7 8 16 8s16-4 16-8v-4M118 88v4c0 4 7 8 16 8s16-4 16-8v-4"/>',
 "scooter": '<rect x="56" y="88" width="88" height="36" rx="12"/><path d="M70 106h12M118 106h12"/><circle cx="72" cy="134" r="7"/><circle cx="128" cy="134" r="7"/>',
 "peanut": '<path d="M78 72a28 28 0 1 0 0 56c10 0 14-6 22-6s12 6 22 6a28 28 0 1 0 0-56c-10 0-14 6-22 6s-12-6-22-6z"/><path d="M88 84c-6 4-8 10-8 16"/>',
 "trampoline": '<ellipse cx="100" cy="112" rx="46" ry="14"/><path d="M62 120l-6 24M138 120l6 24M100 126v18"/><path d="M84 100V62h32v38"/>',
 "hopper": '<circle cx="100" cy="112" r="36"/><path d="M86 76c-4-14 4-22 10-14M114 76c4-14-4-22-10-14"/><circle cx="88" cy="104" r="4"/><circle cx="112" cy="104" r="4"/><path d="M86 122c8 6 20 6 28 0"/>',
 "crashmat": '<rect x="50" y="104" width="100" height="34" rx="14"/><path d="M62 116h76M62 126h76" stroke-dasharray="4 8"/><path d="M100 60v22M88 72l12 12 12-12"/>',
 "tunnel": '<ellipse cx="66" cy="104" rx="14" ry="32"/><path d="M66 72h68M66 136h68"/><path d="M134 72a14 32 0 0 1 0 64"/><path d="M90 74a10 30 0 0 1 0 60M112 74a10 30 0 0 1 0 60"/>',
 "putty": '<path d="M58 112c0-14 18-22 42-22s42 8 42 22v14c0 8-18 14-42 14s-42-6-42-14z"/><path d="M58 112c0 8 18 14 42 14s42-6 42-14"/><path d="M84 92c2-14 10-26 20-26 8 0 8 10 0 14"/>',
 "bands": '<ellipse cx="86" cy="100" rx="30" ry="18"/><ellipse cx="114" cy="104" rx="30" ry="18"/><ellipse cx="100" cy="114" rx="30" ry="18"/>',
 "sheet": '<rect x="52" y="86" width="96" height="44" rx="10"/><path d="M52 104h96"/><circle cx="68" cy="96" r="8"/><path d="M78 96c20-8 40-8 62 0"/>',
 "vest": '<path d="M80 58l20 16 20-16 20 12-6 22v52H66V92l-6-22z"/><path d="M100 74v70"/><rect x="74" y="108" width="16" height="14" rx="3"/><rect x="110" y="108" width="16" height="14" rx="3"/>',
 "wrap": '<path d="M62 70c0 44 16 70 38 70s38-26 38-70"/><path d="M84 70c0 30 6 48 16 48s16-18 16-48"/><path d="M62 70h22M116 70h22"/><circle cx="74" cy="104" r="2"/><circle cx="126" cy="104" r="2"/><circle cx="100" cy="130" r="2"/>',
 "bottle": '<rect x="78" y="74" width="44" height="72" rx="12"/><rect x="88" y="56" width="24" height="18" rx="4"/><path d="M78 92h14M78 108h14M78 124h14"/><path d="M104 96v-6M104 112v-6M104 128v-6"/>',
 "watch": '<rect x="78" y="80" width="44" height="44" rx="12"/><path d="M86 80l4-22h20l4 22M86 124l4 22h20l4-22"/><path d="M100 92v10l8 6"/><path d="M68 92v20M132 92v20"/>',
 "wristband": '<ellipse cx="100" cy="102" rx="38" ry="26"/><ellipse cx="100" cy="102" rx="26" ry="14"/><circle cx="100" cy="76" r="6" fill="currentColor"/>',
 "sunglasses": '<path d="M52 92h96"/><path d="M58 92c0 18 6 26 18 26s18-8 18-26zM106 92c0 18 6 26 18 26s18-8 18-26z"/><path d="M94 96q6-4 12 0"/><path d="M60 118l-6 14M140 118l6 14"/>',
 "glasses": '<circle cx="76" cy="104" r="20"/><circle cx="124" cy="104" r="20"/><path d="M96 102q4-4 8 0M56 100l-6-12M144 100l6-12"/>',
 "lightcover": '<rect x="54" y="62" width="92" height="40" rx="4"/><path d="M62 102c10 14 66 14 76 0"/><path d="M78 118l-6 16M100 120v18M122 118l6 16" stroke-dasharray="3 6"/>',
 "lamp": '<path d="M74 64h52l12 44H62z"/><path d="M100 108v26M80 140h40"/><path d="M84 86h32" stroke-dasharray="2 6"/>',
 "lavalamp": '<path d="M86 58h28l14 60H72z"/><path d="M72 118l-6 26h68l-6-26"/><circle cx="96" cy="80" r="6"/><circle cx="106" cy="100" r="8"/>',
 "brush": '<rect x="66" y="66" width="60" height="44" rx="22"/><path d="M76 78v20M88 78v20M100 78v20M112 78v20"/><path d="M114 108l26 30"/>',
 "sandtray": '<path d="M56 108h88l-8 30H64z"/><path d="M66 108c6-18 20-28 34-28s28 10 34 28"/><path d="M118 70l14-12"/>',
 "wash": '<rect x="74" y="78" width="52" height="66" rx="14"/><path d="M90 78V64h20v14M100 64v-8h18"/><path d="M86 108c8 8 20 8 28 0"/>',
 "laundry": '<rect x="62" y="56" width="76" height="88" rx="10"/><circle cx="100" cy="106" r="24"/><path d="M84 110c10-8 22 8 32 0"/><path d="M72 70h12"/>',
 "plate": '<circle cx="100" cy="102" r="44"/><path d="M100 58v44M100 102l38 22M100 102l-38 22"/>',
 "lunchbox": '<rect x="56" y="70" width="88" height="66" rx="10"/><path d="M100 70v66M56 104h44M120 70v66"/>',
 "toothbrush": '<path d="M60 136l58-58"/><rect x="110" y="56" width="20" height="34" rx="6" transform="rotate(45 120 73)"/><path d="M128 70l8-8M134 76l8-8M122 64l8-8"/>',
 "calmdevice": '<rect x="78" y="52" width="44" height="96" rx="22"/><path d="M90 72h20"/><path d="M60 92c-8 8-8 22 0 30M48 84c-14 14-14 32 0 46M140 92c8 8 8 22 0 30M152 84c14 14 14 32 0 46"/>',
 "toothpaste": '<path d="M60 118l60-40 16 24-60 40z"/><path d="M120 78l10-8 14 20-8 8"/><path d="M78 124l-8-12"/>'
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
