## Display Test Patterns 1.2.0

Download **display-test-patterns-v1.2.0.html** below, save it anywhere on your computer and double-click it to open in your browser. It works fully offline. You can also use it online at [noelchan127.github.io/display-test-patterns](https://noelchan127.github.io/display-test-patterns/).

### New patterns
- **Motion clarity:** the same test object moving at the same speed in every row, with each row lower down shown at half the frame rate (for example 240, 120, 60 and 30 fps on a 240 Hz screen). Shows motion blur, ghosting and stutter. Choose the speed (120–3840 px/s), 2–6 rows and four backgrounds; it measures your refresh rate and counts dropped frames as it runs
- **Frame skipping:** one box lights per frame; a photo with a slow shutter (the page suggests one for your refresh rate) shows whether the monitor really displays every frame
- **Chroma 4:4:4:** coloured text and single-pixel colour stripes that blur if the connection reduces colour detail (4:2:2 or 4:2:0)
- **Edges & overscan:** edge lines, 1–5% guides and a pixel checkerboard to spot cropping or scaling, mostly on TVs

### Improvements
- **White clipping** can be shown full screen or as a 25% or 10% window, for OLEDs that dim large bright areas
- New **What about flicker?** note on checking PWM flicker with a phone's slow-motion video, and a tip to set your refresh rate before the motion tests
- On touchscreens, a tap in fullscreen first brings back the controls instead of changing pattern
- Animated patterns redraw only what changes and pause while scrolled out of view, leaving more headroom at high refresh rates

### Fixes
- The preview now lands exactly on screen pixels at 125% and 150% display scaling (it was offset by up to half a pixel and cropped by 2px, which could blur fine patterns)
- Keyboard focus returns after leaving fullscreen; Space on the fullscreen Exit button exits; screen-reader announcements work in fullscreen
- Text samples no longer cut off on phones; the fullscreen hint no longer runs under the Exit button on tablet-width windows
- Works on older TV browsers that lack ResizeObserver

### Behind the scenes
- A browser test now opens the page in a headless browser on every change, checking every pattern at several display scalings, and must pass before a release is published

### For the next release
- **New name: Nitpixel.** Display Test Patterns is now called Nitpixel. The download is `nitpixel-vX.Y.Z.html`, the web version is at [noelchan127.github.io/nitpixel](https://noelchan127.github.io/nitpixel/), and old links forward to the new addresses
- About section: new link to all my apps at [noelchan127.github.io](https://noelchan127.github.io/)
