---
title: "Home Energy Monitor: Your 164 Watts Never Sleep"
vertical: smart_home_telemetry
kind: evergreen
archetype: evergreen
evergreen: true
persona: pro_homeowner
one_big_thing: "The average home carries 164 watts of always-on load across 65 devices — about $165 a year you cannot fix until you clamp the panel. But the default clamp-on monitor is a cloud tenant with no local data path, so the instrument itself becomes a phone-home device."
date: 2026-12-01
slug: your-164-watts-never-sleep
primary_keyword: home energy monitor
secondary_keywords: [CT clamp energy monitor, always-on load, idle load electricity]
sources:
  - https://www.nrdc.org/resources/home-idle-load-devices-wasting-huge-amounts-electricity-when-not-active-use
  - https://www.nrdc.org/bio/pierre-delforge/always-devices-may-cost-americans-19-billion-annually-when-were-not-actively
  - https://help.emporiaenergy.com/en/articles/9084136-how-the-vue-3-works
  - https://www.energy.gov/femp/measuring-standby-power
  - https://www.governing.com/now/Targeting-Always-On-Electronics-Could-Reduce-Power-Waste.html
image_path: "context/assets/illustrations/your-164-watts-never-sleep/featured.jpg"
image_style: "technical_isometric"
image_model: "nano-banana"
image_alt: "A cutaway residential electrical panel with a ringed pair of clamp-on current transformers on the main feed, thin teal data lines leaving the panel wall toward a cloud shape outside the house outline."
image_caption: "Your 164 Watts Never Sleep: clamp the panel, and read your own house before it reports somewhere else."
image_credit: "Illustration: Editorial-Factory Intelligence Unit"
meta_title: "Home Energy Monitor: Your 164 Watts Never Sleep"
meta_title_source: "derived_from_title"
meta_description: "Your house is drawing 164 watts right now, and nothing in it is doing anything — a load that stayed invisible for decades because idle draw is never an…"
meta_description_source: "derived_from_lead"
---

<!-- lead -->
Your house is drawing 164 watts right now, and nothing in it is doing anything — a load that stayed invisible for decades because idle draw is never an event, only a level. That is not a guess. The Natural Resources Defense Council, an environmental advocacy group, measured idle load. It read smart-meter data — utility meters that record usage hour by hour — from 70,000 northern California homes, then audited a smaller set device by device [1]. The typical home carries that much always-on draw spread across 65 devices. At the national average rate, it is worth about $165 a year [1]. It is not the pool pump, the dryer, or anything you can watch switch on. It is 65 small standby designs [1], and they all converge in one place: the electrical panel, where only a clamp can read them together.

<!-- tldr -->
## At a glance
A whole-home energy monitor that clips into the panel can expose the 164-watt always-on tier of a pro homeowner's electric bill. But the most popular clamp sends every reading through a vendor cloud, so the data path is part of the purchase.

<!-- tension -->
## The load the bill hides

I went looking for a newer number than this one and did not find one. In May 2015 the council's study read utility meter data across 70,000 homes in northern California, a 2,750-home Bay Area subset, and 10 homes audited device by device [1]. The finding has not aged in the decade since. Always-on use averaged 23 percent of household power in the study's region [1]. Nationally, the team put idle loads between $165 and $440 per home each year, depending on your utility's rate tier [2]. The scale is national: idle devices burn about 150 billion kilowatt-hours a year in the U.S. — the output of 50 large power plants [2].

Why can't you find this load with a plug meter? The Department of Energy follows the 62301 test procedure, the international standard that defines standby as the lowest draw while a device is plugged in [4]. Devices drawing standby power are not broken. They behave as designed, with clocks, network radios and remote receivers that stay powered [4]. A plug meter would need 65 of them, one per device, plus a patient year of logging. It would still miss anything hard-wired, because a plug meter only sees what runs through an outlet. All 65 loads converge at the panel. A current transformer (CT) clamp — a ring that clips around a wire and reads current without touching the copper — is the one instrument that sees the whole tier at once.

## By the numbers
- **164 watts, always on:** the typical level across 70,000 homes in the study — about 1,300 kilowatt-hours per home per year [1].
- **$165 a year:** the always-on cost per home at the national average rate [2].
- **$440 a year:** the same idle load at a utility's top rate tier [2].
- **2.6 to 30.2 megabytes a day:** the outbound cloud traffic the Emporia Vue vendor spec states for its panel meter [3].

