# Display Test Patterns

A single-page set of test patterns for tuning any monitor, TV or laptop screen by eye: black level, white clipping, gamma, gradients, white balance, colour and saturation, uniformity and burn-in, and text sharpness. Each pattern comes with notes on what you should see and what to adjust.

The page is one self-contained HTML file. It never connects to the internet, so it works offline.

## Using it

1. Download `display-test-patterns-vX.Y.Z.html` from the latest release.
2. Double-click it to open it in your browser.
3. Set browser zoom to 100% (Ctrl+0), pick a pattern and press **F** for fullscreen. Arrow keys switch patterns, and Esc exits.

The patterns are standard (SDR) content. For HDR, use the Windows HDR Calibration app.

## Releases

The version number is in `VERSION` and in the page's `app-version` tag; they must match. When `VERSION` changes on `main`, the release workflow checks the page and publishes release `vX.Y.Z` with the versioned file attached. Release notes come from `.github/release-notes.md`.

## Licence

No licence yet. Copyright © 2026 Noel Chan. All rights reserved.
