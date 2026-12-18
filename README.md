# Nitpixel

**Display test patterns.** A single-page set of test patterns for tuning any monitor, TV or laptop screen by eye: black level, white clipping (full screen or a 25% / 10% window for OLEDs), gamma, gradients, white balance, colour and saturation, uniformity and burn-in, motion clarity, frame skipping, text sharpness, chroma 4:4:4, and edges and overscan. Each pattern comes with notes on what you should see and what to adjust, and the motion tests measure your actual refresh rate and dropped frames.

The page is one self-contained HTML file. It never connects to the internet, so it works offline.

## Screenshots

<picture>
<source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/app-dark.png">
<img src="docs/screenshots/app-light.png" alt="Nitpixel with the Colour and saturation pattern open: pattern buttons at the top, the preview, and notes on what you should see and what to adjust">
</picture>

Some of the patterns in fullscreen:

<table>
<tr>
<td width="50%" align="center"><img src="docs/screenshots/gradients.png" alt="Smooth grey, red, green, blue and near-black ramps"><br>Gradients</td>
<td width="50%" align="center"><img src="docs/screenshots/white-balance.png" alt="Grey steps above grids of slightly cooler, warmer, greener and pinker greys"><br>White balance</td>
</tr>
<tr>
<td width="50%" align="center"><img src="docs/screenshots/motion-clarity.png" alt="The same moving block at 60, 30, 15 and 7.5 frames per second, with measured refresh rate and dropped frames"><br>Motion clarity</td>
<td width="50%" align="center"><img src="docs/screenshots/text-sharpness.png" alt="Text from 9 to 24 pixels on white and black, above fine line patterns"><br>Text &amp; sharpness</td>
</tr>
<tr>
<td width="50%" align="center"><img src="docs/screenshots/chroma-444.png" alt="Coloured text on coloured backgrounds, above one-pixel colour line patterns"><br>Chroma 4:4:4</td>
<td width="50%" align="center"><img src="docs/screenshots/edges-overscan.png" alt="Coloured outlines 1, 2, 3 and 5 percent in from the screen edge"><br>Edges &amp; overscan</td>
</tr>
</table>

These pictures are scaled down, so don't judge your screen by them. Open the page itself for that.

## Using it

**Online:** open [noelchan127.github.io/nitpixel](https://noelchan127.github.io/nitpixel/). It's always the latest release.

**Offline:**

1. Download `nitpixel-vX.Y.Z.html` from the latest release.
2. Double-click it to open it in your browser.
3. Set browser zoom to 100% (Ctrl+0), pick a pattern and press **F** for fullscreen. ← → switch patterns, ↑ ↓ step through a pattern's options (Uniformity fields, White clipping window sizes, Motion clarity backgrounds), and **F** or Esc exits. In Motion clarity, **+** and **−** change the speed and **2**–**6** set the number of rows. Clicking or tapping in fullscreen steps through the pattern's options and then on to the next pattern; on a touchscreen, the first tap after the controls fade just shows them again.

The patterns are standard (SDR) content. For HDR, use the Windows HDR Calibration app.

## Earlier name

Until version 1.2.0 the app was called Display Test Patterns. Old links to its web address and repository forward here.

## Releases

The version number appears in five places that must match: `VERSION`, the page's `app-version` tag, the header, the About section and `.github/release-notes.md`. Every push and pull request runs the checks and a browser test (`tests/browser_test.py`) that opens the page in headless Chromium and checks every pattern at several display scalings. When `VERSION` changes on `main`, and both pass, the workflow publishes release `vX.Y.Z` with the versioned file attached. Release notes come from `.github/release-notes.md`. After each push to main, the latest release's page is also published to GitHub Pages.

Dependabot checks monthly for newer versions of the GitHub Actions the workflow uses and of Playwright (used by the browser test), and opens a pull request when there is one.

## Reporting a problem

Use **Security → Report a vulnerability** on this page to report a problem privately; see [SECURITY.md](SECURITY.md).

## Licence

Copyright © 2026 Noel Chan. Nitpixel is free software: you can share and modify it under the terms of the GNU General Public License, version 3 or (at your option) any later version. See [LICENSE](LICENSE). It comes with no warranty.

The built-in Archivo font is under the SIL Open Font License 1.1; see [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).
