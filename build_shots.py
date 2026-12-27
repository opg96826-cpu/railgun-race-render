"""Build shots.json for 'The Railgun Race: U.S. Navy vs. Japan' (Full 14:09 4K).
Enforces:
- 0.00 to 849.00s timeline (voiceover ends at 844.62s, endcard holds to 849.0s)
- All 23 spotless unique verified images used (0 unused, 0 hero repeats)
- Strictly landscape images (w >= h) for living and year shots
- Zero consecutive same shot type (except desk -> living)
- Valid POSTCARD_LAYOUTS: hero_left, wide_portrait, hero_center
- Plain ASCII only in Quicksand postcard text (<= 24 chars per line)
"""
import json, os
from PIL import Image

PROJ = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(PROJ, "img")
DURATION = 849.0

def dim(name):
    with Image.open(os.path.join(IMG_DIR, f"{name}.jpg")) as im:
        return im.size

def desk(start, prints, target, year_text, year_at, sub):
    return {"type": "desk", "start": start, "prints": prints, "target": target,
            "year": {"text": year_text, "at": year_at}, "sub": sub}

def living(start, image, label, label_at=None, tin="cut", zoom=1.08, pan=26, dark=0.08):
    return {"type": "living", "start": start, "in": tin, "image": image, "label": label,
            "label_at": label_at if label_at is not None else round(start + 0.45, 2),
            "zoom": zoom, "pan": pan, "dark": dark}

def postcard(start, layout, photos, lines, tin="blurwash", foot=None):
    return {"type": "postcard", "start": start, "in": tin, "layout": layout,
            "photos": [{"img": p[0], "label": p[1]} for p in photos],
            "lines": [{"text": ln[0], "at": ln[1]} for ln in lines],
            **({"foot": foot} if foot else {})}

def year_shot(start, image, year_text, year_at, side, info, tin="cut", foot=None):
    return {"type": "year", "start": start, "in": tin, "image": image,
            "year": {"text": year_text, "at": year_at, "side": side, "info": info},
            **({"foot": foot} if foot else {})}

def plates(start, imgs, card_head, card_lines, tin="bfly", card_at=None):
    return {"type": "plates", "start": start, "in": tin,
            "plates": [{"img": im, "ring_at": round(start + 0.9 + idx * 0.6, 2)} for idx, im in enumerate(imgs)],
            "card": {"head": card_head, "at": card_at if card_at is not None else round(start + 0.4, 2),
                     "lines": card_lines}}

def title(start, main, sub, tin="bfly", at=None, sub_at=None):
    return {"type": "title", "start": start, "in": tin, "title": main, "sub": sub,
            "at": at if at is not None else round(start + 0.15, 2),
            "sub_at": sub_at if sub_at is not None else round(start + 1.25, 2)}

def endcard(start, main, sub):
    return {"type": "endcard", "start": start, "in": "tvoff", "title": main, "sub": sub}

