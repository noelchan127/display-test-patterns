## Nitpixel 1.3.0

**Display Test Patterns is now called Nitpixel.** Same test patterns, new name and address.

Download **nitpixel-v1.3.0.html** below, save it anywhere on your computer and double-click it to open in your browser. It works fully offline. You can also use it online at [noelchan127.github.io/nitpixel](https://noelchan127.github.io/nitpixel/). Old links to Display Test Patterns forward to the new addresses.

### Works on more devices
- **Touchscreens:** tapping in fullscreen now steps through a pattern's options (White clipping window sizes, Uniformity fields, Motion backgrounds) and then moves on to the next pattern, instead of looping through the options forever
- **Phones and small screens:** the White clipping 25% and 10% windows keep their patches big enough to judge, with small numbers tucked inside; Text & sharpness hides any sample line that doesn't fit instead of cutting it in half (including phones in landscape); Motion clarity's moving objects stay inside their rows and its top line shortens to fit; White balance labels no longer collide; Frame skipping's photo tip wraps onto two lines
- **Older TVs and older iPhones/iPads (before iOS 14.5):** fullscreen fills the screen, the preview keeps its size, and page margins, headings and button spacing hold up in browsers without newer features
- **Windows High Contrast mode:** the selected pattern and option are highlighted, and the colour swatches show
- **Wider screens:** all 12 pattern buttons are visible, wrapping onto a second row instead of hiding the last three off to the right

### Improvements
- **Uses no power while idle:** the motion tests stop completely while scrolled out of view
- **Edges & overscan:** the centre guide line no longer runs through the captions
- **Keyboard and screen readers:** arrow keys also move through the Motion speed and rows buttons; focus returns to the Fullscreen button after leaving fullscreen; the theme button's spoken name matches its text; sections are labelled for screen readers
- About section: a link to all my apps at [noelchan127.github.io](https://noelchan127.github.io/)

### Behind the scenes
- The browser test now also runs every pattern on eight more device shapes (folded Galaxy Fold, phone landscape, iPad, Nest Hub, 175% laptop, portrait monitor, super ultrawide and a 4K TV browser) and in High Contrast mode, and checks tapping through options, idle behaviour and text fit on small phones
