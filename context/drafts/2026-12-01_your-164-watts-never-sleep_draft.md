---
title: "Your 164 Watts Never Sleep: Picking a Home Energy Monitor"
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
---

<!-- lead -->
Your house is drawing 164 watts right now, and nothing in it is doing anything. That number is not a guess. The Natural Resources Defense Council ran a study on idle load: it read smart-meter data from 70,000 northern California homes, then audited a smaller set device by device [1]. The typical home carries that much always-on load across 65 devices. At the national average rate, it is worth about $165 a year [1]. It is not the pool pump. It is not the dryer. It is not anything you can see switch on. It is 65 small standby designs [1], hiding in one place: the panel, where only a clamp-on current transformer can read them.

<!-- tldr -->
## At a glance
Whole-home energy meters that clip inside your panel can finally show the always-on tier of your electric bill — and help you decide what to retire. But the most popular clamp-on meter sends all of its data through the vendor's cloud, which makes that path a purchase decision, not a detail.

<!-- tension -->
## The load the meter sees and the bill hides
I checked how long this problem has been standing, and the answer is a decade. In May 2015 the council's study read utility meter data across 70,000 homes in northern California, a 2,750-home Bay Area subset, and 10 homes audited device by device [1]. The finding has not aged. Always-on use averaged 23 percent of household power in the study's region. Nationally, the team put idle loads between $165 and $440 per home each year, depending on your utility's rate tier [2]. The scale is not small. Idle devices burn about 150 billion kilowatt-hours a year in the U.S. — the output of 50 large power plants [2].

The mechanism is why plug meters fail. The Department of Energy follows the 62301 test procedure, the international standard that defines standby as the lowest draw while a device is plugged in [4]. Devices that draw standby power are not misbehaving. They behave as designed, with clocks, network radios and remote receivers that stay energized [4]. A plug meter would need 65 of them, one per device, plus a patient year of logging — and it would still miss anything hard-wired. All 65 loads converge at the panel. That is why the CT clamp is the only instrument that sees the tier whole.

## By the numbers
- **164 watts, always on:** the typical level across 70,000 homes in the study — about 1,300 kilowatt-hours per home per year [1].
- **23 percent of household power:** the share always-on loads took in the study's northern California data [1].
- **2.6 to 30.2 megabytes a day:** the outbound cloud data the Emporia Vue vendor spec states for its panel meter [3].
- **±2 percent accuracy:** the Vue's rated match with the utility meter, which the vendor itself marks "not revenue-grade" [3].

<!-- tactical-insight -->
## What I'd watch
The category's default answer, the Emporia Vue 3, is a cloud device by spec. It samples the mains about 24,000 times per second, averages every half-second, and uploads over Wi-Fi [3]. Emporia's own help page states plainly that no Vue meter of any generation offers local access, and there is no local way to read its data at all [3]. I take two things from that page. First, the diagnostics are real — the spec lists the sampling rate, the ±2 percent accuracy band and a 200-amp safety rating that make the clamp a true measuring tool [3]. Second, the data path is a standing condition, not a settings choice. Two to thirty megabytes of your home's electrical fingerprint leave the house every day, to a cloud whose terms can change after you install [3].

The clamp also changes what people do. In a Wisconsin utility pilot, homes with panel meters moved from 86 to 97 percent of participants who regularly switched off lights in unused rooms. The hidden tier became visible, and visible loads get acted on [5]. The trigger to watch is not a product launch. It is whether a mainstream vendor ever offers a local data path the way Emporia now documents the lack of one [3].

<!-- nuanced-takeaway -->
## The catch
My read: the clamp does not save the money; it only finds it. The 2015 study's own savings scenario asked every U.S. home to match its most efficient quarter — and even then the gain is bounded. Some always-on load is load you want: the network gear that keeps your local-first home automation running, the recorder you leave powered on purpose [1]. And the clamp reads whole circuits, not devices. Finding which of the 65 culprits lives behind a given breaker still takes the breaker-by-breaker audit, one circuit at a time. A meter that reports inside the house is the right tool if you intend to keep reasoning about your home — but at ±2 percent against the utility meter, it stays a diagnostic, never a settlement document.

## Sources
- [1] NRDC, "Home Idle Load: Devices Wasting Huge Amounts of Electricity When Not in Active Use", May 2015 — https://www.nrdc.org/resources/home-idle-load-devices-wasting-huge-amounts-electricity-when-not-active-use
- [2] Pierre Delforge, NRDC, "Always-On Devices May Cost Americans $19 Billion Annually When We're Not Actively Using Them", May 2015 — https://www.nrdc.org/bio/pierre-delforge/always-devices-may-cost-americans-19-billion-annually-when-were-not-actively
- [3] Emporia Help Center, "How the Vue 3 Works", accessed 2026-12-01 — https://help.emporiaenergy.com/en/articles/9084136-how-the-vue-3-works
- [4] U.S. Department of Energy FEMP, "Measuring Standby Power", updated May 2026 — https://www.energy.gov/femp/measuring-standby-power
- [5] Wisconsin State Journal via Governing, "Targeting 'Always On' Electronics Could Reduce Power Waste", 2020 — https://www.governing.com/now/Targeting-Always-On-Electronics-Could-Reduce-Power-Waste.html
