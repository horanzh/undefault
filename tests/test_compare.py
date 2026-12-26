import importlib.util, io, os, sys, tempfile, unittest
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("compare", os.path.join(HERE, "..", "skills", "undefault", "scripts", "compare.py"))
sys.dont_write_bytecode = True
compare = importlib.util.module_from_spec(spec)
spec.loader.exec_module(compare)


class Difference(unittest.TestCase):
    def test_split_into_columns_still_counts(self):
        self.assertEqual(compare.difference(["128 份文档 · 更新于 3 天前"], ["更新于 3 天前", "128 份文档"]), ([], []))

    def test_missing_word(self):
        self.assertEqual(compare.difference(["Save", "Discard"], ["Save"]), (["Discard"], []))

    def test_number_must_match_as_a_whole(self):
        self.assertEqual(compare.difference(["90"], ["900 of 1,000"]), (["90"], []))
        self.assertEqual(compare.difference(["1,000"], ["900 of 1,000."]), ([], []))

    def test_number_at_the_end_of_a_sentence(self):
        line = "Ready by January 6."
        self.assertEqual(compare.difference([line], [line]), ([], []))

    def test_icons_are_listed_apart(self):
        self.assertEqual(compare.difference(["📷 拍照识别", "✦"], ["拍照识别"]), ([], ["✦"]))


OLD = """<!doctype html><html><head><style>button{height:44px}</style></head><body><h1>Bill 7</h1><button onclick="m.textContent='Saved'">Save</button>
<button onclick="m.textContent='Gone'">Delete</button><p id=m></p></body></html>"""


class Looks(unittest.TestCase):
    liked = {"lead": 5.2, "peak": 68, "body": 13, "boxes": 1, "count": 46}

    def test_clear_page_is_quiet(self):
        self.assertEqual(compare.looks(self.liked, 1920), [])

    def test_much_text_without_a_lead(self):
        self.assertIn("nothing leads", compare.looks({**self.liked, "lead": 1.7, "peak": 22, "count": 149}, 1920)[0])

    def test_short_page_may_be_even(self):
        self.assertEqual(compare.looks({**self.liked, "lead": 1.9, "count": 51}, 1920), [])

    def test_grid_of_lines(self):
        self.assertIn("16 boxes", compare.looks({**self.liked, "boxes": 16}, 1920)[0])

    def test_phones_are_not_judged(self):
        self.assertEqual(compare.looks({**self.liked, "lead": 1, "boxes": 30, "count": 200}, 390), [])


    def test_a_large_chart_leads(self):
        v = {**self.liked, "lead": 2, "count": 120, "room": 1000000, "charts": [{"k": "chart", "area": 300000, "seen": 1}]}
        self.assertEqual(compare.looks(v, 1920), [])

    def test_as_clear_as_the_old_page_is_enough(self):
        v = {**self.liked, "lead": 2.3, "count": 120}
        self.assertEqual(compare.looks(v, 1920, {"lead": 2.4}), [])


class Priorities(unittest.TestCase):
    chart = {"k": "chart", "area": 300000, "seen": 1}
    small = {"k": "small", "area": 3000, "seen": 1}

    def page(self, charts, heads=()):
        return {"charts": charts, "heads": list(heads)}

    def test_same_charts_and_order(self):
        p = self.page([self.chart, self.small], [["Trend", 0, 20], ["Plans", 600, 620]])
        self.assertEqual(compare.priorities(p, p, 1920), [])

    def test_shrunk_chart(self):
        out = compare.priorities(self.page([self.chart]), self.page([{**self.chart, "area": 90000}]), 1920)
        self.assertEqual(out, ["the largest chart has 30% of the area it had"])

    def test_chart_below_the_first_view(self):
        self.assertIn("below it", compare.priorities(self.page([self.chart]), self.page([{**self.chart, "seen": 0.1}]), 1920)[0])

    def test_lost_charts(self):
        out = compare.priorities(self.page([self.chart] + [self.small] * 5), self.page([]), 1920)
        self.assertEqual(out, ["1 charts before, 0 now", "5 small charts before, 0 now"])

    def test_order_turned_round(self):
        old, new = [["Trend", 0, 20], ["Plans", 600, 620]], [["Plans", 0, 20], ["Trend", 600, 620]]
        self.assertEqual(compare.priorities(self.page([], old), self.page([], new), 1920), ["'Plans' came after 'Trend' and now comes before it"])

    def test_side_by_side_is_not_an_order(self):
        old, new = [["Trend", 0, 20], ["Plans", 10, 30]], [["Plans", 0, 20], ["Trend", 600, 620]]
        self.assertEqual(compare.priorities(self.page([], old), self.page([], new), 1920), [])

    def test_phones_may_stack(self):
        self.assertEqual(compare.priorities(self.page([self.chart]), self.page([]), 390), [])

    def test_pushed_out_while_running(self):
        self.assertIn("0 of 1", compare.after_a_while([self.chart], [{**self.chart, "seen": 0}])[0])
        self.assertEqual(compare.after_a_while([self.chart], [self.chart]), [])


