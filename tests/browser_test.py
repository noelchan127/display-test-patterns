"""Browser test for display-test-patterns.html.

Opens the page offline in headless Chromium and checks every pattern at several display
scalings, in the preview and in fullscreen, plus the keyboard, touch, focus and
animation behaviour. Exits with status 1 and a list of failures if anything is wrong.

Run:  pip install -r tests/requirements.txt && python -m playwright install chromium
      python tests/browser_test.py
"""
import os
import pathlib
import sys

from playwright.sync_api import sync_playwright

PAGE = pathlib.Path(os.environ.get("DTP_PAGE") or pathlib.Path(__file__).resolve().parent.parent / "display-test-patterns.html").resolve().as_uri()
SCALES = [(1, 1920, 1080), (1.25, 1536, 864), (1.5, 1707, 960), (2, 1280, 800), (3, 390, 844)]
failures = []


def check(ok, what):
    if not ok:
        failures.append(what)
        print("FAIL:", what)


def watch(page, label):
    """Fail on script errors, console errors and any request that leaves the file."""
    page.on("pageerror", lambda e: check(False, f"{label}: script error: {e}"))
    page.on("console", lambda m: m.type == "error" and check(False, f"{label}: console error: {m.text}"))

    def route(r):
        if r.request.url.startswith("file:") or r.request.url.startswith("data:"):
            r.continue_()
        else:
            check(False, f"{label}: page tried to load {r.request.url}")
            r.abort()

    page.route("**/*", route)


CANVAS_CHECK = """(id)=>{const c=document.getElementById(id),d=devicePixelRatio,a=c.getBoundingClientRect();
  return {bw:c.width,bh:c.height,cw:Math.round(a.width*d),ch:Math.round(a.height*d),
          lx:Math.abs(a.left*d-Math.round(a.left*d)),ty:Math.abs(a.top*d-Math.round(a.top*d))}}"""


def patterns_at_scale(b, dpr, w, h):
    label = f"{dpr}x {w}x{h}"
    ctx = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=dpr)
    pg = ctx.new_page()
    watch(pg, label)
    pg.goto(PAGE)
    pg.wait_for_timeout(300)
    ids = pg.evaluate("[...document.querySelectorAll('#chips button')].map(b=>b.id.replace(/^p-/,''))")
    check(len(ids) >= 12, f"{label}: expected at least 12 patterns, found {len(ids)}")
    for i, pid in enumerate(ids):
        pg.click(f"#chips button:nth-child({i + 1})")
        pg.wait_for_timeout(120)
        c = pg.evaluate(CANVAS_CHECK, "pc")
        check(c["bw"] == c["cw"] and c["bh"] == c["ch"], f"{label} {pid}: preview canvas not 1:1 with screen pixels {c}")
        check(c["lx"] < 0.05 and c["ty"] < 0.05, f"{label} {pid}: preview canvas off the pixel grid {c}")
        chip = pg.evaluate("""(()=>{const b=document.querySelector('#chips [aria-pressed=true]').getBoundingClientRect(),
            r=document.getElementById('chips').getBoundingClientRect();return b.left>=r.left-1&&b.right<=r.right+1})()""")
        check(chip, f"{label} {pid}: selected pattern button scrolled out of view")
        if pid == "sharpness":
            cut = pg.evaluate("""(()=>{const t=document.querySelector('#pv .txt')||document.querySelector('.txt'),tb=t.getBoundingClientRect();
                return [...t.querySelectorAll('.l>div')].filter(e=>e.offsetParent&&e.getBoundingClientRect().bottom>tb.bottom+.5).map(e=>e.style.fontSize)})()""")
            check(not cut, f"{label}: text sample rows cut off at the bottom: {cut}")
    pg.click("#chips button:nth-child(1)")
    pg.click("#go")
    pg.wait_for_timeout(300)
    for pid in ids:
        c = pg.evaluate(CANVAS_CHECK, "fc")
        check(abs(c["bw"] - round(w * dpr)) <= 1 and abs(c["bh"] - round(h * dpr)) <= 1,
              f"{label} {pid}: fullscreen canvas {c['bw']}x{c['bh']} doesn't fill the screen")
        pg.keyboard.press("ArrowRight")
        pg.wait_for_timeout(100)
    pg.keyboard.press("Escape")
    ctx.close()


