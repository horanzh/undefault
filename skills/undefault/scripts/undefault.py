#!/usr/bin/env python3
"""Undefault: read-only checks for interface source. Python 3.9+, standard library only.

  undefault.py scan   <path>...  [--surface persuade|operate] [--json]   tells found in source
  undefault.py census <path>...  [--json]                                how many values are really in use
  undefault.py freeze <path>     [--file .undefault-baseline.json]       record today's off-system values
  undefault.py gate   <path>     [--file .undefault-baseline.json]       exit 1 if new ones appear
  undefault.py docs                                                      regenerate references/tells.md

Only `freeze` (the baseline) and `docs` write files. Nothing uses the network.
A clean scan is not a pass: hierarchy, composition and missing states only show on the rendered screen.

Choices the brief asked for go in .undefault.json at the project root:
  {"surface": "operate", "allow": {"C4": "brand ground, from the packaging"}, "tokens": ["src/tokens.css"]}

The gate also reads what the design system decided. Every key is optional:
  {"system": {"classes": ["text-sm", "rounded-md"],            stock utilities that are steps in this system
              "spacing": ["0", "1", "2", "3", "4", "6"],       allowed steps for p-, m-, gap- and space-
              "retired": {"button-primary": "btn"},            old class: what replaces it
              "elements": {"button": "Button in src/ui.tsx"}}} bare element: the component to use
Custom properties are never counted, so list a file under "tokens" only if it holds nothing but tokens.
"""
import argparse
import collections
import colorsys
import json
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tells import T, RETIRED, REVIEWED  # noqa: E402

UI = {".html", ".htm", ".css", ".scss", ".less", ".jsx", ".tsx", ".vue", ".svelte", ".astro", ".mdx"}
STYLE = {".css", ".scss", ".less"}
SKIP = {"node_modules", "dist", "build", "out", "coverage", "vendor", "__tests__", "__mocks__",
        "fixtures", "stories", "test", "tests", "e2e", "public"}
I18N = re.compile(r"(?:^|/)(?:i18n|locales?|messages|lang|translations)/.*\.json$", re.I)
CJK = re.compile(r"[\u4e00-\u9fff]")
SEV = [("must", "Hurts use, access or trust"), ("default", "Defaults nobody chose"), ("craft", "Craft")]


# ------------------------------------------------------------------ files
def blank(m):
    """Remove a comment but keep line numbers."""
    return re.sub(r"[^\n]", " ", m.group(0))


class File:
    def __init__(self, path, root):
        self.path, self.rel = path, os.path.relpath(path, root)
        self.ext = os.path.splitext(path)[1].lower()
        with open(path, encoding="utf-8", errors="replace") as f:
            self.raw = f.read()
        t = re.sub(r"/\*[\s\S]*?\*/|<!--[\s\S]*?-->", blank, self.raw)
        self.text = re.sub(r"(?m)^\s*//[^\n]*", blank, t)
        self.i18n = self.ext == ".json"

    def line(self, pos):
        return self.text.count("\n", 0, pos) + 1


def load(paths):
    files, root = [], os.path.commonpath([os.path.abspath(p) for p in paths])
    if os.path.isfile(root):
        root = os.path.dirname(root)
    for p in paths:
        if not os.path.exists(p):
            sys.exit("undefault: no such path: " + p)
        if os.path.isfile(p):
            files.append(File(os.path.abspath(p), root))
            continue
        for d, dirs, names in os.walk(p):
            dirs[:] = sorted(x for x in dirs if x not in SKIP and (not x.startswith(".") or x == ".vitepress"))
            for n in sorted(names):
                full = os.path.abspath(os.path.join(d, n))
                ext = os.path.splitext(n)[1].lower()
                rel = os.path.relpath(full, root).replace(os.sep, "/")
                if ext not in UI and not I18N.search("/" + rel):
                    continue
                if re.search(r"\.(?:min|test|spec|stories)\.", n) or os.path.getsize(full) > 1_500_000:
                    continue
                files.append(File(full, root))
    return files, root


def config(root):
    d = root
    while True:
        p = os.path.join(d, ".undefault.json")
        if os.path.isfile(p):
            with open(p, encoding="utf-8") as f:
                return json.load(f)
        if os.path.isdir(os.path.join(d, ".git")) or os.path.dirname(d) == d:
            return {}
        d = os.path.dirname(d)


# ------------------------------------------------------------------ colour
COLOR = r"#[0-9a-fA-F]{3,8}\b|(?:rgba?|hsla?|oklch)\([^()]*\)"
TW = {"white": "#ffffff", "black": "#000000", "stone-50": "#fafaf9", "stone-100": "#f5f5f4", "amber-50": "#fffbeb",
      "orange-50": "#fff7ed", "slate-900": "#0f172a", "slate-950": "#020617", "zinc-950": "#09090b",
      "neutral-950": "#0a0a0a", "gray-950": "#030712", "yellow-300": "#fde047", "yellow-400": "#facc15",
      "pink-300": "#f9a8d4", "pink-400": "#f472b6", "sky-300": "#7dd3fc", "sky-400": "#38bdf8"}