@unittest.skipUnless(compare.find_chrome() and not os.environ.get("CI"), "needs Chrome")
class InChrome(unittest.TestCase):
    def run_on(self, new, old=OLD, width="390"):
        with tempfile.TemporaryDirectory() as d:
            for n, t in (("old", old), ("new", new)):
                with open(os.path.join(d, n + ".html"), "w", encoding="utf-8") as f:
                    f.write(t)
            out = io.StringIO()
            with redirect_stdout(out):
                code = compare.main([os.path.join(d, "old.html"), os.path.join(d, "new.html"), "--width", width])
        return code, out.getvalue()

    def test_same_content_passes(self):
        code, out = self.run_on(OLD.replace("<h1>Bill 7</h1>", "<h2>Bill <b>7</b></h2>"))
        self.assertEqual(code, 0, out)

    def test_finds_lost_control_changed_reply_and_small_target(self):
        code, out = self.run_on(OLD.replace("'Saved'", "'Stored'").replace("height:44px", "height:30px").replace("Delete", "Remove"))
        self.assertEqual(code, 1)
        for x in ("control not found: Delete", "missing text: 'Saved'", "added text: 'Stored'", "small target"):
            self.assertIn(x, out)

    def test_segmented_control_counts_its_track_but_a_toolbar_does_not(self):
        row = '<div style="display:flex;padding:%dpx"><button style="height:38px">Save</button><button style="height:38px">Delete</button></div>'
        page = OLD[:OLD.index("<button")] + row + OLD[OLD.index("<p id=m>"):]
        for pad, small in ((3, False), (8, True)):
            self.assertEqual("small target" in self.run_on(page % pad)[1], small)

    def test_lost_button_is_not_confused_with_a_longer_word(self):
        old = OLD.replace("Save<", "确认<").replace("Delete<", "待确认<")
        new = old.replace(">确认<", ">好<")
        code, out = self.run_on(new, old)
        self.assertIn("control not found: 确认", out)
        self.assertNotIn("Gone", out)

    def test_a_drawn_point_on_a_map_is_clicked(self):
        """A shape has no click() of its own; without this the whole comparison stopped at the first one."""
        old = OLD.replace("</body>", """<svg width=60 height=60><g role=button tabindex=0 aria-label="Stop 4" onclick="m.textContent='Fourth stop'"><circle cx=30 cy=30 r=28 /></g></svg><button onclick="m.textContent='Last'">After</button></body>""")
        code, out = self.run_on(old.replace("Fourth stop", ""), old)
        self.assertIn("missing text: 'Fourth stop' (click Stop4)", out)
        self.assertNotIn("script error", out)

    def test_name_with_more_words_still_matches(self):
        code, out = self.run_on(OLD.replace("<button onclick=\"m.textContent='Saved'\">Save", "<button aria-label=\"Save bill\" onclick=\"m.textContent='Saved'\">Save"))
        self.assertEqual(code, 0, out)

    def test_growing_list_that_pushes_the_chart_away(self):
        page = """<!doctype html><html><head><style>body{margin:0}#q{%s}p{height:80px;margin:0}.c{display:flex;align-items:flex-end;gap:9px;width:400px;height:160px}.c i{width:40px;background:#08c}</style></head><body>
<div id=q></div><div class=c>""" + "".join(f'<i style="height:{h}px"></i>' for h in (40, 90, 60, 140, 110, 70)) + """</div>
<script>setInterval(()=>{if(q.children.length<12)q.append(document.createElement('p'))},9000)</script></body></html>"""
        fixed, growing = page % "height:300px;overflow:auto", page % ""
        self.assertIn("0 of 1 charts", self.run_on(growing, fixed, "1280")[1])
        self.assertNotIn("two minutes", self.run_on(fixed, fixed, "1280")[1])

    def test_section_that_fades_in_on_scroll_counts(self):
        page = """<!doctype html><html><head><style>body{margin:0}.r{opacity:0;transition:opacity .4s}.r.in{opacity:1}</style></head><body><h1>Top</h1><div style="height:3000px"></div>
<section class=r><p>%s</p></section><script>new IntersectionObserver(es=>es.forEach(e=>e.isIntersecting&&e.target.classList.add('in'))).observe(document.querySelector('.r'))</script></body></html>"""
        old, lost = page % "Open until nine", page % "Open"
        self.assertEqual(self.run_on(old, old)[0], 0)
        self.assertIn("missing text: 'Open until nine'", self.run_on(lost, old)[1])

    def test_app_with_its_own_scroll_area(self):
        page = """<!doctype html><html><head><style>body{margin:0}#a{position:fixed;inset:0;display:flex;flex-direction:column}main{flex:1;overflow:auto}p{height:500px;margin:0}</style></head><body>
<div id=a><main><p>Top</p><p>Middle</p><p>Middle too</p>%s</main></div></body></html>"""
        code, out = self.run_on(page % "", page % "<p>Last one</p>")
        self.assertEqual(code, 1)
        self.assertIn("missing text: 'Last one'", out)

    def test_result_that_arrives_after_a_short_wait_counts(self):
        page = """<!doctype html><html><body><button style="min-width:80px;height:44px" onclick="setTimeout(()=>{o.textContent='%s'},500)">Find</button><p id=o></p></body></html>"""
        code, out = self.run_on(page % "Three rooms", page % "Four rooms")
        self.assertIn("missing text: 'Four rooms' (click Find)", out)

    def test_answer_that_comes_sooner_is_not_new_text(self):
        page = """<!doctype html><html><head><style>button{min-width:80px;height:44px}</style></head><body><button onclick="setTimeout(()=>{o.textContent='Four rooms'},%d)">Find</button>%s<p id=o></p></body></html>"""
        more = "".join(f"<button>Other {i}</button>" for i in range(9))
        code, out = self.run_on(page % (300, more), page % (950, more))
        self.assertEqual(code, 0, out)

    def test_running_count_is_one_line(self):
        page = """<!doctype html><html><head><style>button{min-width:80px;height:44px}</style></head><body><b id=n>%s</b>%s<script>let n=30;document.onclick=()=>{n--;document.all.n.textContent=%s}</script></body></html>"""
        buttons = "".join(f"<button>Go {i}</button>" for i in range(9))
        code, out = self.run_on(page % ("Time", buttons, "'Time'"), page % ("Time", buttons, "n+'s'"))
        self.assertIn("more values of one running count", out)
        self.assertEqual(out.count("missing text"), 1, out)

    def test_text_on_a_painted_layer_is_left_to_the_eye(self):
        page = """<!doctype html><html><head><style>section{position:relative;z-index:0;height:300px;color:%s}section::before{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(#123,#000)}</style></head><body><section>Night falls</section><p style="color:%s">Plain words</p></body></html>"""
        code, out = self.run_on(page % ("#fff", "#eee"), page % ("#fff", "#222"))
        self.assertNotIn("Night falls", out)
        self.assertIn("Plain words", out)

    def test_words_laid_over_a_panel_are_read_against_the_panel(self):
        page = """<!doctype html><html><head><style>section{position:relative;height:300px}.panel{position:absolute;inset:0;background:#123}p{position:absolute;top:100px;left:20px;color:%s}</style></head><body><section><div class="panel"></div><p>On the panel</p></section></body></html>"""
        self.assertNotIn("contrast", self.run_on(page % "#fff", page % "#eee")[1])
        self.assertIn("contrast 1.2: On the panel", self.run_on(page % "#234", page % "#eee")[1])

    def test_the_address_of_the_page_is_not_a_change(self):
        page = """<!doctype html><html><body><button style="min-width:80px;height:44px" onclick="o.textContent=location.href+'#a'">Share</button><p id=o></p></body></html>"""
        code, out = self.run_on(page, page.replace("Share", "Share", 1) + "<!-- new -->")
        self.assertEqual(code, 0, out)

    def test_sheet_that_waits_below_an_app_is_not_clicked(self):
        page = """<!doctype html><html><head><style>body{margin:0}#app{position:relative;height:100vh;overflow:hidden}button{min-width:80px;height:44px}#s{position:absolute;inset:0;transform:translateY(100%%)%s}#s.open{transform:none}</style></head><body><div id="app"><button onclick="s.className='open'">Play</button><div id="s"><p>Now playing</p><button onclick="s.className='';this.previousSibling.textContent='Closed'">Close</button></div></div></body></html>"""
        code, out = self.run_on(page % ";visibility:hidden}#s.open{visibility:visible", page % "")
        self.assertEqual(code, 0, out)

    def test_name_in_two_sections_has_no_order(self):
        page = """<!doctype html><html><head><style>h2{margin:0;height:60px}section{height:400px}</style></head><body><section><h2>%s</h2></section><section><h2>%s</h2></section><section><h2>%s</h2></section></body></html>"""
        code, out = self.run_on(page % ("Tripe", "Menu", "Tripe"), page % ("Tripe", "Menu", "Tripe"), "1920")
        self.assertEqual(code, 0, out)

    def test_second_run_remembers_the_old_page(self):
        import time
        old = "<!doctype html><html><body><h1>Kept %d</h1><button style='min-width:80px;height:44px'>Go</button></body></html>" % time.time_ns()
        first = self.run_on(old, old)
        self.assertEqual(first, self.run_on(old, old))
        self.assertEqual(first[0], 0)

    def test_closed_drawer_beside_the_screen_is_not_on_the_page(self):
        page = """<!doctype html><html><head><style>body{margin:0}button{height:44px}aside{position:fixed;top:0;right:0;width:300px;height:100%%;%s}aside.on{transform:none;visibility:visible}</style></head><body>
<button onclick="d.classList.add('on')">Cart</button><aside id=d><p>Your cart is empty</p></aside></body></html>"""
        parked, hidden = page % "transform:translateX(100%)", page % "visibility:hidden"
        self.assertEqual(self.run_on(hidden, parked)[0], 0)

    def test_smooth_scrolling_is_not_taken_for_a_covered_button(self):
        page = """<!doctype html><html><head><style>html{scroll-behavior:smooth}body{margin:0}header{position:fixed;top:0;left:0;right:0;height:64px;background:#fff}button{height:44px}</style></head><body><header>Shop</header>
<div style="height:2600px"></div><button onclick="m.textContent='Yes'">Ask</button><p id=m></p><div style="height:2600px"></div></body></html>"""
        self.assertEqual(self.run_on(page, page)[0], 0)

    def test_white_text_on_a_picture_beside_it_is_left_to_the_eye(self):
        page = """<!doctype html><html><head><style>body{margin:0}.h{position:relative;height:500px}svg{position:absolute;inset:0;width:100%%;height:100%%}h1{position:relative;color:#fff;margin:0;padding:200px 40px}</style></head><body>
<div class=h>%s<h1>Sea</h1></div></body></html>"""
        sky = page % "<svg><rect width=100% height=100% fill='#123'/></svg>"
        self.assertNotIn("contrast", self.run_on(sky, sky)[1])
        self.assertIn("contrast 1.0", self.run_on(page % "", sky)[1])

    def test_wide_page_with_many_lined_boxes_is_reported(self):
        boxes = '<div style="border:1px solid #888;width:300px;height:62px">Box</div>' * 11
        code, out = self.run_on(OLD.replace("<h1>Bill 7</h1>", "<h1>Bill 7</h1>" + boxes), width="1600")
        self.assertIn("look: 11 boxes", out)
        self.assertIn("first view:", out)


if __name__ == "__main__":
    unittest.main()