def behaviour(b):
    ctx = b.new_context(viewport={"width": 1600, "height": 900})
    pg = ctx.new_page()
    watch(pg, "behaviour")
    pg.goto(PAGE + "#black")
    pg.wait_for_timeout(300)

    # focus returns after fullscreen; Space on Exit exits; announcements not hidden in fullscreen
    pg.focus("#go")
    pg.keyboard.press("Enter")
    pg.wait_for_timeout(200)
    check(not pg.evaluate("!!document.getElementById('live').closest('[inert]')"), "live announcements hidden in fullscreen")
    pg.keyboard.press("f")
    pg.wait_for_timeout(300)
    check(pg.evaluate("document.activeElement.id") == "go", "focus not returned to the Fullscreen button")
    pg.keyboard.press("Enter")
    pg.wait_for_timeout(200)
    pg.keyboard.press("Tab")
    pg.keyboard.press(" ")
    pg.wait_for_timeout(200)
    check(pg.evaluate("document.getElementById('fs').hidden"), "Space on the Exit button didn't exit fullscreen")
    check(pg.evaluate("location.hash") in ("", "#black"), "Space on the Exit button changed the pattern")

    # option rows: Uniformity fields, White clipping window sizes, Motion background/speed/rows
    pg.evaluate("location.hash='white'")
    pg.wait_for_timeout(150)
    check(pg.evaluate("document.querySelectorAll('#fields button').length") == 3, "White clipping should offer 3 window sizes")
    pg.click("#fields button:nth-child(3)")
    pg.click("#go")
    pg.wait_for_timeout(300)
    px = pg.evaluate("""(()=>{const c=document.getElementById('fc'),x=c.getContext('2d'),W=c.width,H=c.height,
        p=(a,b)=>[...x.getImageData(a,b,1,1).data].slice(0,3).join(',');return [p(5,5),p(W-5,H-5),p(Math.round(W*.36),Math.round(H/2))]})()""")
    check(px[0] == "0,0,0" and px[1] == "0,0,0", f"10% white window: outside should be black, got {px[:2]}")
    check(px[2] == "255,255,255", f"10% white window: inside edge should be white, got {px[2]}")
    pg.keyboard.press("Escape")

    pg.evaluate("location.hash='motion'")
    pg.wait_for_timeout(200)
    check(not pg.evaluate("document.getElementById('mspd').hidden"), "Motion speed buttons not shown")
    pg.click("#mrow button:nth-of-type(5)")
    pg.click("#mspd button:nth-of-type(2)")
    sel = pg.evaluate("[...document.querySelectorAll('#mspd [aria-pressed=true],#mrow [aria-pressed=true]')].map(b=>b.textContent)")
    check(sel == ["240 px/s", "6"], f"Motion speed/rows buttons: got {sel}")
    pg.click("#go")
    pg.wait_for_timeout(500)
    pg.keyboard.press("3")
    pg.keyboard.press("+")
    pg.wait_for_timeout(1500)
    sel = pg.evaluate("[...document.querySelectorAll('#mspd [aria-pressed=true],#mrow [aria-pressed=true]')].map(b=>b.textContent)")
    check(sel == ["480 px/s", "3"], f"Motion keys + and 3: got {sel}")
    info = pg.evaluate("document.getElementById('sysbox')?document.getElementById('sysbox').textContent:''")

    # frame skipping: a different box lights on each consecutive frame
    pg.keyboard.press("ArrowRight")
    pg.wait_for_timeout(1200)
    lit = pg.evaluate("""new Promise(res=>{const c=document.getElementById('fc'),x=c.getContext('2d'),out=[];
        const f=()=>{const d=x.getImageData(0,0,c.width,c.height).data,W=c.width;let at=-1;
          for(const yy of [Math.round(c.height*.42),Math.round(c.height*.57)])for(let xx=0;xx<W&&at<0;xx+=4){const i=(yy*W+xx)*4;if(d[i]>250&&d[i+1]>250)at=yy*W+xx;}
          out.push(at);if(out.length<10)requestAnimationFrame(f);else res(out)};requestAnimationFrame(f)})""")
    check(all(a >= 0 for a in lit) and len(set(lit)) >= 8, f"Frame skipping boxes don't advance each frame: {lit}")
    pg.keyboard.press("Escape")
    ctx.close()


def touch(b):
    ctx = b.new_context(viewport={"width": 390, "height": 844}, has_touch=True, is_mobile=True, device_scale_factor=3)
    pg = ctx.new_page()
    watch(pg, "touch")
    pg.goto(PAGE + "#black")
    pg.tap("#go")
    pg.wait_for_timeout(2900)
    pg.tap("#fs", position={"x": 200, "y": 300})
    pg.wait_for_timeout(150)
    check(pg.evaluate("location.hash") == "#black", "touch: first tap after controls fade should only show them")
    pg.tap("#fs", position={"x": 200, "y": 300})
    pg.wait_for_timeout(150)
    check(pg.evaluate("location.hash") != "#black", "touch: second tap should go to the next pattern")
    ctx.close()


def old_browser(b):
    ctx = b.new_context()
    pg = ctx.new_page()
    watch(pg, "no ResizeObserver")
    pg.add_init_script("delete window.ResizeObserver; delete window.IntersectionObserver")
    pg.goto(PAGE + "#motion")
    pg.wait_for_timeout(500)
    ctx.close()


with sync_playwright() as p:
    browser = p.chromium.launch()
    steps = [(f"patterns at {s[0]}x", lambda s=s: patterns_at_scale(browser, *s)) for s in SCALES]
    steps += [("behaviour", lambda: behaviour(browser)), ("touch", lambda: touch(browser)), ("old browser", lambda: old_browser(browser))]
    for name, run in steps:
        try:
            run()
        except Exception as e:  # a step that can't finish is a failure; carry on with the rest
            check(False, f"{name}: stopped: {str(e).splitlines()[0]}")
    browser.close()

if failures:
    print(f"\n{len(failures)} problem(s) found.")
    sys.exit(1)
print("All browser checks passed.")
