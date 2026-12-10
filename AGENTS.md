# Display Test Patterns: notes for AI agents

Read this first, whichever AI tool you are (Claude, Codex, Gemini, etc.). `CLAUDE.md` and `GEMINI.md` only point here. Keep it up to date when how the repo is built, tested or released changes. `README.md` is for people.

## Working with the owner
- The owner reviews results, not code. Make the changes, test them, push them and report back in plain language; don't ask him to run commands, edit files, merge or tag.
- Several AIs may work on this repo and review each other. Keep commits small and clearly described.
- Commit as `Noel Chan <noelchan127@users.noreply.github.com>`, plus any attribution trailer your tool requires.

## What it is
- One self-contained offline page, `display-test-patterns.html`, for tuning any display. No build step.
- It must never load anything from the internet or use network APIs (fetch, XMLHttpRequest, WebSocket, etc.). Links to the repo and the GitHub Pages site are allowed.

## Making a change
1. Edit `display-test-patterns.html`.
2. Check it the way CI does (`.github/workflows/release.yml`, "check" job): no external `src`/`href`/`url()`/`@import`, no network APIs, and the inline script passes `node --check`. Look at it in a headless browser for visual changes.
3. **Don't change the version** for ordinary changes. Note them in `.github/release-notes.md` for the next release.
4. Push to `main`.

## Releasing (only when the owner explicitly says so)
- Bump the version in all five places, which CI checks match: `VERSION`, the `<meta name="app-version">` tag, the header (`>vX.Y.Z<`), the About section (`>X.Y.Z<`), and `.github/release-notes.md` (must mention the version).
- Push to `main`. The workflow publishes release `v<VERSION>` (asset `display-test-patterns-v<VERSION>.html`) if it doesn't exist yet. A push whose version is already released publishes nothing.
- Every push to `main` then puts the **latest release's** page on GitHub Pages, so the website never shows unreleased work.
- Agent sessions can't push tags or use the releases API; the workflow does both.
- Check the run succeeded and the release has the file, then tell the owner.

## Gotchas
- Use `gh api` (REST) rather than GraphQL `gh` commands, which may be blocked in agent sessions.
