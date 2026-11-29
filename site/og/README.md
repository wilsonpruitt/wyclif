Source for `site/static/og.png` (1200x630), the social-preview image. To regenerate: make a `fonts/` folder next to
`og.html` holding `EBGaramond-VF.ttf`, `EBGaramond-Italic-VF.ttf` and `Inter-VF.ttf` (from
`~/wroot-labs/brand/design-system/fonts/`; not committed), then screenshot at 1200x630:
`"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --hide-scrollbars --force-device-scale-factor=1 --window-size=1200,630 --screenshot=../static/og.png file://$PWD/og.html`
