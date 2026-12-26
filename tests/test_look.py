"""Tests for scripts/look.py. Need Chrome."""
import contextlib, datetime, io, json, os, pathlib, sys, tempfile, unittest

SCRIPTS = pathlib.Path(__file__).resolve().parent.parent / "skills" / "undefault" / "scripts"
sys.path.insert(0, str(SCRIPTS))
import look  # noqa: E402

PAGE = """<!doctype html><html><head><meta charset=utf-8><title>T</title><style>body{margin:0;background:%s;color:#1c2b2f}section{height:950px}button{background:#c8401f;color:#fff;border:0;padding:12px 20px}</style></head><body>
<section><h2><span style="color:#777">Rooms</span> Sleep by the sea</h2><svg width=1200 height=700><rect width=1200 height=700 fill=teal /></svg></section>
<section><h2><span style="color:#777">Food</span> Eat well</h2></section><section><h2><span style="color:#777">Fun</span> Go out</h2></section><section><button onclick="this.textContent='Booked'">Book</button></section></body></html>"""


@unittest.skipUnless(look.find_chrome(), "needs Chrome")
class Look(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        self.page = os.path.join(self.dir.name, "p.html")
        self.looks = os.path.join(self.dir.name, "looks.json")

    def run_on(self, ground, *args):
        pathlib.Path(self.page).write_text(PAGE % ground, encoding="utf-8")
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = look.main([self.page, "--looks", self.looks, *args])
        return code, out.getvalue()

    def test_facts_and_earlier_looks(self):
        self.assertEqual(self.run_on("#edf2f2", "--record", "Inn")[0], 0)
        self.assertEqual(json.loads(pathlib.Path(self.looks).read_text())[0]["ground"], ["#edf2f2"])
        code, out = self.run_on("#eef2f3", "--facts")
        self.assertIn("close to Inn: ground #eef2f3 beside #edf2f2", out)
        self.assertIn("screens 2 to ", out)
        self.assertIn("same way as in Inn", out)
        self.assertNotIn("close to Inn: ground", self.run_on("#f6d9a8", "--facts")[1])

    def test_pictures(self):
        folder = os.path.join(self.dir.name, "out")
        code, out = self.run_on("#ffffff", "--out", folder, "--old", self.page, "--do", "click('Book')", "--width", "1280")
        self.assertEqual(code, 0, out)
        self.assertEqual(sorted(os.listdir(folder)), ["both.png", "first.png", "page.png", "phone.png", "states.png", "widths.png"])
        self.assertEqual(sorted(os.listdir(self.dir.name)), ["out", "p.html"])

    def test_words_on_a_picture(self):
        """White words that clear a white disc in one window and stand on it in a narrower one."""
        page = """<!doctype html><html><head><meta charset=utf-8><style>body{margin:0;background:#123}svg{position:absolute;right:0;top:0;width:900px;height:600px}p,h1{position:relative;color:#fff;margin:0 0 0 40px;font:20px/40px sans-serif;width:max-content}</style></head><body>
<svg viewBox="0 0 900 600"><rect width=900 height=600 fill="#fff"/></svg><h1>Short</h1><p>A long line of white words that goes on until it meets the disc</p><p style="visibility:hidden">Never seen</p></body></html>"""
        pathlib.Path(self.page).write_text(page, encoding="utf-8")
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            look.main([self.page, "--looks", self.looks, "--out", os.path.join(self.dir.name, "out")])
        out = out.getvalue()
        self.assertIn("hard to read at 1024 x 1000: 'A long line of white wor' 1", out)
        self.assertNotIn("at 1920", out)
        self.assertNotIn("Never seen", out)


    def test_a_face_only_macs_have(self):
        def said(css, words):
            pathlib.Path(self.page).write_text("<!doctype html><html><head><meta charset=utf-8><style>p{font-family:" + css + "}</style></head><body><p>" + words + "</p></body></html>", encoding="utf-8")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                look.main([self.page, "--looks", self.looks, "--facts"])
            return out.getvalue()
        self.assertIn("Chinese words in Songti SC", said("'Songti SC',serif", "最后一班渡轮"))
        self.assertNotIn("Chinese words", said("'Songti SC',serif", "The last ferry"))
        self.assertNotIn("Chinese words", said("-apple-system,sans-serif", "最后一班渡轮"))

    def test_the_finish_of_an_app(self):
        """A poster-green app with heavy type, a bare date field, letters as icons and line icons; then the same page made well."""
        bad = """<!doctype html><html><head><meta charset=utf-8><style>body{margin:0;background:#bfe6c0;font:700 17px/1.5 sans-serif;color:#122}h1{font-size:34px;margin:16px}h2{font-size:30px;margin:16px}
.c{background:#fff;border-radius:20px;height:96px;margin:12px;padding:12px}.k{display:inline-grid;place-items:center;width:40px;height:40px;border-radius:12px;background:#274}nav{position:fixed;bottom:0;left:0;right:0;height:64px;background:#fff;display:flex}nav button{flex:1;border:0;background:none}svg{fill:none;stroke:#122;width:24px;height:24px}%s</style></head><body>
<h1>Good morning, you</h1><h2>Three things today</h2><div class=c><span class=k>餐</span> Lunch with the whole team</div><div class=c><span class=k>车</span> Taxi to the airport at five</div><div class=c><input type=date value=2026-12-25 aria-label=Day> Pick a day</div>
<nav><button aria-current=page>%s</button><button><svg viewBox="0 0 24 24"><path d="M4 4h16v16H4Z"/></svg></button><button><svg viewBox="0 0 24 24"><path d="M4 4h16v16H4Z"/></svg></button></nav></body></html>"""
        line, solid = '<svg viewBox="0 0 24 24"><path d="M4 4h16v16H4Z"/></svg>', '<svg viewBox="0 0 24 24"><path fill="currentColor" d="M4 4h16v16H4Z"/></svg>'

        def said(css, icon):
            pathlib.Path(self.page).write_text(bad % (css, icon), encoding="utf-8")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                look.main([self.page, "--app", "--looks", self.looks, "--out", os.path.join(self.dir.name, "out")])
            return out.getvalue()
        out = said("", line)
        for part in ("a flat block of #bee6c0", "% of the characters are bold", "more than one large text: 'Good morning' 34", "one character as a picture: 餐 车", "1 bare date", "the icon of the current tab is a line", "3 of 3 surfaces have no edge"):
            self.assertIn(part, out)
        self.assertNotIn("finish", said("body{background:#f6f5f3;font-weight:400}h1{font-size:22px;font-weight:600}h2{font-size:16px;font-weight:400}.k{display:none}.c{box-shadow:0 0 0 .5px #ddd}input{opacity:0}", solid))

    def test_the_edges_of_a_phone(self):
        def said(css, first=""):
            pathlib.Path(self.page).write_text("<!doctype html><html><head><meta charset=utf-8><meta name=theme-color content='#0b4a82'><style>body{margin:0;background:#cde8c2}#a{position:relative;margin:auto;height:100vh;background:#0b4a82;color:#fff}" + css + "</style></head><body>" + first + "<div id=a>Run</div></body></html>", encoding="utf-8")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                look.main([self.page, "--looks", self.looks, "--app", "--out", os.path.join(self.dir.name, "out")])
            return out.getvalue()
        off = said("#a{max-width:390px}")
        self.assertIn("strip behind the clock at 390: #cde8c2 above #0b4a82", off)
        self.assertIn("not filled at 440: 25px", off)
        self.assertIn("strip behind", said("#t{position:fixed;top:0;left:0;right:0;height:12px;background:#0b4a82}", "<div id=t></div>"), "covered by the app: Safari may ignore it")
        good = said("#t{position:fixed;top:0;left:0;right:0;height:12px;background:#0b4a82;z-index:1;pointer-events:none}", "<div id=t></div>")
        self.assertNotIn("strip behind", good)
        self.assertNotIn("not filled", good)
        self.assertIn("strip behind", said("#t{position:fixed;top:0;left:0;right:0;height:12px;background:#0b4a82;z-index:-1}", "<div id=t></div>"))


class Current(unittest.TestCase):
    def test_it_goes_out_of_date(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "now.md")
            pathlib.Path(p).write_text("# Now\n\nChecked: 2026-12-26\n", encoding="utf-8")
            self.assertEqual(look.stale(p, datetime.date(2027, 3, 26)), "")
            self.assertIn("91 days ago, on 2026-12-26", look.stale(p, datetime.date(2027, 3, 27)))
            self.assertEqual(look.stale(os.path.join(d, "none.md")), "")

    def test_the_file_that_ships_has_a_date(self):
        self.assertIn("days ago", look.stale(today=datetime.date(2100, 1, 1)))

    def test_no_other_file_names_a_system_version(self):
        """Only now.md (and the list of sources) may say which system is the current one."""
        root = SCRIPTS.parent
        for p in [root / "SKILL.md", *(root / "references").glob("*.md")]:
            if p.name not in ("now.md", "sources.md"):
                self.assertNotRegex(p.read_text(encoding="utf-8"), r"iOS \d\d|Android \d\d", p.name)


class Distance(unittest.TestCase):
    def test_one_family_or_not(self):
        facts = {"ground": ["#e6ecdd"], "ink": [], "accent": []}
        looks = [{"name": "green", "ground": ["#e9efd8"]}, {"name": "rose", "ground": ["#f0e8e6"]}, {"name": "deep", "ground": ["#17342a"]}]
        self.assertEqual([n for n, _ in look.near(facts, looks)], ["green"])

    def test_its_own_record(self):
        facts = {"ground": ["#cde8c2", "#0b4a82"], "ink": ["#10242e"], "accent": ["#f26a12"]}
        own = {"name": "own", "ground": ["#cde8c2", "#181818"], "ink": ["#10242e"], "accent": ["#f26a12"]}
        self.assertEqual(look.near(facts, [own]), [])
        self.assertEqual([n for n, _ in look.near(facts, [dict(own, name="other", ink=["#4a2010"])])], ["other"])

    def test_greys_are_no_choice(self):
        facts = {"ground": ["#ffffff", "#f5f5f5"], "ink": ["#111111"], "accent": []}
        self.assertEqual(look.near(facts, [{"name": "A", "ground": ["#ffffff"], "ink": ["#111111"], "accent": []}]), [])


if __name__ == "__main__":
    unittest.main()