def rgb(s):
    """CSS colour -> (r, g, b) in 0..1, or None."""
    s = s.strip().lower()
    if s.startswith("#"):
        h = s[1:]
        h = "".join(c * 2 for c in h) if len(h) in (3, 4) else h
        return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)) if len(h) in (6, 8) else None
    n = re.findall(r"-?\d*\.?\d+%?", s)
    if len(n) < 3:
        return None
    f = [float(x.rstrip("%")) for x in n[:3]]
    if s.startswith("rgb"):
        return tuple(min(max(v / (100 if "%" in n[i] else 255), 0), 1) for i, v in enumerate(f))
    if s.startswith("oklch"):
        L, C, H = f[0] / 100 if "%" in n[0] else f[0], f[1], math.radians(f[2])
        a, b = C * math.cos(H), C * math.sin(H)
        l, m, q = ((L + .3963377774 * a + .2158037573 * b) ** 3, (L - .1055613458 * a - .0638541728 * b) ** 3,
                   (L - .0894841775 * a - 1.291485548 * b) ** 3)
        lin = (4.0767416621 * l - 3.3077115913 * m + .2309699292 * q, -1.2684380046 * l + 2.6097574011 * m - .3413193965 * q,
               -.0041960863 * l - .7034186147 * m + 1.707614701 * q)
        return tuple(min(max(12.92 * v if v <= .0031308 else 1.055 * v ** (1 / 2.4) - .055, 0), 1) for v in lin)
    if s.startswith("hsl") or re.match(r"^[\d.]+ [\d.]+% [\d.]+%", s):
        return colorsys.hls_to_rgb((f[0] % 360) / 360, f[2] / 100, f[1] / 100)
    return None


def hsl(c):
    h, l, s = colorsys.rgb_to_hls(*c)
    return h * 360, s, l


class Palette:
    """Resolves custom properties and finds what the page and the first screen are painted with."""
    PAGE = re.compile(r"(?:^|[\s,])(?:body|html|:root|main|\.(?:page|app|site|wrapper))\b[^,{]*$")
    HERO = re.compile(r"\.(?:hero|masthead|opening|landing|cover)[\w-]*\s*$|^\s*header\s*$", re.I)
    NAMES = re.compile(r"^--(?:color-)?(?:bg|background|paper|ground|canvas|page|surface-page)$")

    def __init__(self, files):
        self.vars, self.page, self.hero, self.used = {}, [], [], []
        for f in files:
            if f.i18n:
                continue
            for m in re.finditer(r"(--[\w-]+)\s*:\s*([^;}{\n]+)", f.text):
                self.vars.setdefault(m[1], m[2].strip())
        for f in files:
            if f.i18n:
                continue
            for m in re.finditer(r"(?:(?<=[{}])|\A)([^{}]+)\{([^{}]*)\}", f.text):
                b = re.search(r"(?<![\w-])background(?:-color)?\s*:\s*([^;]+)", m[2])
                if not b:
                    continue
                sel, c = m[1].strip().split("\n")[-1], self.resolve(b[1])
                if c:
                    for part in sel.split(","):
                        if self.PAGE.search(" " + part.strip()):
                            self.page.append((c, f, m.start(2) + b.start()))
                        if self.HERO.search(part.strip()):
                            self.hero.append((c, f, m.start(2) + b.start()))
            for m in re.finditer(r"<(body|html|main|section|header|div)\b([^>]*)>", f.text):
                for cls in re.findall(r"(?<![:\w-])bg-(\[[^\]]+\]|[a-z]+(?:-\d+)?)(?![\w/-])", m[2]):
                    c = self.resolve(cls.strip("[]") if cls[0] == "[" else TW.get(cls, ""))
                    if c and (m[1] in ("body", "html", "main") or "min-h-screen" in m[2]):
                        self.page.append((c, f, m.start()))
                    if c and re.search(r"hero", m[2], re.I):
                        self.hero.append((c, f, m.start()))
            for m in re.finditer(COLOR, f.text):
                c = rgb(m[0])
                if c:
                    self.used.append(c)
        if not self.page:
            for k, v in self.vars.items():
                c = self.resolve(v) if self.NAMES.match(k) else None
                if c:
                    f = next(x for x in files if k in x.text)
                    self.page.append((c, f, f.text.index(k)))

    def resolve(self, v, depth=0):
        v = v.strip()
        m = re.match(r"(?:hsl\(\s*)?var\(\s*(--[\w-]+)", v)
        if m and depth < 5:
            return self.resolve(self.vars.get(m[1], ""), depth + 1)
        if "gradient" in v:
            return None
        m = re.search(COLOR, v)
        return rgb(m[0]) if m else rgb(v) if re.match(r"^[\d.]+ [\d.]+% [\d.]+%", v) else None