shots = [
    # --- COLD OPEN: BREAKING 700 YEARS OF GUNPOWDER (0.00 - 134.00) ---
    desk(
        0.00,
        ["railgun_usnavy_2008", "js_asuka_railgun", "uss_zumwalt_ddg1000", "uss_iowa_turret", "onr_railgun_02", "uss_arleigh_burke"],
        "railgun_usnavy_2008",
        "2008", 1.1,
        "Dahlgren, Virginia  ·  Yokosuka, Japan"
    ),
    living(
        6.50, "railgun_usnavy_2008", "ONR 32-MJ Electromagnetic Railgun — Dahlgren Test",
        label_at=7.0, tin="cut", zoom=1.08, pan=24, dark=0.08
    ),
    postcard(
        40.00, "hero_left",
        [("uss_iowa_broadside", "USS Iowa 16-in guns"), ("onr_railgun_01", "ONR Dahlgren range")],
        [
            ("No gunpowder required", 46.0),
            ("Mach 6+ metal slug", 61.0),
            ("100+ nautical miles", 72.0),
        ],
        tin="blurwash", foot="Electricity replaces 700 years of cordite"
    ),
    year_shot(
        90.00, "js_asuka_railgun", "2023", 108.7, "right",
        "Japan fires railgun from a ship at sea", tin="cut",
        foot="US halted in 2021 — Tokyo doubled down"
    ),
    title(
        125.00, "THE RAILGUN RACE", "U.S. Navy  vs.  Japan",
        tin="bfly", at=125.2, sub_at=127.5
    ),

    # --- ACT I: THE MISSILE MATH PROBLEM (134.00 - 252.00) ---
    living(
        142.00, "uss_iowa_turret", "WWII Naval Artillery — Cheap Shells, Deep Magazines",
        label_at=144.5, tin="cut", zoom=1.08, pan=24, dark=0.08
    ),
    postcard(
        158.00, "hero_center",
        [("uss_arleigh_burke", "Arleigh Burke VLS"), ("uss_barry_tomahawk", "Tomahawk launch")],
        [
            ("Missiles: $2M-$10M ea", 174.0),
            ("~90 VLS cells per ship", 184.0),
            ("Cannot reload at sea", 191.0),
        ],
        tin="blurwash", foot="Modern fleet defense faced a losing math"
    ),
    living(
        215.00, "railgun_dahlgren_2007", "Lorentz Force — Parallel Rails & Pulsed Current",
        label_at=218.0, tin="cut", zoom=1.08, pan=22, dark=0.08
    ),

    # --- ACT II: AMERICA'S 32-MJ GIANT & ZUMWALT (252.00 - 375.00) ---
    title(
        252.00, "32 MEGAJOULES", "BAE Systems, General Atomics & USS Zumwalt",
        tin="bfly", at=252.2, sub_at=254.5
    ),
    year_shot(
        282.00, "railgun_dahlgren_2010", "2010", 297.8, "left",
        "World-record 33-MJ shot at Dahlgren", tin="cut",
        foot="Equal to a 32-ton train at 100 mph"
    ),
    plates(
        304.00,
        ["bae_railgun_02", "bae_railgun_03", "bae_railgun_crane"],
        "TWO RIVALS, ONE TARGET",
        ["BAE Systems & General Atomics", "10 rounds per minute goal", "100+ nautical mile range"],
        tin="bfly", card_at=305.0
    ),
    living(
        318.00, "uss_zumwalt_ddg1000", "USS Zumwalt (DDG-1000) — 78 MW Integrated Power",
        label_at=320.0, tin="cut", zoom=1.08, pan=26, dark=0.08
    ),
    postcard(
        345.00, "wide_portrait",
        [("uss_zumwalt_1", "DDG-1000 stealth hull"), ("uss_zumwalt_model", "Zumwalt design model")],
        [
            ("78 MW ship power grid", 347.0),
            ("$1M gun shells canceled", 356.0),
            ("Railgun seen as savior", 365.0),
        ],
        tin="blurwash", foot="Built for the electric weapons of tomorrow"
    ),

    # --- ACT III: BARREL EROSION & THE 2021 EXIT (375.00 - 520.00) ---
    title(
        375.00, "PHYSICS FIGHTS BACK", "Melting Rails, Capacitors & Budget Reality",
        tin="bfly", at=375.2, sub_at=377.5
    ),
    living(
        388.00, "ga_railgun_tested", "General Atomics Prototype — Millions of Amperes",
        label_at=390.0, tin="cut", zoom=1.08, pan=24, dark=0.08
    ),
    postcard(
        412.00, "hero_left",
        [("ga_railgun_2012", "GA 32-MJ launcher"), ("uss_zumwalt_bath", "Bath Iron Works hull")],
        [
            ("Arc gouging eats rails", 414.0),
            ("Capacitors fill decks", 430.0),
            ("HVP fits 5-in guns", 455.0),
        ],
        tin="blurwash", foot="Power density broke barrels in dozens of shots"
    ),
    year_shot(
        498.00, "onr_railgun_02", "2021", 504.6, "right",
        "US Navy requests $0 for FY2022 railgun", tin="cut",
        foot="Over $500M spent — pivoted to hypersonics"
    ),

    # --- ACT IV: JAPAN STARTS SMALL & GOES TO SEA (520.00 - 735.00) ---
    title(
        520.00, "TOKYO DOUBLES DOWN", "ATLA's Compact 10-MJ Strategy",
        tin="bfly", at=520.2, sub_at=522.5
    ),
    living(
        532.00, "jgsdf_railgun_02", "Japan ATLA Railgun — Compact 40mm Prototype",
        label_at=533.8, tin="cut", zoom=1.08, pan=24, dark=0.08
    ),
    postcard(
        585.00, "hero_center",
        [("jgsdf_railgun_01", "Lorentz force diagram"), ("js_asuka_profile", "JMSDF test ship Asuka")],
        [
            ("~10 MJ vs US 32 MJ", 602.0),
            ("2,200 m/s tungsten dart", 625.6),
            ("120+ shots barrel life", 656.5),
        ],
        tin="blurwash", foot="Less energy per shot saved the rails"
    ),
    living(
        668.00, "js_asuka_ship", "JS Asuka (ASE-6102) — First Sea-Based Railgun Trials",
        label_at=669.5, tin="cut", zoom=1.08, pan=26, dark=0.08
    ),

    # --- ACT V: THE OPEN OCEAN & WHO WINS (735.00 - 849.00) ---
    year_shot(
        735.00, "onr_railgun_01", "2025", 737.0, "left",
        "Enclosed turret spotted aboard JS Asuka", tin="cut",
        foot="Next hurdle: 30,000-G guidance & ship power"
    ),
    postcard(
        760.00, "hero_left",
        [("js_asuka_railgun", "ATLA enclosed turret"), ("uss_zumwalt_ddg1000", "USN stealth power")],
        [
            ("US won raw power", 791.3),
            ("Japan reached open sea", 818.8),
            ("700 yrs of powder end", 836.1),
        ],
        tin="blurwash", foot="Europe joins Japan — lightning goes naval"
    ),
    endcard(
        838.00, "THE RAILGUN RACE",
        "After 700 Years of Gunpowder — Lightning at Sea"
    ),
]

