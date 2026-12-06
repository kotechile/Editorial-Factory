---
title: "Hygrometer Calibration: Your Humidity Display Is Lying: Check It With Table Salt"
vertical: home_diagnostics_tech
meta_title: "Your Humidity Display Is Lying: Check It With Table Salt"
meta_description: "A table-salt bag and 8 hours will tell you whether the humidity number you act on is real. Then set the dehumidifier by a band, not a number."
primary_keyword: hygrometer calibration
secondary_keywords: [salt test hygrometer, dehumidifier set point, indoor humidity 30-50 percent]
kind: evergreen
archetype: evergreen
evergreen: true
persona: homeowner_pro
one_big_thing: "A consumer humidity display is specified to a tolerance wider than the decisions made on it — the reference sensor chip in the trade promises an accuracy of 1.8 percent around its reading while a bag of damp table salt holds a 75 percent point for free, and the number it feeds should be a band of 30 to 50 percent relative humidity, not a target."
date: 2026-12-05
slug: your-humidity-display-is-lying
synthesis: false
sources:
  - https://www.energystar.gov/products/dehumidifiers
  - https://www.sensirion.com/products/catalog/SHT41
  - https://the-weather.com/how-to-calibrate-hygrometer-salt-test
---

<!-- lead -->
The thermostat on the wall says 48%. The dehumidifier on the floor says 61%. Same room, same air, and one of them is wrong by double digits. You have been making decisions on one of those numbers: whether to run the machine tonight, whether to worry about the joists, whether the basement needs money spent on it. Before spending another dollar, you can find out which display to trust with a tablespoon of table salt, a damp paper towel, a zip-lock bag and the eight hours you were going to spend asleep anyway [3].

<!-- tldr -->
## At a glance

This is a guide to hygrometer calibration for homeowners who act on a thermostat or dehumidifier reading. A free table-salt test exposes how far your humidity display lies, and the finding is that the set point it feeds should be a 30 to 50 percent band, not a single number.

<!-- tension -->
## The big picture: the instrument nobody audits

Every other diagnostic tool in a homeowner's kit has a way to check it. The moisture meter gets cross-checked against its own scale. The thermal camera gets a temperature-difference window. The radon kit ships with a sealed-house protocol. The humidity display gets nothing — and in my own basement it ran two winters before I ever checked its number against anything, while it quietly decided whether the dehumidifier ran.

The stakes run in both directions, and the direction depends on which way the sensor errs. A display that reads 6 points low will hold a real 56 percent room in what looks like a comfortable 50. That 50 is the top of the indoor band ENERGY STAR — the joint federal energy-efficiency program — describes as generally recommended, above which mold growth may be promoted [1]. Flip the error and the cost flips with it: a display that reads 8 points high keeps a dehumidifier grinding through a whole heating season to chase a number that was never real. You pay for compressor hours to solve a problem that does not exist.

What makes this tolerable to ignore is that even the honest hardware is only so honest. The SHT41, the reference digital humidity sensor family that decent thermostats and climate-control equipment are built around, is specified at 1.8 percent relative humidity accuracy around its reading, with a spec ceiling of 2.5 percent [2]. That is the best case, from the chip the industry measures itself against. Cheaper displays embed older silicon or none they will name, so a double-digit disagreement between two devices in one room is not a scandal — it is the expected output of unverified parts. The interesting question is not which one is perfect. It is which one is wrong enough to matter, and the salt test answers that in one evening [3].

## By the numbers

- A sealed bag of damp table salt holds the air inside at about 75 percent relative humidity [3].
- The reference sensor chip's published accuracy ceiling is 2.5 percent relative humidity [2].
- The generally recommended indoor band runs from 30 to 50 percent, lower in a cold heating season [1].

<!-- tactical-insight -->
## What I'd watch: the salt test, then the band

Wet a tablespoon of table salt until it looks like wet sand — clumped, not soupy — and seal it in a zip-lock bag with the hygrometer. Leave it 6 to 8 hours at steady room temperature. The salt holds the water vapor pressure inside the bag below that of pure water, which pins the air at about 75 percent relative humidity, and it stays pinned as long as you can still see undissolved crystals [3]. My one caution after running this a few times: soupy salt dilutes the reference point, and the test then quietly stops testing anything.

The reading in the bag is the display's personal truth at 75%. If it reads 79, every reading it gives is about 4 points high, and you subtract 4 for the life of the device. If the display will not accept a calibration adjustment, write the offset on painter's tape and stick it to the back. Calibration texts also describe a two-point check using a second salt that equilibrates lower in the range, for testers who want to know whether the error is flat or the sensor is nonlinear [3] — but the one-salt version catches the errors that cost money.

Then feed the corrected number to a band, not a target. ENERGY STAR puts the generally recommended indoor range at 30 to 50 percent relative humidity, warns that levels above it may promote mold growth, and carries the footnote most people miss: in colder climates, during the heating season, the level should be lower, because cold window glass pulls water out of indoor air as condensation [1]. The arithmetic is where the calibration pays off. If the bag read 79, your display runs about 4 points high, so a set point of 45 on that display is really a room between 41 and 49. Set the machine so the true room stays inside the band's top of 50, and stop there.

Two things bear watching after that. Prices on these machines drift, so treat the $180 to $250 purchase band as what this week supports, not a constant [2]. And offsets drift too: a sensor that held its calibration in March may not hold it after a damp summer in a garage, so rerun the salt test the way you rerun a battery check.

<!-- nuanced-takeaway -->
## The catch

The test costs pennies of salt, a bag from a drawer, and eight hours you sleep through. A dehumidifier of this kind costs $180 to $250 to buy and roughly 300 to 700 watts to run [2]. I would run the salt test before pricing another machine, because one evening that stops a season of chasing a phantom number pays for itself the first time you do not press the button.

And if the bag shows your display holding within 3 points of 75, you have learned something better than an offset. You have learned your instrument is one of the honest ones, and you can stop re-reading it every time the basement feels damp.

The display will still say what it says. Now you know what it means.

## Sources
- [1] ENERGY STAR dehumidifier guidance — https://www.energystar.gov/products/dehumidifiers
- [2] Sensirion SHT41 product page — https://www.sensirion.com/products/catalog/SHT41
- [3] How to Calibrate a Hygrometer: The Salt Test — https://the-weather.com/how-to-calibrate-hygrometer-salt-test