# ------------------------------------------------------------------ probes: return [(file, pos, note)]
def purple_gradient(files, pal):
    out = []
    for f in files:
        for m in re.finditer(r"(?:linear|radial|conic)-gradient\((?:[^()]|\([^()]*\))*\)", f.text):
            hs = [hsl(c) for c in (pal.resolve(x) for x in re.findall(COLOR + r"|var\([^()]*\)", m[0])) if c]
            hs = [h for h, s, l in hs if s > .35 and .25 < l < .85]
            if any(238 <= h <= 295 for h in hs) and max(hs) - min(hs) > 14:
                out.append((f, m.start(), ""))
    return out


def ground(pal, test, pools):
    seen, out = set(), []
    for c, f, pos in [x for p in pools for x in p]:
        if test(*hsl(c)) and (f.rel, f.line(pos)) not in seen:
            seen.add((f.rel, f.line(pos)))
            out.append((f, pos, "#%02x%02x%02x" % tuple(round(v * 255) for v in c)))
    return out


def cream_ground(files, pal):
    hit = ground(pal, lambda h, s, l: .88 <= l < .985 and 25 <= h <= 62 and s >= .2, [pal.page])
    clay = any(8 <= h <= 28 and .4 <= s <= .85 and .38 <= l <= .68 for h, s, l in map(hsl, pal.used))
    return [(f, p, n + (" with a clay accent" if clay else "")) for f, p, n in hit]


def neon_on_black(files, pal):
    neon = any(s > .8 and .42 <= l <= .7 and (60 <= h <= 150 or 8 <= h <= 24) for h, s, l in map(hsl, pal.used))
    return ground(pal, lambda h, s, l: l < .085, [pal.page]) if neon else []


def vivid_ground(files, pal):
    return ground(pal, lambda h, s, l: s > .65 and .5 <= l <= .86 and (40 <= h <= 58 or 185 <= h <= 215 or 315 <= h <= 350),
                  [pal.hero, pal.page])


def navy_ground(files, pal):
    return ground(pal, lambda h, s, l: .04 < l < .2 and 205 <= h <= 235 and s > .3, [pal.page, pal.hero])


DEFAULT_FACES = {"inter", "geist", "roboto", "arial", "helvetica", "helvetica neue", "open sans", "poppins", "system-ui",
                 "-apple-system", "blinkmacsystemfont", "segoe ui", "ui-sans-serif", "sans-serif", "serif", "monospace",
                 "ui-monospace", "ui-serif", "inherit", "initial", "unset", "noto sans", "geist mono", "geist sans", "inter variable",
                 "apple color emoji", "segoe ui emoji", "segoe ui symbol", "noto color emoji", "sfmono-regular", "sf mono",
                 "menlo", "consolas", "monaco", "liberation mono", "courier new", "pingfang sc", "hiragino sans gb",
                 "microsoft yahei", "noto sans sc", "sf pro text", "sf pro display", "avenir next", "georgia", "times new roman"}


def families(files, first=False):
    """[(family, file, pos)] for every declared family, in order. first=True keeps only the lead of each stack."""
    out = []
    for f in files:
        for m in re.finditer(r"(?:font-family|--(?:font|ff)(?![\w-]*(?:size|weight|height|leading|tracking|feature|variation))[\w-]*)\s*:\s*([^;}{]+)", f.text):
            for name in m[1].split(",")[:1 if first else None]:
                name = name.strip().strip("\"'").replace("!important", "").strip()
                if name and "var(" not in name and not re.match(r"^[\d.]", name) and len(name) < 40:
                    out.append((name, f, m.start()))
        for m in re.finditer(r"import\s*\{([^}]+)\}\s*from\s*[\"']next/font/google[\"']", f.text):
            out += [(n.strip().replace("_", " "), f, m.start()) for n in m[1].split(",") if n.strip()]
    return out


def only_default_font(files, pal):
    fam = families(files)
    return [(fam[0][1], fam[0][2], fam[0][0])] if fam and all(n.lower() in DEFAULT_FACES for n, _, _ in fam) else []


def font_not_loaded(files, pal):
    # Only provable for a self-contained page; apps load fonts in places a scan cannot see.
    if len(files) != 1 or files[0].ext not in (".html", ".htm"):
        return []
    f = files[0]
    if re.search(r"@font-face|fonts\.(?:googleapis|bunny)|<link[^>]+(?:font|\.css)|@import", f.raw, re.I):
        return []
    return [(f, pos, n) for n, _, pos in families(files) if n.lower() not in DEFAULT_FACES][:1]