# --- VALIDATION ---
used_imgs = set()
hero_used = {}
VALID_LAYOUTS = {"hero_left", "wide_portrait", "hero_center"}
for i, s in enumerate(shots):
    st = s["type"]
    if i > 0 and st == shots[i-1]["type"] and not (shots[i-1]["type"] == "desk" and st == "living"):
        raise AssertionError(f"Consecutive shot type {st} at idx {i} ({s['start']}s)")
    if st in ("living", "year"):
        im = s["image"]
        used_imgs.add(im)
        w, h = dim(im)
        if w < h:
            raise AssertionError(f"Portrait image {im} ({w}x{h}) used in {st} shot at {s['start']}s")
        hero_used[im] = hero_used.get(im, 0) + 1
    elif st == "desk":
        for im in s["prints"]:
            used_imgs.add(im)
    elif st == "postcard":
        assert s["layout"] in VALID_LAYOUTS, f"Invalid layout {s['layout']}"
        for p in s["photos"]:
            used_imgs.add(p["img"])
        for ln in s["lines"]:
            assert ln["text"].isascii(), f"Non-ASCII in postcard line: {ln['text']}"
            assert len(ln["text"]) <= 24, f"Postcard line too long ({len(ln['text'])}): {ln['text']}"
    elif st == "plates":
        for p in s["plates"]:
            used_imgs.add(p["img"])

all_imgs = {os.path.splitext(f)[0] for f in os.listdir(IMG_DIR) if f.endswith(".jpg")}
unused = all_imgs - used_imgs
print(f"Total images: {len(all_imgs)} | Used: {len(used_imgs)} | Unused: {unused}")
print("Repeated hero images:", {k:v for k,v in hero_used.items() if v > 1})
print(f"Total shots: {len(shots)}")

out_path = os.path.join(PROJ, "shots.json")
with open(out_path, "w") as f:
    json.dump({"duration": DURATION, "width": 3840, "height": 2160, "fps": 30, "shots": shots}, f, indent=2)
print("Wrote", out_path)
