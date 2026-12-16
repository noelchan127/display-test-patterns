"""Browser test for nitpixel.html.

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

PAGE = pathlib.Path(os.environ.get("NITPIXEL_PAGE") or pathlib.Path(__file__).resolve().parent.parent / "nitpixel.html").resolve().as_uri()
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


def idle(b):
    """Animated patterns stop their frame loop while the preview is scrolled away, and restart when it's back."""
    ctx = b.new_context(viewport={"width": 1280, "height": 720})
    pg = ctx.new_page()
    watch(pg, "idle")
    pg.add_init_script("""window._raf=0;const R=window.requestAnimationFrame.bind(window);
      window.requestAnimationFrame=cb=>{window._raf++;return R(cb);};""")
    pg.goto(PAGE + "#motion")
    pg.wait_for_timeout(500)
    pg.evaluate("document.getElementById('about').scrollIntoView()")
    pg.wait_for_timeout(300)
    pg.evaluate("window._raf=0")
    pg.wait_for_timeout(600)
    n = pg.evaluate("window._raf")
    check(n <= 2, f"motion keeps animating while scrolled out of view ({n} frames in 0.6 s)")
    pg.evaluate("window.scrollTo(0,0)")
    pg.wait_for_timeout(300)
    pg.evaluate("window._raf=0")
    pg.wait_for_timeout(400)
    check(pg.evaluate("window._raf") >= 10, "motion didn't restart when scrolled back into view")
    ctx.close()


DEVICES = [  # name, CSS width, height, pixel ratio, touch: odd shapes and sizes the 1x-3x sweep above doesn't cover
    ("folded Galaxy Fold", 280, 653, 3, True), ("phone landscape", 852, 393, 3, True), ("iPad mini", 744, 1133, 2, True),
    ("Nest Hub", 1024, 600, 1, True), ("laptop 175%", 1463, 823, 1.75, False), ("portrait monitor", 1080, 1920, 1, False),
    ("super ultrawide", 5120, 1440, 1, False), ("4K TV browser", 960, 540, 4, False)]