def glass(files, pal):
    """Blur on things that do not stick or float over content. Vendor-prefixed twins count once."""
    out = []
    for f in files:
        for m in re.finditer(r"(?:(?<=[{}])|\A)([^{}]+)\{([^{}]*(?<![\w-])backdrop-filter\s*:\s*blur[^{}]*)\}", f.text):
            if not re.search(r"position\s*:\s*(?:sticky|fixed)", m[2]) and not re.search(r"nav|header|overlay|backdrop|scrim|dialog|modal|popover|menu|toast", m[1], re.I):
                out.append((f, m.start(2), ""))
        for m in re.finditer(r"[\"'`][^\"'`]*\bbackdrop-blur(?:-\w+)?\b[^\"'`]*[\"'`]", f.text):
            if not re.search(r"\b(?:sticky|fixed|inset-0)\b", m[0]):
                out.append((f, m.start(), ""))
    # One rule on a card class covers every card; one-off uses need to repeat before they are a habit.
    shared = any(re.search(r"\.[\w-]*(?:card|tile|panel)[^{}]*\{[^{}]*backdrop-filter\s*:\s*blur", f.text) for f, _, _ in out)
    return out if shared or len(out) >= 3 else []


def eyebrow(files, pal):
    out = []
    for f in files:
        for m in re.finditer(r"[\"'`][^\"'`]*\buppercase\b[^\"'`]*[\"'`]", f.text):
            if re.search(r"\btracking-(?:wide|wider|widest|\[)", m[0]) and not re.search(r"<th\b[^<]*$", f.text[:m.start()][-120:]):
                out.append((f, m.start(), ""))
        for m in re.finditer(r"(?:(?<=[{}])|\A)([^{}]+)\{([^{}]*text-transform\s*:\s*uppercase[^{}]*)\}", f.text):
            if re.search(r"letter-spacing\s*:\s*\.?0*[.\d]*[1-9]", m[2]) and not re.search(r"\bth\b", m[1]):
                out.append((f, m.start(2), m[1].strip().split("\n")[-1][:40]))
    return out


def section_waterfall(files, pal):
    kinds = {"features": r"features?|功能", "how it works": r"how[- ]?it[- ]?works|使用步骤|如何使用", "testimonials": r"testimonials?|用户评价|客户评价",
             "pricing": r"pricing|定价|价格方案", "faq": r"faqs?|常见问题", "logos": r"trusted by|logo-?(?:cloud|wall|strip)", "cta": r"cta|ready to get started|准备好"}
    out = []
    for f in files:
        named = " ".join(m[1] for m in re.finditer(r"(?:id|class|className|href)=[\"'{`]+([^\"'`}]*)", f.text))
        heads = " ".join(re.sub(r"<[^>]+>", " ", m[1]) for m in re.finditer(r"<h2\b[^>]*>([\s\S]{0,200}?)</h2>", f.text))
        comps = " ".join(re.sub(r"(?<!^)([A-Z])", r" \1", m[1]) for m in re.finditer(r"<([A-Z]\w+)", f.text))
        got = [k for k, r in kinds.items() if re.search(r"(?<![a-z])(?:%s)(?![a-z])" % r, " ".join((named, heads, comps)), re.I)]
        if len(got) >= 5:
            out.append((f, 0, ", ".join(got)))
    return out


def stock_shadcn(files, pal):
    out = []
    for f in files:
        r = re.search(r"--radius\s*:\s*(?:0?\.5rem|0?\.625rem)", f.text)
        p = re.search(r"--primary\s*:\s*(?:222\.2 47\.4% 11\.2%|240 5\.9% 10%|0 0% 9%|oklch\(0\.205 0 0\)|oklch\(0\.21 0\.006 285\.885\)|oklch\(0\.208 0\.042 265\.755\))", f.text)
        if r and p:
            out.append((f, p.start(), "stock radius and primary"))
    return out


def no_reduced_motion(files, pal):
    all_text = "\n".join(f.raw for f in files)
    if re.search(r"prefers-reduced-motion|useReducedMotion|reducedMotion|motion-(?:reduce|safe):", all_text):
        return []
    for f in files:
        m = re.search(r"@keyframes|from\s+[\"'](?:framer-motion|motion/react|gsap|@react-spring/web)[\"']", f.text)
        if m:
            return [(f, m.start(), "")]
    return []


def focus_removed(files, pal):
    all_text = "\n".join(f.text for f in files)
    if re.search(r":focus-visible|focus(?:-visible)?:(?:ring|outline-(?!none)|border)", all_text) or any(
            re.search(r"box-shadow|border|outline\s*:\s*(?!none|0)", b) for b in re.findall(r":focus(?:-within)?\b[^{}]*\{([^}]*)\}", all_text)):
        return []
    return [(f, m.start(), "") for f in files for m in re.finditer(r"\boutline\s*:\s*(?:none|0)\b|\boutline-none\b", f.text)]


def has_cjk(files):
    return sum(len(CJK.findall(f.text)) for f in files) >= 20


def cjk_stack(files, pal):
    if not has_cjk(files):
        return []
    fam = families(files)
    known = r"pingfang|hiragino|yahei|noto s(?:ans|erif) (?:sc|tc|hk|cjk)|source han|heiti|songti|kaiti|simsun|simhei|harmonyos|misans|alibaba|lxgw|思源|苹方"
    return [(fam[0][1], fam[0][2], fam[0][0])] if fam and not any(re.search(known, n, re.I) for n, _, _ in fam) else []


