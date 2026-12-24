# Design

The look matches https://dpdpa.gattyworks.com, whose live guide is at /design.

## Banner and mark

In South India, people draw a kolam at the front door: a grid of dots with a line
that loops around them. The skill has 49 checks, and seven rows of seven dots make
49. `design/banner.svg` shows that kolam with one unbroken line. `design/mark.svg`
is the smallest version: four dots, one line. Do not turn the mark, break its line,
or show it under 20 pixels.

## Mascot

Saakshi ("witness" in Hindi and Sanskrit) is a folded evidence sheet. The eyes are
lowered curves and the mouth is small. Never give Saakshi round eyes or a wide smile.
The sheet stands for the promise of the audit: a finding shows its evidence, or says
"not found".

Saakshi and the banner do not use the flag, the Ashoka Chakra, the national emblem,
a seal, or a certification mark. This engineering aid is not an official project.

## Colors

Red oxide `#9E2B1C`, turmeric `#FFC531`, ink `#2B0F14`, white `#FFFFFF`.

## Files

- `design/banner.svg`: README banner. All letters are outlines, so it needs no font.
- `design/mark.svg`: the mark.
- `design/mascot.svg` and `design/mascot-animated.svg`: Saakshi, still and blinking.
  The blink stops with prefers-reduced-motion.
- `design/banner.html`: a local page that shows the banner and its colors.

The letters are drawn from Anek Latin by Ek Type, SIL Open Font License 1.1.

## History

Versions before 2.1.0 used a pixel Saakshi with saffron, white, and green bands.
