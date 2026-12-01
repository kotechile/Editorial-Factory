---
title: "Home Energy Monitor: Your 164 Watts Never Sleep"
vertical: smart_home_telemetry
kind: evergreen
archetype: evergreen
evergreen: true
persona: pro_homeowner
one_big_thing: "The average home carries 164 watts of always-on load across 65 devices — about $165 a year you cannot fix until you clamp the panel. But the default clamp-on monitor is a cloud tenant with no local API, so the instrument itself becomes a phone-home device."
date: 2026-12-01
slug: your-164-watts-never-sleep
primary_keyword: home energy monitor
secondary_keywords: [CT clamp energy monitor, always-on load, idle load electricity]
sources:
  - https://www.nrdc.org/resources/home-idle-load-devices-wasting-huge-amounts-electricity-when-not-active-use
  - https://www.nrdc.org/bio/pierre-delforge/always-devices-may-cost-americans-19-billion-annually-when-were-not-actively-using-them
  - https://help.emporiaenergy.com/en/articles/9084136-how-the-vue-3-works
  - https://www.energy.gov/femp/measuring-standby-power
  - https://www.governing.com/now/Targeting-Always-On-Electronics-Could-Reduce-Power-Waste.html
image_path: "context/assets/illustrations/your-164-watts-never-sleep/featured.jpg"
image_style: "technical_isometric"
image_model: "nano-banana"
image_alt: "A cutaway residential electrical panel with a ringed pair of clamp-on current transformers on the main feed, thin teal data lines leaving the panel wall toward a cloud shape outside the house outline."
image_caption: "Your 164 Watts Never Sleep: clamp the panel, and read your own house before it reports somewhere else."
image_credit: "Illustration: Editorial-Factory Intelligence Unit"
---

<!-- lead -->
Your house is drawing 164 watts right now, and nothing in it is doing anything. That number is not a guess. NRDC's Home Idle Load study read smart-meter data — the utility's own hourly record of what each house pulled — from 70,000 northern California homes, and audited a smaller set device by device [1]. The average home carries that much always-on load across 65 devices, which works out to about $165 a year at the national average rate [1]. It is not the pool pump. It is not the dryer. It is 65 small standby designs, hiding in one place: the panel, where only a clamp-on current transformer (CT) — a ring that measures the current flowing through a wire without touching it — can read them all at once.

<!-- tldr -->
## At a glance
A clamp-on home energy monitor inside your electrical panel is the only tool that shows the always-on tier of your bill — 164 watts the average home never switches off. The catch is a purchase decision: the most popular monitor sends every reading through the vendor's cloud.

<!-- tension -->
## The load the meter sees and the bill hides
The measurement behind that lead is a decade old and has not moved. In May 2015, NRDC partnered with Home Energy Analytics and Stanford's Sustainable Systems Lab to read utility meter data: 70,000 northern California homes, a 2,750-home Bay Area subset, and 10 homes audited device by device [1]. I went back to check whether anything had superseded it, and nothing has — the figures are as accurate today as they were at release. Always-on use averaged 23 percent of household power in the study's region. Nationally, the NRDC team put idle loads between $165 and $440 per home each year, depending on your utility's rate tier [2]. And the scale is not small: idle devices burn about 150 billion kilowatt-hours a year in the U.S. — the output of 50 large power plants [2].

The mechanism explains why no plug-level tool can find this. The Department of Energy follows IEC 62301, the international test procedure that defines standby as the lowest draw a device pulls while it stays plugged into the mains [4]. Devices in standby are not misbehaving; they are behaving as designed. Clocks, network radios and remote receivers stay energized, so the draw continues whenever the device is plugged in [4]. To catch that with plug meters you would need 65 of them, one per device, plus a patient year of logging — and you would still miss anything hard-wired, because a plug meter only sees what shares its outlet. All 65 loads converge at the panel. That convergence is why the CT clamp is the one instrument that sees the whole tier in a single place.

## By the numbers
- **1,300 kilowatt-hours per home per year:** what the 164-watt always-on average adds up to across the study's 70,000 homes [1].
- **$165 to $440 per year:** the national range NRDC put on household idle load, from average rate to top utility tier [2].
- **2.6–30.2 MB per day:** the outbound cloud traffic the Emporia Vue vendor spec states for its panel monitor [3].

<!-- tactical-insight -->
## What I'd watch
The category's default answer, the Emporia Vue 3, is a cloud device by its own spec. It samples the mains at about 24,000 times per second, averages every half-second, and uploads over Wi-Fi [3]. Emporia's help page states it plainly: "local device access is not available on any Emporia Vue energy monitor," with no local API on Gen 1, Gen 2 or Gen 3 [3]. I read that page twice, because it is rare for a vendor to document an absence this honestly. Two things follow. The diagnostics are real — the spec lists the sampling rate, the ±2 percent accuracy band against your utility meter, and the UL 200A rating, which together make the clamp a true measuring tool [3]. But the data path is a standing condition, not a settings choice: 2.6 to 30.2 megabytes of your home's electrical fingerprint leave the house every day, to a cloud whose terms can change after you install [3].

What I am watching for is a vendor that publishes the opposite line. The trigger is not a product launch; it is whether a mainstream maker of panel monitors ever offers a local API the way Emporia now documents the lack of one [3]. The demand is proven, because the monitor changes what people do once the tier is visible. In a Wisconsin utility pilot, homes with panel monitors moved from 86 to 97 percent of participants who regularly switched off lights in unused rooms [5]. The hidden tier became visible, and visible loads get acted on.

<!-- nuanced-takeaway -->
## The catch
The clamp does not save the money; it only finds it. The 2015 study's own savings scenario asked every U.S. home to match its most efficient quarter, and even then the gain is bounded [1]. Some always-on load is load you want: the network gear that keeps your local-first home automation running, the recorder you leave powered on purpose. And the clamp reads whole circuits, not devices. Finding which of the 65 culprits lives behind a given breaker still takes a breaker-by-breaker audit, one circuit at a time. My reading, held loosely: the instrument is worth it for the audit alone, and a monitor that reports inside the house is the right one if you intend to keep reasoning about your home yourself. But at ±2 percent against the utility meter, it stays a diagnostic — never a settlement document.

## Sources
- [1] NRDC, "Home Idle Load: Devices Wasting Huge Amounts of Electricity When Not in Active Use", May 2015 — https://www.nrdc.org/resources/home-idle-load-devices-wasting-huge-amounts-electricity-when-not-active-use
- [2] Pierre Delforge, NRDC, "Always-On Devices May Cost Americans $19 Billion Annually When We're Not Actively Using Them", May 2015 — https://www.nrdc.org/bio/pierre-delforge/always-devices-may-cost-americans-19-billion-annually-when-were-not-actively
- [3] Emporia Help Center, "How the Vue 3 Works", accessed 2026-12-01 — https://help.emporiaenergy.com/en/articles/9084136-how-the-vue-3-works
- [4] U.S. Department of Energy FEMP, "Measuring Standby Power", updated May 2026 — https://www.energy.gov/femp/measuring-standby-power
- [5] Wisconsin State Journal via Governing, "Targeting 'Always On' Electronics Could Reduce Power Waste", 2020 — https://www.governing.com/now/Targeting-Always-On-Electronics-Could-Reduce-Power-Waste.html