def cjk_tricks(files, pal):
    out = []
    for f in files:
        for m in re.finditer(r"<(h[1-3]|p|em|i|span)\b([^>]*)>([^<]{0,80})", f.text):
            if CJK.search(m[3]) and (m[1] in ("em", "i") or re.search(r"\bitalic\b|\btracking-tight(?:er)?\b|\bleading-(?:none|tight)\b|letter-spacing\s*:\s*-", m[2])):
                out.append((f, m.start(), m[3].strip()[:16]))
        if f.ext in (".html", ".htm") and re.search(r"<html[^>]+lang=[\"']zh", f.raw):
            for m in re.finditer(r"(?:^|[},])\s*(h[1-3][^{]*)\{[^}]*letter-spacing\s*:\s*-", f.text):
                out.append((f, m.start(), m[1].strip()))
    return out


# ------------------------------------------------------------------ commands
def scan(files, surface, allow):
    pal, found = Palette(files), []
    for t in T:
        if t["status"] == "retired" or t["id"] in allow or (surface and t["where"] not in ("any", surface)):
            continue
        hits = []
        for rx, need in t["find"]:
            r = re.compile(rx, re.I if t["kind"] == "copy" else 0)
            got = [(f, m.start(), "") for f in files if t["kind"] == "copy" or not f.i18n for m in r.finditer(f.text)]
            if len(got) >= need:
                hits += got
        if t["probe"]:
            hits += globals()[t["probe"]]([f for f in files if not f.i18n], pal)
        hits = [h for h in hits if not re.search(r"undefault-ignore:[^\n]*\b%s\b" % t["id"], "\n".join(h[0].raw.split("\n")[max(0, h[0].line(h[1]) - 2):h[0].line(h[1])]))]
        if hits:
            found.append((t, hits))
    return found


def cmd_scan(a):
    files, root = load(a.path)
    cfg = config(root)
    surface = a.surface or cfg.get("surface")
    allow = cfg.get("allow", {})
    found = scan(files, surface, allow)
    if a.json:
        print(json.dumps([dict(id=t["id"], name=t["name"], sev=t["sev"], gen=t["gen"], status=t["status"], fix=t["fix"], keep=t["keep"], count=len(h),
                               at=["%s:%d" % (f.rel, f.line(p)) for f, p, _ in h[:20]]) for t, h in found], ensure_ascii=False, indent=1))
        return 0
    print("%d files, surface: %s, registry reviewed %s" % (len(files), surface or "not set (checking both)", REVIEWED))
    for sev, title in SEV:
        group = [x for x in found if x[0]["sev"] == sev]
        if group:
            print("\n" + title)
        for t, h in group:
            where = ", ".join("%s:%d%s" % (f.rel, f.line(p), " (%s)" % n if n else "") for f, p, n in h[:3])
            print("  %-3s %s x%d%s\n      %s%s\n      fix: %s%s" % (t["id"], t["name"], len(h), " [new pattern: ask first]" if t["status"] == "watch" else "",
                  where, ", ..." if len(h) > 3 else "", t["fix"], "\n      keep if: " + t["keep"] if t["keep"] else ""))
    if not found:
        print("\nNo source-level tells.")
    if allow:
        print("\nAllowed by .undefault.json: " + "; ".join("%s (%s)" % kv for kv in allow.items()))
    print("\nStill needs eyes: " + ", ".join(t["id"] for t in T if not t["find"] and not t["probe"] and (not surface or t["where"] in ("any", surface))) + ". Render it and look.")
    return 0


TW_SIZE = r"text-(?:xs|sm|base|lg|[2-9]?xl)"


