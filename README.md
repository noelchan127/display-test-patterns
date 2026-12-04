# Display Test Patterns

A single-page set of test patterns for tuning any monitor, TV or laptop screen by eye: black level, white clipping, gamma, gradients, white balance, colour and saturation, uniformity and burn-in, and text sharpness. Each pattern comes with notes on what you should see and what to adjust.

The page is one self-contained HTML file. It never connects to the internet, so it works offline.

## Using it

**Online:** open [noelchan127.github.io/display-test-patterns](https://noelchan127.github.io/display-test-patterns/). It's always the latest release.

**Offline:**

1. Download `display-test-patterns-vX.Y.Z.html` from the latest release.
2. Double-click it to open it in your browser.
3. Set browser zoom to 100% (Ctrl+0), pick a pattern and press **F** for fullscreen. Arrow keys switch patterns, and Esc exits.

The patterns are standard (SDR) content. For HDR, use the Windows HDR Calibration app.

## Releases

The version number is in `VERSION` and in the page's `app-version` tag; they must match. When `VERSION` changes on `main`, the release workflow checks the page and publishes release `vX.Y.Z` with the versioned file attached. Release notes come from `.github/release-notes.md`. After each push to main, the latest release's page is also published to GitHub Pages.

Dependabot checks monthly for newer versions of the GitHub Actions the workflow uses and opens a pull request when there is one.

## Reporting a problem

Use **Security → Report a vulnerability** on this page to report a problem privately; see [SECURITY.md](SECURITY.md).

## Licence

Copyright © 2026 Noel Chan. Display Test Patterns is free software: you can share and modify it under the terms of the GNU General Public License, version 3 or (at your option) any later version. See [LICENSE](LICENSE). It comes with no warranty.

The built-in Archivo font is under the SIL Open Font License 1.1; see [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).
