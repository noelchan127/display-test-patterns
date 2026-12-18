# Nitpixel: notes for AI agents

Read this first, whichever AI tool you are (Claude, Codex, Gemini, etc.). `CLAUDE.md` and `GEMINI.md` only point here. Keep it up to date when how the repo is built, tested or released changes. `README.md` is for people.

## Working with the owner
- The owner reviews results, not code. Make the changes, test them, push them and report back in plain language; don't ask him to run commands, edit files, merge or tag.
- Several AIs may work on this repo and review each other. Keep commits small and clearly described.
- Commit as `Noel Chan <noelchan127@users.noreply.github.com>`, plus any attribution trailer your tool requires.

## What it is
- Nitpixel: display test patterns. One self-contained offline page, `nitpixel.html`, for tuning any display. No build step.
- Renamed from Display Test Patterns (repo `display-test-patterns`) in December 2026. The old web address `/display-test-patterns/` is forwarded to `/nitpixel/` by a folder in the `noelchan127.github.io` repo; never create a repo named `display-test-patterns` again.
- It must never load anything from the internet or use network APIs (fetch, XMLHttpRequest, WebSocket, etc.). Links to the repo and the GitHub Pages site are allowed.

## Making a change
1. Edit `nitpixel.html`.
2. Check it the way CI does (`.github/workflows/release.yml`, "check" job): no external `src`/`href`/`url()`/`@import`, no network APIs, and the inline script passes `node --check`. Then run the browser test, which CI also runs ("browser" job) and which must pass before a release: `pip install -r tests/requirements.txt && python -m playwright install chromium && python tests/browser_test.py` (set `NITPIXEL_PAGE` to test another copy). Extend it when you add patterns or behaviour, and look at visual changes in a headless browser yourself.
3. **Don't change the version** for ordinary changes. Note them in `.github/release-notes.md` for the next release.
4. If the change alters how the page looks, retake the README pictures in `docs/screenshots/` (1280 px wide, 1x scaling, fullscreen patterns at 1280×720; the version number is hidden in the `app-*` ones so they don't go out of date).
5. Push to `main`.

## Releasing (only when the owner explicitly says so)
- Bump the version in all five places, which CI checks match: `VERSION`, the `<meta name="app-version">` tag, the header (`>vX.Y.Z<`), the About section (`>X.Y.Z<`), and `.github/release-notes.md` (must mention the version).
- Push to `main`. The workflow publishes release `v<VERSION>` (asset `nitpixel-v<VERSION>.html`; releases up to v1.2.0 used `display-test-patterns-v<VERSION>.html`, and the Pages job accepts both) if it doesn't exist yet. A push whose version is already released publishes nothing.
- Every push to `main` then puts the **latest release's** page on GitHub Pages, so the website never shows unreleased work.
- Agent sessions can't push tags or use the releases API; the workflow does both.
- Check the run succeeded and the release has the file, then tell the owner.

## Page internals worth knowing
- Animated patterns (`anim:1`: Motion clarity, Frame skipping) run their own requestAnimationFrame loop (`moTick`) that measures the refresh rate and dropped frames. They draw everything once, then redraw only what changed; the canvas carries `_key` to know when a full redraw is needed. `req()` defers to that loop while it runs. The loop stops completely while the preview is scrolled out of view (and not fullscreen); the IntersectionObserver restarts it. Keep it that way: an idle page should use no CPU.
- Patterns with an option row declare `opts` (array of `[name, r, g, b, ...]`) and keep the chosen index in `o`; read it with `opt()`.
- Canvases are sized to the inside of their frame's border and aligned to whole screen pixels (`inner`, `align`, `paint`); the browser test checks this at 1x–3x scaling.

## Supporting older and unusual devices
- Older TV browsers and iOS before 14.5 lack some CSS: put a plain fallback value before any `clamp()`/`min()`/`max()` declaration; flexbox `gap` has a margin fallback under the `.nogap` class (set by a feature test at the top of the script); `#fs` uses top/right/bottom/left, not `inset`; the preview has a height fallback where `aspect-ratio` is missing. Fullscreen falls back to the `webkit`-prefixed API, or to the page's own full-window view.
- Windows High Contrast (`forced-colors`) needs the selected-button and swatch rules kept.
- The browser test's `devices` step checks every pattern on a folded Galaxy Fold, phone landscape, iPad, Nest Hub, 175% laptop, portrait monitor, super ultrawide and a 4K TV browser. Add a device there if you find one that breaks.

## Gotchas
- Use `gh api` (REST) rather than GraphQL `gh` commands, which may be blocked in agent sessions.