def census(files):
    c = {k: collections.Counter() for k in ("font families", "font sizes", "radii", "shadows", "chromatic colours", "neutrals", "spacing off the 4px grid", "border widths")}
    pal = Palette(files)
    for f in files:
        if f.i18n:
            continue
        x = f.text
        for m in re.finditer(r"(?<![\w-])font-size\s*:\s*([^;}{\"']+)", x):
            c["font sizes"][m[1].strip()] += 1
        for m in re.finditer(r"(?<![\w-])(%s|text-\[\d[^\]]*\])(?![\w-])" % TW_SIZE, x):
            c["font sizes"][m[1]] += 1
        for m in re.finditer(r"(?<![\w-])border-radius\s*:\s*([^;}{\"']+)", x):
            c["radii"][m[1].strip()] += 1
        for m in re.finditer(r"(?<![\w-])(rounded(?:-(?:none|sm|md|lg|xl|2xl|3xl|full|\[[^\]]+\]))?)(?=[\s\"'`])", x):
            c["radii"][m[1]] += 1
        for m in re.finditer(r"(?<![\w-])box-shadow\s*:\s*([^;}{]+)", x):
            if m[1].strip() != "none":
                c["shadows"][re.sub(r"\s+", " ", m[1].strip())[:60]] += 1
        for m in re.finditer(r"(?<![\w-])(shadow(?:-(?:xs|sm|md|lg|xl|2xl|\[[^\]]+\]))?)(?=[\s\"'`])", x):
            c["shadows"][m[1]] += 1
        for m in re.finditer(COLOR, x):
            v = rgb(m[0])
            if v:
                h, s, l = hsl(v)
                key = "#%02x%02x%02x" % tuple(round(q * 255) for q in v)
                c["neutrals" if s < .12 or l > .97 or l < .06 else "chromatic colours"][key] += 1
        for m in re.finditer(r"(?<![\w-])(?:padding|margin|gap|row-gap|column-gap)(?:-\w+)?\s*:\s*([^;}{\"']+)", x):
            for px in re.findall(r"(?<![\d.])(\d+(?:\.\d+)?)px", m[1]):
                if float(px) % 4 and float(px) not in (1, 2, 6, 10, 14):
                    c["spacing off the 4px grid"][px + "px"] += 1
        for m in re.finditer(r"(?<![\w-])-?(?:p|m|gap|space)[xytrbl]?-\[(\d+(?:\.\d+)?)px\]", x):
            if float(m[1]) % 4:
                c["spacing off the 4px grid"][m[1] + "px"] += 1
        for m in re.finditer(r"(?<![\w-])border(?:-(?:top|right|bottom|left))?\s*:\s*(\d*\.?\d+px)", x):
            c["border widths"][m[1]] += 1
    for n, _, _ in families(files, first=True):
        if n.lower() not in ("sans-serif", "serif", "monospace", "inherit"):
            c["font families"][n] += 1
    return c


# Starting points for one product, not laws. Marketing pages may need one or two more sizes.
USUAL = {"font families": 3, "font sizes": 7, "radii": 5, "shadows": 3, "chromatic colours": 10, "neutrals": 12, "spacing off the 4px grid": 0, "border widths": 2}


def cmd_census(a):
    files, _ = load(a.path)
    c = census(files)
    if a.json:
        print(json.dumps({k: dict(v.most_common()) for k, v in c.items()}, ensure_ascii=False, indent=1))
        return 0
    print("%d files. 'usual' is a starting point for one product, not a limit.\n" % len(files))
    for k, v in c.items():
        print("%-26s %3d distinct  (usual: up to %d)%s" % (k, len(v), USUAL[k], "  <- look here" if len(v) > USUAL[k] else ""))
        if v:
            print("    " + ", ".join("%s x%d" % kv for kv in v.most_common(8)) + (", ..." if len(v) > 8 else ""))
    return 0


HUE = "slate|gray|zinc|neutral|stone|red|orange|amber|yellow|lime|green|emerald|teal|cyan|sky|blue|indigo|violet|purple|fuchsia|pink|rose"
STEP = "xs|sm|md|lg|[2-9]?xl"
# (?<![\w.-]) skips ".text-sm {", which defines a class, and still matches after "md:" or "hover:".
OFF = {
    "raw colour": COLOR,
    "stock palette class": r"(?<![\w.-])(?:bg|text|border|ring|from|via|to|fill|stroke|divide|outline|decoration|accent|caret)-(?:(?:%s)-\d{2,3}|white|black)(?![\w-])" % HUE,
    "stock type class": r"(?<![\w.-])(?:text-(?:base|%s)|font-(?:thin|extralight|light|normal|medium|semibold|bold|extrabold|black)|leading-(?:none|tight|snug|normal|relaxed|loose|\d+)|tracking-(?:tighter|tight|normal|wide|wider|widest))(?![\w-])" % STEP,
    "stock radius class": r"(?<![\w.-])rounded(?:-(?:[trblse]|tl|tr|bl|br|ss|se|es|ee))?-(?:full|%s)(?![\w-])" % STEP,
    "stock shadow class": r"(?<![\w.-])(?:drop-)?shadow-(?:2xs|inner|%s)(?![\w-])" % STEP,
    "arbitrary value": r"(?<![\w-])(?:text|font|bg|border|p[xytrblse]?|m[xytrblse]?|gap(?:-[xy])?|space-[xy]|rounded(?:-[a-z]{1,2})?|w|h|leading|tracking|shadow)-\[(?!var\(|--)[^\]]+\]",
    "inline curve": r"cubic-bezier\([^)]*\)",
    "literal font size": r"(?<![\w-])font-size\s*:\s*\d*\.?\d+(?:px|rem)\b",
    "literal radius": r"(?<![\w-])border-radius\s*:\s*(?!0\b)\d*\.?\d+(?:px|rem)\b",
    "literal shadow": r"(?<![\w-])box-shadow\s*:\s*(?!none|var\(|inherit)[^;}{]+",
    "literal spacing": r"(?<![\w-])(?:padding|margin|gap|row-gap|column-gap)(?:-[a-z]+){0,2}\s*:\s*(?=[^;}{\"']*[1-9]\d*(?:\.\d+)?(?:px|rem))[^;}{\"']+",
}
HINT = {"raw colour": "use a colour token", "stock palette class": "use a semantic colour class or token",
        "stock type class": "use a type role from the system", "stock radius class": "use a radius from the system",
        "stock shadow class": "use an elevation from the system", "arbitrary value": "use a step on the scale, or add one to the token file",
        "inline curve": "use a motion token", "literal font size": "use a type token", "literal radius": "use a radius token",
        "literal shadow": "use an elevation token", "literal spacing": "use a spacing token",
        "inline style value": "move it to a component or a token", "spacing step": "use an allowed step: "}