def devices(b):
    """Every pattern on each device: no sideways page scroll, canvas text inside the canvas (the Chroma sample sentences
    are meant to run off the edge), fullscreen fills the screen and its controls stay on screen."""
    for name, w, h, d, t in DEVICES:
        ctx = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=d, has_touch=t, is_mobile=t and w < 1100)
        pg = ctx.new_page()
        watch(pg, name)
        pg.add_init_script(TEXT_SPY)
        pg.goto(PAGE)
        pg.wait_for_timeout(250)
        check(not pg.evaluate("document.documentElement.scrollWidth>innerWidth+1"), f"{name}: page scrolls sideways")
        check("nogap" not in pg.evaluate("document.documentElement.className"), f"{name}: flexbox-gap fallback switched on in a modern browser")
        ids = pg.evaluate("[...document.querySelectorAll('#chips button')].map(b=>b.id.slice(2))")

        def text_inside(where, cid):
            for e in pg.evaluate("window._txt"):
                if e["c"] != cid or (e["t"].count(" · ") and "quick brown fox" in e["t"]):
                    continue
                x = e["x"] + e.get("tx", 0)
                left = x if e["a"] == "left" else x - e["w"] if e["a"] == "right" else x - e["w"] / 2
                check(left >= -0.5 and left + e["w"] <= e["W"] + 0.5, f"{name} {where}: text off the canvas: {e['t'][:40]}")
        def rows_fit(where, box):
            cut = pg.evaluate("""(sel)=>{const t=document.querySelector(sel),tb=t.getBoundingClientRect();
                return [...t.querySelectorAll('.l>div')].filter(e=>e.offsetParent&&e.getBoundingClientRect().bottom>tb.bottom+.5).map(e=>e.style.fontSize)}""", box + " .txt")
            check(not cut, f"{name} {where}: text sample rows cut off: {cut}")
        for pid in ids:
            pg.evaluate("window._txt=[]")
            pg.evaluate(f"location.hash='{pid}'")
            pg.wait_for_timeout(350 if pid in ("motion", "frameskip") else 100)
            text_inside(f"preview {pid}", "pc")
            if pid == "sharpness":
                rows_fit("preview", "#pv")
        pg.evaluate("location.hash='black'")
        pg.click("#go")
        pg.wait_for_timeout(200)
        for pid in ids:
            pg.evaluate("window._txt=[]")
            pg.evaluate(f"location.hash='{pid}'")
            pg.wait_for_timeout(400 if pid in ("motion", "frameskip") else 100)
            c = pg.evaluate("[document.getElementById('fc').width,document.getElementById('fc').height]")
            check(abs(c[0] - round(w * d)) <= 1 and abs(c[1] - round(h * d)) <= 1, f"{name} {pid}: fullscreen canvas {c} doesn't fill the screen")
            text_inside(f"fullscreen {pid}", "fc")
            if pid == "sharpness":
                rows_fit("fullscreen", "#fs")
            check(pg.evaluate("(()=>{const r=document.getElementById('hint').getBoundingClientRect();return r.left>=-.5&&r.right<=innerWidth+.5&&r.bottom<=innerHeight})()"),
                  f"{name} {pid}: fullscreen controls off screen")
        pg.keyboard.press("Escape")
        ctx.close()

    # Windows High Contrast: the selected pattern must still look different from the others
    ctx = b.new_context(viewport={"width": 1280, "height": 800}, forced_colors="active")
    pg = ctx.new_page()
    pg.goto(PAGE + "#gamma")
    pg.wait_for_timeout(150)
    bg = pg.evaluate("[...document.querySelectorAll('#chips button')].slice(1,3).map(b=>getComputedStyle(b).backgroundColor)")
    check(bg[0] != bg[1], f"High Contrast mode: selected pattern looks the same as the others {bg}")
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
    # White clipping has 3 window sizes: three more taps must reach Gamma, not loop through the sizes forever
    check(pg.evaluate("location.hash") == "#white", f"touch: expected White clipping, got {pg.evaluate('location.hash')}")
    for _ in range(3):
        pg.tap("#fs", position={"x": 200, "y": 300})
        pg.wait_for_timeout(120)
    check(pg.evaluate("location.hash") == "#gamma", f"touch: tapping through White clipping's options should reach Gamma, got {pg.evaluate('location.hash')}")
    ctx.close()


def old_browser(b):
    ctx = b.new_context()
    pg = ctx.new_page()
    watch(pg, "no ResizeObserver")
    pg.add_init_script("delete window.ResizeObserver; delete window.IntersectionObserver")
    pg.goto(PAGE + "#motion")
    pg.wait_for_timeout(500)
    ctx.close()

    # no Fullscreen API (iPhone, some TV browsers): the page's own fullscreen view must still fill the window
    ctx = b.new_context(viewport={"width": 1280, "height": 720})
    pg = ctx.new_page()
    watch(pg, "no Fullscreen API")
    pg.add_init_script("delete Element.prototype.requestFullscreen; delete Element.prototype.webkitRequestFullscreen;"
                       "delete Document.prototype.exitFullscreen; delete Document.prototype.webkitExitFullscreen")
    pg.goto(PAGE + "#edges")
    pg.click("#go")
    pg.wait_for_timeout(300)
    c = pg.evaluate(CANVAS_CHECK, "fc")
    check(c["bw"] == 1280 and c["bh"] == 720, f"no Fullscreen API: fullscreen canvas {c['bw']}x{c['bh']} doesn't fill the window")
    pg.keyboard.press("Escape")
    pg.wait_for_timeout(100)
    check(pg.evaluate("document.getElementById('fs').hidden"), "no Fullscreen API: Esc didn't close the fullscreen view")
    ctx.close()


TEXT_SPY = """window._txt=[];const F=CanvasRenderingContext2D.prototype.fillText;
CanvasRenderingContext2D.prototype.fillText=function(t,x,y,mw){const w=this.measureText(String(t)).width;
  window._txt.push({c:this.canvas.id,t:String(t),x,y,w:mw!==undefined?Math.min(w,mw):w,a:this.textAlign,W:this.canvas.width,tx:this.getTransform().e});return F.apply(this,arguments);};"""


