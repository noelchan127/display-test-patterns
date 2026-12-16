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
- **White clipping 25% and 10% windows on phones and small screens:** the patches were squeezed to thin strips by their numbers; the numbers now go inside the patches when space is tight, so the patches stay big enough to judge
- **Fullscreen on older TV browsers and older Safari:** the fullscreen view now fills the screen on browsers without newer layout features or with only the older (prefixed) fullscreen controls, and the preview no longer collapses to nothing there
- **Frame skipping:** the photo instruction wraps onto two lines on narrow screens instead of being squashed
- **Edges & overscan:** the centre guide line no longer runs through the captions
- **Accessibility:** the theme button's spoken name now matches its visible text, and the setup and About sections are labelled regions for screen readers
- **Touchscreens:** tapping in fullscreen now steps through a pattern's options (White clipping window sizes, Uniformity fields, Motion backgrounds) and then moves on to the next pattern, instead of looping through the options forever
- **All 12 patterns visible on wider screens:** the pattern buttons wrap onto a second row instead of hiding the last three off to the right
- **Uses no power while idle:** the motion tests now stop completely while scrolled out of view, instead of keeping the frame loop running
- **Phone in landscape:** the Text & sharpness samples no longer get cut off in the preview
- **Motion clarity on short or narrow windows:** the moving objects stay inside their own rows, and the header line shortens instead of running off the edge
- **White balance on narrow phones:** "Cool" and "Warm" no longer run into each other
- In the small white windows, the numbers sit low and small inside the patches, leaving most of each patch clear
- Arrow keys now also move through the Motion speed and rows buttons; closing fullscreen after clicking the preview returns focus to the Fullscreen button
- **Older TVs and older iPhones/iPads (before iOS 14.5):** page margins, heading sizes and the spacing between buttons now hold up in browsers without newer CSS features
- **Windows High Contrast mode:** the selected pattern and option are highlighted again, and the colour swatches on the option buttons show
- **Folded Galaxy Fold and other very narrow phones:** the White balance wedge labels fit, and Text & sharpness hides any sample row that doesn't fit instead of cutting it in half
- Browser test now also runs every pattern on eight more device shapes (folded Galaxy Fold, phone landscape, iPad, Nest Hub, 175% laptop, portrait monitor, super ultrawide, 4K TV browser) and in High Contrast mode, and checks patch sizes in the small white windows, fullscreen without the Fullscreen API, tapping through options, idle behaviour, and text fit on 320 px and landscape phones
