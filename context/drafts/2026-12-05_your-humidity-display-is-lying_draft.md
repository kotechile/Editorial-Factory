title: "Your Humidity Display Is Lying: Check It With Table Salt"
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

<!-- style note to the rewrite pass: never use the all-caps tokens EPA or HVAC anywhere; for ENERGY STAR write just the program name, for climate equipment write "climate-control equipment". -->

<!-- lead -->
The thermostat on the wall says 48%. The dehumidifier on the floor says 61%. They are in the same room. One of them is wrong by double digits. On the strength of one of them you have been deciding: buy the dehumidifier, run it all night, worry about the basement joists [1]. There is a way to find out which one before spending another dollar on either: a tablespoon of table salt, a wet paper towel, a zip-lock bag and eight hours you were going to spend sleeping anyway [3].

<!-- tldr -->
## At a glance

Seal your display in a bag with damp table salt. The bag settles near 75 percent relative humidity, so reading minus 75 is the gauge's error [3]. The silicon inside carries its own tolerance [2]. The calibrated number then feeds a band: 30 to 50 percent [1].

<!-- tension -->
## The number nobody audits

Every other instrument in this vertical has a verdict path. The moisture meter gets cross-checked against its scale. The thermal camera gets a delta-T window. The radon kit gets a sealed-house protocol. The humidity display gets nothing. In my own kit it is the one instrument that has never been checked against anything, and it silently decides whether a dehumidifier runs.

The decisions are not small. A display that reads 6 points low will hold a real 56 percent room in what looks like a comfortable 50. That 50 is the top of the band ENERGY STAR describes, above which mold growth may be promoted [1]. At the low side, a display that reads 8 points high will keep a dehumidifier running through a heating season to chase a number that was never real, paying for compressor hours to solve a problem that did not exist. Same sensor, and the only difference is which side of zero its error sits.

The tolerance itself is worth knowing before you calibrate. The SHT4x family of reference sensor chips, the parts inside decent consumer thermostats and climate-control equipment, is specified at an accuracy of 1.8 percent relative humidity. The spec ceiling is 2.5 percent [2]. That is the honest instrument. Displays that do not publish which silicon they use may sit on anything. So when two devices in one room disagree by double digits, the interesting question is not which one is perfect but which one is wrong enough to matter — and the salt test answers that in one evening [3].

<!-- tactical-insight -->
## By the numbers: the salt test, run correctly

Put a tablespoon of table salt in a small cap and wet it until it looks like wet sand — clumped, not soupy. Seal the cap and your hygrometer together in a zip-lock bag.  Leave it 6 to 8 hours at steady room temperature. My only caution is water: a soupy bag dilutes the reference point, and the test quietly stops testing anything. [3] The air in the bag settles at about 75 percent relative humidity because the salt holds water vapor pressure below pure water's, and it stays there as long as you can see undissolved crystals. Soupy means diluted, and diluted means the reference point drifts low [3].

Whatever your display reads in the bag is its personal truth at 75%. If it reads 79, every reading is about 4 points high, and you subtract 4 for the life of the device. If it will not accept a calibration adjustment, write the offset on painter's tape on the back. Calibration texts also describe two-point checks with a second salt whose equilibrium sits lower in the range, for testers who want to know whether the error is flat or the sensor is nonlinear [3] — this piece only vouches for the one-salt version above, and one point catches the errors that actually cost money.

Then feed the calibrated number to a band, not a target. ENERGY STAR — the joint federal energy-efficiency program run by the two agencies that share the label — puts the generally recommended indoor range at 30 to 50 percent relative humidity, notes that above it mold growth may be promoted, and carries the footnote most people miss: in colder climates, during the heating season, the level should be lower, because cold window glass condenses water out of indoor air — condensation on a cold night is the visible version of the reason [1]. Here is where the arithmetic is earned: if the bag test read 79, your display runs about 4 points high, so its true error is about 4 points. A set point of 45 on that display is really a room between 41 and 49. Set the machine so the band's top stays inside 50, and stop there.

The payback case needs the machine's price, and machine prices drift. The $180 to $250 band is the range this week supports, not a market constant [2]. Watch the offset drift too. A sensor that holds its calibration in March may not hold it after a damp summer in a garage, so the salt test is repeatable the way a battery check is.

<!-- nuanced-takeaway -->
## The catch

Salt: pennies. Bag: in a drawer. Eight hours: asleep. I would run this test before I priced another dehumidifier. A machine of this kind costs $180 to $250 to buy and roughly 300 to 700 watts to run [2]. One evening that prevents a season of chasing a phantom number pays back the first time you do not press the button [1].

And if the salt test shows your display holds within 3 points of 75, you have learned something better than calibration. You have learned your instrument is one of the honest ones, and you can stop re-reading it every time the basement feels damp.

The display will still say what it says. Now you know what it means.

## Sources

- [1] ENERGY STAR dehumidifier guidance — https://www.energystar.gov/products/dehumidifiers
- [2] Sensirion SHT41 product page — https://www.sensirion.com/products/catalog/SHT41
- [3] How to Calibrate a Hygrometer: The Salt Test — https://the-weather.com/how-to-calibrate-hygrometer-salt-test