def layout(b):
    """Text that must fit: frame-skip footer at 144 Hz, white-window labels and edges caption on a phone,
    the fullscreen hint at tablet widths, and the text sample rows in phone fullscreen."""
    # Frame skipping at a simulated 144 Hz: the footer must follow the measured rate
    ctx = b.new_context(viewport={"width": 1280, "height": 720})
    pg = ctx.new_page()
    watch(pg, "144 Hz")
    pg.add_init_script("""const o=window.requestAnimationFrame.bind(window);let t=1000;
      window.requestAnimationFrame=cb=>o(()=>{t+=1000/144;cb(t);});""" + TEXT_SPY)
    pg.goto(PAGE + "#frameskip")
    pg.wait_for_timeout(800)
    foot = [e["t"] for e in pg.evaluate("window._txt") if "shutter" in e["t"]]
    check(foot and "about 18 frames" in foot[-1], f"Frame skipping footer at 144 Hz: {foot[-1:] or 'none drawn'}")
    ctx.close()

    # phone: 10% white window labels must not overlap; edges caption inside the 5% guide
    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=3)
    pg = ctx.new_page()
    watch(pg, "phone text")
    pg.add_init_script(TEXT_SPY)
    pg.goto(PAGE + "#white")
    pg.wait_for_timeout(200)
    for i in (2, 3):
        pg.evaluate("window._txt=[]")
        pg.click(f"#fields button:nth-child({i})")
        pg.wait_for_timeout(150)
        labs = [e for e in pg.evaluate("window._txt") if e["c"] == "pc" and e["t"].isdigit()]
        rows = {}
        for e in labs:
            rows.setdefault(round(e["y"]), []).append((e["x"] - e["w"] / 2, e["x"] + e["w"] / 2))
        clash = [y for y, r in rows.items() for a, c in zip(sorted(r), sorted(r)[1:]) if a[1] > c[0]]
        check(len(labs) == 20 and not clash, f"White clipping window {i}: {len(labs)} labels, overlapping rows {clash}")
        # the patches themselves must stay big enough to judge (at least 8 CSS px tall), not squeezed by their labels
        e = labs[0]
        tall = pg.evaluate("""(e)=>{const c=document.getElementById('pc'),x=c.getContext('2d'),xx=Math.round(e.tx+e.x-e.w/2-2);
            const d=x.getImageData(xx,0,1,c.height).data;let best=0,run=0;
            for(let y=0;y<c.height;y++){const v=d[y*4];if(v===235&&d[y*4+1]===235)run++;else{best=Math.max(best,run);run=0;}}return Math.max(best,run)}""", e)
        check(tall >= 24, f"White clipping window {i}: patches only {tall} screen pixels tall on a phone")
    pg.evaluate("window._txt=[]")
    pg.evaluate("location.hash='edges'")
    pg.wait_for_timeout(200)
    for e in pg.evaluate("window._txt"):
        if e["c"] == "pc":
            left = e["x"] - e["w"] / 2 if e["a"] == "center" else e["x"]
            check(left >= e["W"] * .05 and left + e["w"] <= e["W"] * .95, f"Edges text crosses the 5% guide: {e['t']}")
    ctx.close()

    # 320 px phone: White balance Cool/Warm labels apart; Motion header inside the canvas, also while measuring
    ctx = b.new_context(viewport={"width": 320, "height": 568}, device_scale_factor=2)
    pg = ctx.new_page()
    watch(pg, "320 px")
    pg.add_init_script(TEXT_SPY)
    pg.goto(PAGE + "#balance")
    pg.wait_for_timeout(200)
    t = [e for e in pg.evaluate("window._txt") if e["c"] == "pc" and e["t"] in ("Cool", "Warm")]
    cools = sorted((e["x"], e["x"] + e["w"]) for e in t if e["t"] == "Cool")
    warms = sorted((e["x"] - e["w"], e["x"]) for e in t if e["t"] == "Warm")
    check(cools and all(c[1] <= w[0] for c, w in zip(cools, warms)), f"White balance: Cool and Warm overlap at 320 px {cools} {warms}")
    pg.evaluate("window._txt=[]")
    pg.evaluate("location.hash='motion'")
    pg.wait_for_timeout(30)
    pg.wait_for_timeout(600)
    for e in pg.evaluate("window._txt"):
        if e["c"] == "pc" and e["a"] == "left":
            check(e["x"] + e["w"] <= e["W"] + 0.5, f"Motion text runs off the right edge at 320 px: {e['t']}")
    ctx.close()

    # short window, 6 motion rows: every moving object stays inside its own row
    ctx = b.new_context(viewport={"width": 640, "height": 340})
    pg = ctx.new_page()
    watch(pg, "short motion")
    pg.add_init_script("""window._img=[];const D=CanvasRenderingContext2D.prototype.drawImage;
      CanvasRenderingContext2D.prototype.drawImage=function(i,x,y){if(this.canvas.id==='pc')window._img.push([y,i.height,this.canvas.height]);return D.apply(this,arguments);};""")
    pg.goto(PAGE + "#motion")
    pg.click("#mrow button:nth-of-type(5)")
    pg.wait_for_timeout(100)
    pg.evaluate("window._img=[]")
    pg.wait_for_timeout(500)
    bad = pg.evaluate("""(()=>{const hb=34,n=6;return window._img.filter(([y,h,H])=>{const lh=(H-hb)/n,k=Math.floor((y-hb)/lh);
        return k<0||k>=n||y+h>Math.round(hb+(k+1)*lh)})})()""")
    check(not bad, f"Motion objects cross into the next row in a short window: {bad[:3]}")
    ctx.close()

    # phone landscape: text samples fit in the preview, not only in fullscreen
    ctx = b.new_context(viewport={"width": 844, "height": 390}, device_scale_factor=3)
    pg = ctx.new_page()
    pg.goto(PAGE + "#sharpness")
    pg.wait_for_timeout(200)
    cut = pg.evaluate("""(()=>{const t=document.querySelector('#pv .txt'),tb=t.getBoundingClientRect();
        return [...t.querySelectorAll('.l>div')].filter(e=>e.offsetParent&&e.getBoundingClientRect().bottom>tb.bottom+.5).map(e=>e.style.fontSize)})()""")
    check(not cut, f"text rows cut off in the phone landscape preview: {cut}")
    ctx.close()

    # fullscreen hint must not run under the Exit button
    for w in (620, 680, 760, 1024):
        ctx = b.new_context(viewport={"width": w, "height": 700})
        pg = ctx.new_page()
        pg.goto(PAGE + "#motion")
        pg.click("#go")
        pg.wait_for_timeout(200)
        r = pg.evaluate("""(()=>{const k=document.getElementById('hk').getBoundingClientRect(),x=document.getElementById('x').getBoundingClientRect(),
            h=document.getElementById('hint').getBoundingClientRect();const ke=document.getElementById('hk'),clipped=getComputedStyle(ke).overflow==='hidden'||ke.scrollWidth<=ke.clientWidth+1;
            return [k.right<=x.left+.5,clipped,x.right<=h.right+.5,h.left>=0,h.right<=innerWidth]})()""")
        check(all(r), f"fullscreen hint at {w}px: text under Exit button or off screen {r}")
        ctx.close()

    # text sample rows fit in phone fullscreen, portrait and landscape
    for w, h in ((390, 844), (844, 390)):
        ctx = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=3)
        pg = ctx.new_page()
        pg.goto(PAGE + "#sharpness")
        pg.click("#go")
        pg.wait_for_timeout(200)
        cut = pg.evaluate("""(()=>{const t=document.querySelector('#fs .txt'),tb=t.getBoundingClientRect();
            return [...t.querySelectorAll('.l>div')].filter(e=>e.offsetParent&&e.getBoundingClientRect().bottom>tb.bottom+.5).map(e=>e.style.fontSize)})()""")
        check(not cut, f"text rows cut off in phone fullscreen {w}x{h}: {cut}")
        ctx.close()


with sync_playwright() as p:
    browser = p.chromium.launch()
    steps = [(f"patterns at {s[0]}x", lambda s=s: patterns_at_scale(browser, *s)) for s in SCALES]
    steps += [("behaviour", lambda: behaviour(browser)), ("touch", lambda: touch(browser)), ("idle", lambda: idle(browser)), ("devices", lambda: devices(browser)), ("old browser", lambda: old_browser(browser)), ("text layout", lambda: layout(browser))]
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
