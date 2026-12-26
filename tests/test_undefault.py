"""Run: python3 -m unittest discover -s tests"""
import contextlib
import io
import json
import os
import re
import sys
import tempfile
import time
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.join(os.path.dirname(HERE), "skills", "undefault")
sys.path.insert(0, os.path.join(SKILL, "scripts"))
import undefault  # noqa: E402
from tells import RETIRED, T  # noqa: E402


def run(*argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = undefault.main(list(argv))
    return code, out.getvalue()


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = os.path.realpath(self.tmp.name)
        os.mkdir(os.path.join(self.dir, ".git"))  # stops the config lookup here
        self.addCleanup(self.tmp.cleanup)

    def write(self, name, text):
        p = os.path.join(self.dir, name)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            f.write(text)
        return p

    def ids(self, files, *args):
        for n, t in files.items():
            self.write(n, t)
        return {x["id"] for x in json.loads(run("scan", self.dir, "--json", *args)[1])}


# id: (source that must trigger it, close neighbour that must not)
CASES = {
    "C1": ({"a.css": ".h{background:linear-gradient(90deg,#6366f1,#a855f7)}"}, {"a.css": ".h{background:linear-gradient(90deg,#1d6b45,#2f8f60)}"}),
    "C2": ({"a.tsx": '<button className="bg-indigo-600">Go</button>'}, {"a.tsx": '<button className="bg-accent">Go</button>'}),
    "C3": ({"a.tsx": '<h1 className="bg-clip-text text-transparent">x</h1>'}, {"a.css": "h1{color:#111}"}),
    "C4": ({"a.css": ":root{--bg:#F4F1EA}body{background:var(--bg)}"}, {"a.css": "body{background:#ffffff}.card{background:#F4F1EA}"}),
    "C5": ({"a.css": "body{background:#0a0a0a}a{color:#c6ff00}"}, {"a.css": "body{background:#0a0a0a}a{color:#8899aa}"}),
    "C6": ({"a.css": ".hero{background:#ffd93d}"}, {"a.css": ".badge{background:#ffd93d}"}),
    "C7": ({"a.css": "body{background:#0f172a}"}, {"a.css": "body{color:#0f172a}"}),
    "C9": ({"a.tsx": '<div className="blur-3xl"/>'}, {"a.css": ".x{filter:blur(4px)}"}),
    "C10": ({"a.tsx": '<div className="shadow-indigo-500/50"/>'}, {"a.css": ".x{box-shadow:0 0 0 2px #0044aa}"}),
    "T1": ({"a.css": "body{font-family:Inter,sans-serif}"}, {"a.css": "body{font-family:'Tiempos Text',Georgia,serif}"}),
    "T2": ({"a.css": "h1{font-family:'Space Grotesk'}"}, {"a.css": "h1{font-family:'Tiempos Text'}"}),
    "T3": ({"a.html": "<h1>Build <em>faster</em></h1>"}, {"a.html": "<h1>Build faster</h1><p><em>x</em></p>"}),
    "T4": ({"a.css": ".e{text-transform:uppercase;letter-spacing:.08em}"}, {"a.css": "th{text-transform:uppercase;letter-spacing:.04em}"}),
    "T5": ({"a.tsx": '<i className="font-mono"/>' * 6}, {"a.tsx": '<code className="font-mono"/>' * 2}),
    "T6": ({"a.html": "<style>body{font-family:'Tiempos Text',serif}</style>"}, {"a.html": "<style>@font-face{font-family:T;src:url(t.woff2)}body{font-family:T}</style>"}),
    "L2": ({"a.tsx": '<div className="h-12 w-12 rounded-xl bg-primary/10"/>' * 3}, {"a.tsx": '<div className="h-12 w-12 rounded-xl bg-primary/10"/>'}),
    "L3": ({"a.tsx": "<Hero/><LogoCloud/><Features/><HowItWorks/><Testimonials/><Pricing/><Faq/>"}, {"a.tsx": "<Hero/><Features/><Pricing/>"}),
    "L4": ({"a.html": "<p>10,000+ teams</p>"}, {"a.html": "<p>1,238 orders</p>"}),
    "L5": ({"a.html": "<b>01</b><b>02</b><b>03</b>"}, {"a.html": "<td>12</td><td>40</td><td>9</td>"}),
    "L6": ({"a.css": ".b{background:linear-gradient(#eee 1px,transparent 1px)}"}, {"a.css": ".b{background:#eee}"}),
    "K1": ({"a.css": ":root{--radius:0.625rem;--primary:oklch(0.205 0 0)}"}, {"a.css": ":root{--radius:0.25rem;--primary:oklch(0.5 0.1 150)}"}),
    "K2": ({"a.tsx": '<div className="rounded-2xl p-4 shadow-lg"/>' * 6}, {"a.tsx": '<div className="rounded-2xl p-4 shadow-lg"/>'}),
    "K3": ({"a.tsx": '<div className="bg-white/10 backdrop-blur-md"/>' * 3}, {"a.css": ".nav{position:sticky;-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px)}"}),
    "K4": ({"a.css": ".c{border-left:4px solid #0a0}"}, {"a.css": ".c{border-left:1px solid #ddd}"}),
    "K5": ({"a.tsx": '<Button className="rounded-full">Save</Button>' * 4}, {"a.tsx": '<Avatar className="rounded-full"/>' * 4}),
    "K6": ({"a.tsx": '<i className="animate-ping rounded-full"/>'}, {"a.tsx": '<i className="rounded-full"/>'}),
    "K7": ({"a.tsx": "<BorderBeam/>"}, {"a.tsx": "<Border/>"}),
    "K8": ({"a.html": "<h3>\U0001F680 Fast</h3><h3>\U0001F512 Safe</h3>"}, {"a.html": "<h3>Fast</h3><p>ok \U0001F680</p>"}),
    "K9": ({"a.tsx": "<Sparkles/>"}, {"a.tsx": "<Pencil/>"}),
    "M1": ({"a.tsx": "<motion.div whileInView={{}}/>" * 3}, {"a.tsx": "<motion.div animate={{}}/>" * 3}),
    "M2": ({"a.css": ".x{transition:all .2s}"}, {"a.css": ".x{transition:opacity .2s}"}),
    "M3": ({"a.tsx": '<a className="hover:-translate-y-1"/>' * 2}, {"a.css": ".x:hover{background:#eee}"}),
    "M4": ({"a.css": ".x{transition-timing-function:cubic-bezier(.3,1,.6,1.6)}"}, {"a.css": ".x{transition-timing-function:cubic-bezier(.23,1,.32,1)}"}),
    "M5": ({"a.css": "@keyframes a{to{opacity:1}}"}, {"a.css": "@keyframes a{to{opacity:1}}@media (prefers-reduced-motion:reduce){*{animation:none}}"}),
    "W1": ({"a.html": "<p>一站式赋能团队</p>"}, {"a.html": "<p>把发票导入到账本</p>"}),
    "W2": ({"a.html": "<a>Get going →</a>"}, {"a.html": "<p>A → B</p>"}),
    "W3": ({"a.html": "<p>12 items · 2m ago · Beta</p>" * 2}, {"a.html": "<p>Lisbon · Porto</p>" * 2}),
    "W4": ({"a.html": "<p>Trusted by 10,000+ teams</p>"}, {"a.html": "<p>Used by the finance team</p>"}),
    "W5": ({"a.html": "<a>Learn more</a><a>了解更多</a>"}, {"a.html": "<a>Import a CSV</a><a>查看定价</a>"}),
    "W6": ({"a.tsx": "toast('Something went wrong')"}, {"a.tsx": "toast('Upload stopped at 40 MB. Your draft is saved.')"}),
    "W8": ({"a.html": "<td>John Doe</td>"}, {"a.html": "<td>Priya Raghunathan</td>"}),
    "Z1": ({"a.html": "<style>body{font-family:Inter,sans-serif}</style>" + "<p>把每一张发票都放进同一个账本里再开始核对数字</p>"},
           {"a.html": "<style>body{font-family:Inter,'PingFang SC',sans-serif}</style>" + "<p>把每一张发票都放进同一个账本里再开始核对数字</p>"}),
    "Z2": ({"a.tsx": '<h1 className="tracking-tight">把发票放进账本</h1>'}, {"a.tsx": '<h1 className="tracking-tight">Invoices</h1>'}),
    "Z3": ({"a.html": "<p>先导入,再核对</p><p>没有?重新上传</p>"}, {"a.html": "<p>先导入，再核对。没有？重新上传</p>"}),
    "P1": ({"a.tsx": "+20.1% from last month " * 3}, {"a.tsx": "+20.1% from last month"}),
    "P2": ({"a.tsx": "<h1>Welcome back, Sam</h1>"}, {"a.tsx": "<h1>3 invoices need review</h1>"}),
    "P4": ({"a.tsx": "<h1>How can I help you today?</h1>"}, {"a.tsx": "<h1>Contract v4, 2 clauses open</h1>"}),
    "P6": ({"a.css": "a{outline:none}"}, {"a.css": "a{outline:none}a:focus-visible{outline:2px solid #06c}"}),
    "P7": ({"a.html": "<title>Create Next App</title>"}, {"a.html": "<title>Ledgerline</title>"}),
}


# The same habits written as plain CSS or in Chinese. All of these were missed by the first version.
VARIANTS = {
    "K5": ".btn{border-radius:999px}", "K6": ".dot{animation:pulse 1.4s infinite}", "K3": ".card{backdrop-filter:blur(12px)}",
    "M3": ".card:hover{transform:translateY(-4px)}", "W4": "<p>加入 10,000+ 企业</p>", "W5": "<script>msg('操作成功！')</script>",
}


class Registry(unittest.TestCase):
    def test_shape(self):
        ids = [t["id"] for t in T]
        self.assertEqual(len(ids), len(set(ids)))
        for t in T:
            self.assertIn(t["sev"], ("must", "default", "craft"))
            self.assertIn(t["where"], ("any", "persuade", "operate"))
            self.assertIn(t["status"], ("active", "watch"))
            self.assertIn(t["gen"], (0, 1, 2, 3))
            self.assertTrue(t["signal"] and t["fix"], t["id"])
            for rx, n in t["find"]:
                re.compile(rx)
                self.assertGreaterEqual(n, 1)
            if t["probe"]:
                self.assertTrue(callable(getattr(undefault, t["probe"])))
        self.assertTrue(all(len(r) == 3 for r in RETIRED))

    def test_every_scannable_tell_has_a_case(self):
        self.assertEqual({t["id"] for t in T if t["find"] or t["probe"]}, set(CASES))

    def test_docs_match_registry(self):
        with open(os.path.join(SKILL, "references", "tells.md"), encoding="utf-8") as f:
            self.assertEqual(f.read(), undefault.render_docs(), "run: undefault.py docs")


class Scan(Base):
    def test_config_allow_and_surface(self):
        page = {"a.css": "body{background:#F4F1EA;font-family:Inter}"}
        self.assertLessEqual({"C4", "T1"}, self.ids(page))
        self.assertNotIn("T1", self.ids(page, "--surface", "operate"))
        self.write(".undefault.json", json.dumps({"allow": {"C4": "flour brand"}}))
        self.assertNotIn("C4", self.ids(page))
        self.assertIn("flour brand", run("scan", self.dir)[1])

    def test_comments_and_ignores(self):
        self.assertNotIn("M2", self.ids({"a.css": "/* .x{transition:all .2s} */\n.y{color:red}"}))
        self.assertNotIn("M2", self.ids({"a.css": "/* undefault-ignore: M2 */\n.x{transition:all .2s}"}))

    def test_line_numbers_survive_comments(self):
        self.write("a.css", "/* one\ntwo */\n\n.x{transition:all .2s}")
        self.assertIn("a.css:4", run("scan", self.dir)[1])

    def test_i18n_json_is_copy_only(self):
        self.assertEqual({"W1"}, self.ids({"locales/en.json": '{"a":"Seamless sync","b":"bg-indigo-600"}'}))

    def test_plain_css_and_chinese_variants(self):
        for tid, src in VARIANTS.items():
            with self.subTest(tid):
                self.assertIn(tid, self.ids({"a.html": src if src[0] == "<" else "<style>%s</style>" % src}))

    def test_real_states_stay_quiet(self):
        css = ".spinner{animation:spin 1s linear infinite}.tag{border-radius:999px}.avatar{border-radius:999px}.toast{backdrop-filter:blur(8px)}"
        self.assertFalse({"K5", "K6", "K3", "M3"} & self.ids({"a.css": css}))

    def test_skips_dependencies(self):
        self.assertEqual(set(), self.ids({"node_modules/x/a.css": ".x{transition:all .2s}"}))

    def test_large_file_is_quick(self):
        self.write("a.tsx", '<h1 className="x">' + "<div className='p-4 rounded-xl'>text {value}</div>\n" * 16000)
        t = time.time()
        run("scan", self.dir, "--json")
        self.assertLess(time.time() - t, 10)


def pair(tid):
    def test(self):
        self.assertIn(tid, self.ids(CASES[tid][0]), "should fire")

    def quiet(self):
        self.assertNotIn(tid, self.ids(CASES[tid][1]), "should stay quiet")
    return test, quiet


for _id in CASES:
    _a, _b = pair(_id)
    setattr(Scan, "test_%s_fires" % _id, _a)
    setattr(Scan, "test_%s_quiet" % _id, _b)


class Gate(Base):
    def test_cycle(self):
        css = ":root{--ink:#111111}.a{color:#ff0000}"
        self.write("a.css", css)
        with self.assertRaises(SystemExit):
            run("gate", self.dir)
        self.assertEqual(0, run("freeze", self.dir)[0])
        self.assertEqual(0, run("gate", self.dir)[0])
        self.write("a.css", css + ".b{color:#ff0001;border-radius:17px;font-size:19px;box-shadow:0 1px 2px #000}")
        code, out = run("gate", self.dir)
        self.assertEqual(1, code)
        for want in ("#ff0001", "border-radius:17px", "font-size:19px", "elevation token"):
            self.assertIn(want, out)
        self.assertEqual(1, run("freeze", self.dir)[0], "baseline must not grow silently")
        self.assertEqual(0, run("freeze", self.dir, "--grow")[0])
        self.assertEqual(0, run("gate", self.dir)[0])

    def test_a_second_use_of_a_known_value_is_new_debt(self):
        self.write("a.css", ".a{color:#ff0000}")
        run("freeze", self.dir)
        self.write("a.css", ".a{color:#ff0000}.b{color:#ff0000}")
        self.assertEqual(1, run("gate", self.dir)[0])

    def test_tokens_are_not_debt(self):
        self.write("a.css", ":root{--ink:#111;--r:8px}.a{color:var(--ink);border-radius:var(--r);box-shadow:none}")
        run("freeze", self.dir)
        with open(os.path.join(self.dir, ".undefault-baseline.json"), encoding="utf-8") as f:
            self.assertEqual({}, json.load(f)["values"])


class GateKnowsTheSystem(Base):
    """Drift that the first version let through, found by comparing it with checks written from scratch."""
    CONF = {"system": {"classes": ["text-sm"], "spacing": [0, 1, 2, 3, 4, 6], "retired": {"panel": "card", "button-primary": "btn"},
                       "elements": {"button": "Button in src/ui.tsx"}}}

    def gate(self, body, conf=None, css=""):
        self.write(".undefault.json", json.dumps(self.CONF if conf is None else conf))
        self.write("app.css", ".card { color: var(--ink); }" + css)
        run("freeze", self.dir)
        self.write("Extra.tsx", "export const Extra = () => (%s);" % body)
        return run("gate", self.dir)

    def test_drift_is_caught(self):
        for body in ['<p className="text-lg">a</p>', '<p className="md:text-3xl">a</p>', '<i className="rounded-xl" />', '<i className="rounded-t-2xl" />',
                     '<i className="shadow-md" />', '<i className="drop-shadow-lg" />', '<b className="font-bold">a</b>', '<b className="tracking-wide">a</b>',
                     '<i className="p-5" />', '<i className="-mt-5" />', '<i className="gap-x-7" />', '<i className="bg-white" />', '<i className="bg-[teal]" />',
                     '<i style={{ fontSize: 17 }} />', "<i style={{ padding: '10px 14px' }} />", '<i className="button-primary" />',
                     "<i className={cn('flex', open && 'panel')} />", "<i className={`flex ${a ? 'b' : 'c'} panel`} />", '<button className="p-2">Pay</button>']:
            with self.subTest(body=body):
                code, out = self.gate(body)
                self.assertEqual(1, code, out)

    def test_ordinary_code_passes(self):
        for body in ['<p className="text-sm text-center font-mono">a</p>', '<i className="rounded-none shadow-none w-5 h-7" />', '<i className="p-4 mt-2 mx-auto" />',
                     '<div role="tabpanel" aria-label="panel">panel</div>', "<i style={{ width: pct + '%' }} />", "<i style={{ '--p': pct, padding: 0 }} />",
                     "<i className={kind === 'panel' ? 'card' : 'flex'} />", '<i className="text-[var(--ink)] bg-accent" />', '<Button>Pay</Button>']:
            with self.subTest(body=body):
                code, out = self.gate(body)
                self.assertEqual(0, code, out)

    def test_message_names_the_replacement(self):
        self.assertIn("Use btn", self.gate('<i className="button-primary" />')[1])
        self.assertIn("Use Button in src/ui.tsx", self.gate("<button>a</button>")[1])
        self.assertIn("0, 1, 2, 3, 4, 6", self.gate('<i className="p-5" />')[1])

    def test_tailwind_theme_steps_belong_to_the_system(self):
        theme = "@theme { --text-lg: 18px; --radius-xl: 12px; --color-blue-500: #123; }"
        body = '<i className="text-lg rounded-xl rounded-t-xl bg-blue-500" />'
        self.assertEqual(0, self.gate(body, {}, theme)[0])
        self.assertEqual(1, self.gate(body, {})[0])

    def test_undeclared_rules_stay_silent(self):
        self.assertEqual(0, self.gate('<button className="p-5 panel">a</button>', {})[0])

    def test_literal_spacing_in_css(self):
        self.gate("<i />")
        self.write("app.css", ".card { color: var(--ink); } .x { padding: 9px 15px; }")
        self.assertEqual(1, run("gate", self.dir)[0])
        self.write("app.css", ".card { color: var(--ink); } .x { padding: 0 var(--s2); margin: 0 auto; }")
        self.assertEqual(0, run("gate", self.dir)[0])

    def test_freeze_lists_stock_steps_to_declare(self):
        self.write("A.tsx", '<i className="text-xs" />')
        self.assertIn("text-xs x1", run("freeze", self.dir)[1])


class Speed(Base):
    def test_a_big_drawing_does_not_stall_the_scan(self):
        self.write("index.html", "<style>.a{color:#111}</style><svg><path d='" + "M12.5 40.25L8 9 " * 12000 + "'/></svg>")
        t = time.time()
        run("scan", self.dir)
        self.assertLess(time.time() - t, 5)


class Census(Base):
    def test_counts(self):
        self.write("a.css", ".a{font-size:14px;color:#111}.b{font-size:14px;padding:13px}.c{font-size:15px}")
        c = json.loads(run("census", self.dir, "--json")[1])
        self.assertEqual({"14px": 2, "15px": 1}, c["font sizes"])
        self.assertEqual({"13px": 1}, c["spacing off the 4px grid"])

    def test_fallbacks_are_not_extra_families(self):
        self.write("a.css", "body{font-family:Söhne,'PingFang SC','Noto Sans SC',sans-serif}")
        self.assertEqual({"Söhne": 1}, json.loads(run("census", self.dir, "--json")[1])["font families"])


if __name__ == "__main__":
    unittest.main()