STYLE_KEY = re.compile(r"\b(fontSize|fontWeight|lineHeight|letterSpacing|borderRadius|boxShadow|gap|(?:padding|margin)[A-Z]?\w*)\s*:\s*(?:[1-9.]\d*|([\"'`])(?!var\()[^\"'`]*[1-9][^\"'`]*\2)")
SPACE = re.compile(r"(?<![\w.-])-?(?:[pm][xytrblse]?|gap(?:-[xy])?|space-[xy])-(\d+(?:\.\d+)?|px)(?![\w-])")


def closing(x, i):
    """Index of the brace that closes the one at i, or the end of the text."""
    depth = 0
    for j in range(i, min(len(x), i + 5000)):
        depth += (x[j] == "{") - (x[j] == "}")
        if not depth:
            return j
    return len(x)


def class_strings(x):
    """(position, text) of the string literals in class and className, without ones that are only compared."""
    for m in re.finditer(r"\bclass(?:Name|List)?\s*=\s*(?=[\"'{])", x):
        i = m.end()
        end = closing(x, i) if x[i] == "{" else x.find(x[i], i + 1) + 1
        for q in re.finditer(r"([\"'`])((?:(?!\1)[\s\S])*)\1", x[i:end]):
            if not re.search(r"[=!]==?\s*$", x[i:i + q.start()]):
                yield i + q.start(2), q[2]


def themed(files):
    """Stock utilities that a Tailwind v4 @theme block defines, so they carry the system's own values."""
    names = {"text": "text", "radius": "rounded", "shadow": "shadow", "font-weight": "font", "leading": "leading", "tracking": "tracking"}
    out = set()
    for f in files:
        for block in re.findall(r"@theme[^{;]*\{([^}]*)\}", f.text):
            for kind, step in re.findall(r"--(text|radius|shadow|font-weight|leading|tracking)-([\w]+)\s*:", block):
                out.add("%s-%s" % (names[kind], step))
            out.update("color-" + c for c in re.findall(r"--color-([\w-]+)\s*:", block))
    return out


def off_system(files, conf):
    """Counts per file, kind and exact value. Lines that define a custom property are token definitions, not usage."""
    c, first = collections.Counter(), {}
    tokens, sysconf = conf.get("tokens", []), conf.get("system", {})
    known, steps = set(sysconf.get("classes", [])) | themed(files), {str(q) for q in sysconf.get("spacing", [])}
    retired, elements = sysconf.get("retired", {}), sysconf.get("elements", {})
    for f in files:
        rel = f.rel.replace(os.sep, "/")
        if f.i18n or any(rel == t or rel.endswith("/" + t) or t.endswith("/" + rel) for t in tokens):
            continue
        body = re.sub(r"--[\w-]+\s*:[^;}\n]*", blank, f.text)

        def add(kind, value, pos):
            key = "%s | %s | %s" % (rel, kind, re.sub(r"\s+", " ", value).strip())
            c[key] += 1
            first.setdefault(key, f.line(pos))

        for kind, rx in OFF.items():
            for m in re.finditer(rx, body):
                plain = re.sub(r"^rounded-(?:[trblse]|tl|tr|bl|br|ss|se|es|ee)-", "rounded-", m[0])
                if m[0] in known or plain in known or "color-" + m[0].partition("-")[2] in known:
                    continue
                add(kind, m[0], m.start())
        if steps:
            for m in SPACE.finditer(body):
                if m[1] not in steps and m[0] not in known:
                    add("spacing step", m[0], m.start())
        if f.ext in STYLE:
            continue
        for m in re.finditer(r"\bstyle\s*=\s*\{(?=\{)", body):
            end = closing(body, m.end())
            for q in STYLE_KEY.finditer(body, m.end(), end):
                add("inline style value", q[0], q.start())
        if retired:
            for pos, text in class_strings(body):
                for m in re.finditer(r"[^\s${}?:]+", text):
                    if m[0] in retired:
                        add("retired class", m[0], pos + m.start())
        for tag in elements:
            for m in re.finditer(r"<%s(?=[\s>/])" % re.escape(tag), body):
                add("bare element", m[0] + ">", m.start())
    return c, first


def hint(kind, value, conf):
    s = conf.get("system", {})
    if kind == "retired class":
        return "Use %s" % s["retired"][value]
    if kind == "bare element":
        return "Use %s" % s["elements"][value.strip("<>")]
    return (HINT[kind] + (", ".join(str(q) for q in s["spacing"]) if kind == "spacing step" else "")).capitalize()