<!-- tactical-insight -->
## What the spec admits

The category's default answer, the Emporia Vue 3, is a cloud device by its own documentation. It samples the mains about 24,000 times per second, averages every half-second, and uploads over Wi-Fi [3]. Emporia's help page states that no Vue meter of any generation offers local access. There is no local way to read its data at all [3]. I read that page twice, because the two halves of it pull in opposite directions. The diagnostics are real. The spec lists the sampling rate, the ±2 percent accuracy band against the utility meter, and a 200-amp safety rating. Together they make the clamp a true measuring tool [3]. The data path is a standing condition, not a settings toggle. Two to thirty megabytes of your home's electrical fingerprint leave the house every day, to a cloud whose terms can change after you install [3].

The clamp also changes what people do once it is in. In a Wisconsin utility pilot, homes with panel meters moved from 86 to 97 percent of participants who regularly switched off lights in unused rooms [5]. The hidden tier became visible, and visible loads get acted on. So the question I am watching is not the next product launch. It is whether a mainstream vendor ever offers a local data path with the same clarity Emporia uses to document the lack of one.

<!-- nuanced-takeaway -->
## The catch

The clamp does not save the money; it only finds it. My reading, held loosely: the instrument is worth installing and worth choosing carefully, but it is the start of the work, not the end. Some always-on load is load you want — the network gear that keeps local-first home automation running, the recorder you leave powered on purpose [1]. And the clamp reads whole circuits, not devices. Finding which of the 65 devices the study counted — the idle culprits by name — lives behind a given breaker still takes the breaker-by-breaker audit, one circuit at a time. A meter that reports inside the house is the right tool if you intend to keep reasoning about your home yourself. At ±2 percent against the utility meter, though, it stays a diagnostic — never a settlement document. And when the question is the seasonal bill itself, the utility's hourly rows already settle it, a case made in [Your Meter Bills From Hourly Rows](/your-meter-bills-from-hourly-rows/).

<!-- internal-links -->

<!-- internal-links:start — generated from context/internal_links.json by scripts/internal_links.py; edits between these markers are overwritten -->
<!-- internal-link hint: "Your Monitor's 77% Guess" -> /monitor-77-percent-guess-where-it-fails/ [same site (wellroost.com); same category; topical overlap: energy, home, monitor] Link "Your Monitor's 77% Guess" in the section where the article touches energy, home, monitor. -->
<!-- internal-link hint: "Smart Home & Security" -> /categories/smart-home-security/ [same site (wellroost.com); same category; the article's own category hub (Smart Home & Security); topical overlap: home] Link "Smart Home & Security" in the section where the article touches home. -->
<!-- internal-link hint: "Your Equity Stuck at 7.18%" -> /your-equity-stuck-at-7-18/ [same site (wellroost.com); topical overlap: anything, energy, home] Link "Your Equity Stuck at 7.18%" in the section where the article touches anything, energy, home. -->
## Related reading

- [Your Monitor's 77% Guess](/monitor-77-percent-guess-where-it-fails/) — more on Smart Home & Security
- [Smart Home & Security](/categories/smart-home-security/) — more on Smart Home & Security
- [Your Equity Stuck at 7.18%](/your-equity-stuck-at-7-18/) — more on Energy & Efficiency
<!-- internal-links:end -->

## Sources
- [1] NRDC, "Home Idle Load: Devices Wasting Huge Amounts of Electricity When Not in Active Use", May 2015 — https://www.nrdc.org/resources/home-idle-load-devices-wasting-huge-amounts-electricity-when-not-active-use
- [2] Pierre Delforge, NRDC, "Always-On Devices May Cost Americans $19 Billion Annually When We're Not Actively Using Them", May 2015 — https://www.nrdc.org/bio/pierre-delforge/always-devices-may-cost-americans-19-billion-annually-when-were-not-actively
- [3] Emporia Help Center, "How the Vue 3 Works", accessed 2026-12-01 — https://help.emporiaenergy.com/en/articles/9084136-how-the-vue-3-works
- [4] U.S. Department of Energy FEMP, "Measuring Standby Power", updated May 2026 — https://www.energy.gov/femp/measuring-standby-power
- [5] Wisconsin State Journal via Governing, "Targeting 'Always On' Electronics Could Reduce Power Waste", 2020 — https://www.governing.com/now/Targeting-Always-On-Electronics-Could-Reduce-Power-Waste.html
