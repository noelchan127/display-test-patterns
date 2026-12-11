<!-- Changes for the next release (not released yet). When releasing, rewrite this file for the new version. -->
<!-- Next release:
- New patterns: Motion clarity (same-speed rows at full, half, quarter... frame rate, with speed, row and background choices and live refresh-rate and dropped-frame readout), Frame skipping (photo test for monitors that drop frames), Chroma 4:4:4, and Edges & overscan
- White clipping can be shown full screen or as a 25% or 10% window, for OLEDs that dim large bright areas
- New "What about flicker?" note on checking PWM flicker with a phone's slow-motion video
- Fixes: preview canvas now lands exactly on screen pixels at 125% and 150% scaling (it was offset by up to half a pixel and cropped by 2px); keyboard focus returns after fullscreen; Space on the fullscreen Exit button exits; screen-reader announcements work in fullscreen; text samples no longer cut off on phones; works on older TV browsers without ResizeObserver
- On touchscreens, a tap in fullscreen first brings back the controls instead of changing pattern
- Animated patterns redraw only what changes and pause drawing when scrolled out of view
- A browser test now runs on every change, and must pass before a release is published
- Second-review fixes: Frame skipping frame count now updates at 75–160 Hz; White clipping window labels fit on phones; fullscreen hint no longer runs under the Exit button on tablet-width windows; Edges & overscan caption stays inside the guides; phones show the 24px text line in fullscreen
-->
## Display Test Patterns 1.1.0

Download **display-test-patterns-v1.1.0.html** below, save it anywhere on your computer and double-click it to open in your browser. It works fully offline.

### What's new
- Added the online website address (`noelchan127.github.io/display-test-patterns`) to the About section
- Added a Light / Dark mode toggle in the header (in-memory only; the page still stores nothing) and broader browser theme compatibility for older and TV browsers
- Fixed Text & sharpness text clipping on desktop and mobile, and added `9px`–`24px` size labels to each line
- Improved pattern accuracy and notes: luminance-balanced Green/Magenta rows in White balance, touching `205`–`255` steps in Colour & saturation, symmetric Gamma alignment, fixed negative-scroll subpixel alignment, and added Limited vs Full RGB and dead/stuck pixel tips
- Fixed fullscreen interactions: clicking the hint bar no longer switches patterns, hint text matches the active pattern, `F` now toggles fullscreen closed, and keyboard focus stays inside fullscreen
- Scoped arrow keys so they no longer hijack the licence viewer or jump-scroll the page, added arrow-key stepping for Uniformity fields, and stopped pattern switches from filling browser Back history
- Added offline fallback copying for **Copy system info**, toggleable licence buttons with active state, and tighter CI checks