def cmd_freeze(a):
    files, root = load([a.path])
    c, _ = off_system(files, config(root))
    p = a.file if os.path.isabs(a.file) else os.path.join(root, a.file)
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            old = collections.Counter(json.load(f)["values"])
        grown = c - old
        if grown and not a.grow:
            print("Baseline not changed: %d off-system values are new since it was frozen. Fix them, or pass --grow if the owner agreed." % sum(grown.values()))
            return 1
    with open(p, "w", encoding="utf-8") as f:
        json.dump({"note": "Existing debt only. This list may shrink, not grow.", "values": dict(sorted(c.items()))}, f, ensure_ascii=False, indent=1)
    print("Frozen %d off-system values in %s" % (sum(c.values()), p))
    stock = collections.Counter()
    for k, n in c.items():
        _, kind, val = k.split(" | ", 2)
        if kind.startswith("stock "):
            stock[val] += n
    if stock:
        print("Stock utilities in use: " + ", ".join("%s x%d" % kv for kv in stock.most_common(12)) + (", ..." if len(stock) > 12 else ""))
        print("If some of these are the system's own steps, list them under system.classes in .undefault.json and freeze again.")
    return 0


def cmd_gate(a):
    files, root = load([a.path])
    p = a.file if os.path.isabs(a.file) else os.path.join(root, a.file)
    if not os.path.exists(p):
        sys.exit("undefault: no baseline at %s. Run freeze first." % p)
    conf = config(root)
    c, first = off_system(files, conf)
    with open(p, encoding="utf-8") as f:
        old = collections.Counter(json.load(f)["values"])
    new, gone = c - old, old - c
    for k, n in sorted(new.items()):
        rel, kind, val = k.split(" | ", 2)
        print("%s:%d  new %s %s%s. %s." % (rel, first[k], kind, val, " x%d" % n if n > 1 else "", hint(kind, val, conf)))
    if new:
        print("\nGate failed: %d new off-system values." % sum(new.values()))
        return 1
    print("Gate passed: nothing new. %d known values remain%s." % (sum(c.values()), ", %d cleared since the freeze (run freeze to lock that in)" % sum(gone.values()) if gone else ""))
    return 0


def render_docs():
    groups = [("C", "Colour"), ("T", "Type"), ("L", "Layout"), ("K", "Components"), ("M", "Motion"), ("W", "Words"), ("Z", "Chinese and mixed script"), ("P", "Product UI")]
    out = ["# Tells", "", "Generated from `scripts/tells.py` by `undefault.py docs`. Edit that file, not this one.", "",
           "Registry reviewed %s. A tell shows a default nobody chose. It does not prove that a model made the page, and the brief outranks every line here." % REVIEWED, "",
           "**Wave:** 1 the original median, 2 the tasteful escape that became the next median, 3 what appears once 1 and 2 are banned, – a lasting defect or habit. "
           "**Found by:** `scan` in source, `eyes` in the render. **Weight:** must (use, access, trust), default (unchosen), craft.", ""]
    for g, title in groups:
        out += ["## " + title, "", "| ID | Tell | Wave | Weight | Found by | Do instead | Keep when |", "|---|---|---|---|---|---|---|"]
        for t in T:
            if t["id"][0] == g:
                note = {"persuade": " Marketing pages.", "operate": " Product UI."}.get(t["where"], "")
                watch = " **Watch:** thin evidence, ask first." if t["status"] == "watch" else ""
                cells = [t["id"], "**%s.** %s%s%s" % (t["name"], t["signal"], note, watch), str(t["gen"] or "–"), t["sev"],
                         "scan" if t["find"] or t["probe"] else "eyes", t["fix"], t["keep"] or ""]
                out.append("| " + " | ".join(x.replace("|", "\\|") for x in cells) + " |")
        out.append("")
    out += ["## Retired advice", "", "Rules that used to circulate. Do not add them back.", "", "| Advice | In use | Why it was dropped |", "|---|---|---|"]
    out += ["| %s | %s | %s |" % r for r in RETIRED]
    return "\n".join(out) + "\n"


def cmd_docs(a):
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "references", "tells.md")
    with open(p, "w", encoding="utf-8") as f:
        f.write(render_docs())
    print("Wrote " + p)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("scan", "census"):
        s = sub.add_parser(name)
        s.add_argument("path", nargs="+")
        s.add_argument("--json", action="store_true")
        if name == "scan":
            s.add_argument("--surface", choices=["persuade", "operate"])
    for name in ("freeze", "gate"):
        s = sub.add_parser(name)
        s.add_argument("path")
        s.add_argument("--file", default=".undefault-baseline.json")
        if name == "freeze":
            s.add_argument("--grow", action="store_true")
    sub.add_parser("docs")
    a = ap.parse_args(argv)
    return globals()["cmd_" + a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
