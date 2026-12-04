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
