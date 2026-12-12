---
title: The Connected Home Charges Three Currencies
vertical: personal_microeconomics_tinkering_tax
kind: news
persona: systems_tinkerer_pro
one_big_thing: "In the same week, myQ's revised terms declared its hardware 'licensed, not sold' after trying to take irrevocable AI-training rights over owners' camera footage — while Nabu Casa switched off paid remote access for every unpatched Home Assistant until a volunteer fix shipped. There is no free path into your own garage."
date: 2026-12-12
slug: connected-home-three-currencies
synthesis: true
sources:
  - https://www.myq.com/terms-of-use-2027
  - https://web.archive.org/web/20261201181211/https://www.myq.com/terms-of-use-2027
  - https://arstechnica.com/gadgets/2026/12/myq-revises-terms-of-service-after-seeking-irrevocable-rights-to-users-footage/
  - https://blog.trailofbits.com/2026/12/10/unpatched-critical-vulnerabilities-in-orjson/
  - https://www.home-assistant.io/blog/2026/12/11/critical-security-update-in-home-assistant-2026-12-2/
  - https://www.home-assistant.io/blog/2026/12/02/release-202612
  - https://www.nabucasa.com/pricing/
meta_title: "The Connected Home Charges Three Currencies"
meta_title_source: "derived_from_title"
meta_description: "myQ wants rights, Home Assistant Link wants $6.50 a month, and self-hosting wants your patch hours. Pick which bill arrives."
meta_description_source: "derived_from_lead"
image_path: ""
image_alt: ""
image_caption: ""
image_credit: ""
---

<!-- lead -->

On December 10, Nabu Casa switched off remote access for every Home Assistant installation running version 2026.12.1 or older — paying subscribers included [1]. The next day, myQ published the revised terms for its garage cameras, and the new contract still says the service you bought the hardware for is "licensed, not sold, to you" [2]. Two doors into the same house, and in one week both of them came with a bill.

<!-- tldr -->

## At a glance

For anyone wiring a garage or a smart home, this piece weighs the vendor subscription against self-hosting. It argues the choice is not a fee versus freedom but three currencies: rights, dollars, and patch hours. The audit is choosing which bill you can pay — and re-check.

<!-- tension -->

## The big picture:

Start with the contract, because it is the one bill you can read before it hardens. The 2027 myQ terms are set to become effective on January 6 — the page says so itself: "To become effective 1/6/27" [2]. What those terms first asked for is still on record. A Wayback Machine snapshot of the same page from December 1 shows the original license: "a non-exclusive, worldwide, royalty-free, perpetual, irrevocable, freely sublicensable, and freely transferable right and license to store, process, and use… all Content," for purposes including "improving, training, maintaining, and developing the AI Processing Features" [3]. Not just permission to run the service. A claim on what the camera sees inside your house.

myQ pulled that back. Ars Technica reported on December 11 that the terms were revised after customer pushback: the license narrowed to operating the products, and AI training became a toggle you can switch off [4]. The live page now carries that structure — a license for operating the products, subject to the opt-out rights in its own Section 2.8 [2]. That is genuinely better, and I will say so plainly: the reversal happened because the grab was visible in time, archived before it could take effect. But the current terms still declare the myQ Offerings "licensed, not sold, to you" [2] — even though a later section of the same terms says title to the hardware passes to you when it ships [4]. You bought the thing. The paper calls it a rental.

Now the other door. The same week, a security firm put the self-hosted path on a clock. Trail of Bits, a security consultancy, publicly disclosed critical flaws in orjson — a data-parsing library that Home Assistant relies on — on December 10 [5]. The flaw lets an attacker run code of their choosing on a machine that parses the wrong input [5]. Home Assistant shipped version 2026.12.2 the next day, swapping the library for a fixed fork called meteorjson across Home Assistant, its Supervisor, Music Assistant, and ESPHome [6]. The paid relay behaved like a pressure valve in reverse. Nabu Casa cut remote access for every unpatched install, warning users it would be "disruptive, especially if you are away from home" [6]. Your subscription to convenience was switched off until you did the upkeep the free path always owed.

So here is one week of the connected home, all dated. Rights: an irrevocable-content license drafted by December 1, revised by December 10 [2][3]. Dollars: $6.50 a month or $65 a year for the Link relay, a price the December 2 rename left alone [7][8]. Patch hours: a critical flaw made public on the 10th, a mandatory fix on the 11th [5][6]. No column is empty.

<!-- numbers -->

## By the numbers

- January 6, 2027: the date the myQ terms become effective — "To become effective 1/6/27," last revised December 10 [2].
- $6.50/month or $65.00/year: the price of Home Assistant Link remote access on Nabu Casa's pricing page [7].
- December 10 → 11: one day between the orjson disclosure and the 2026.12.2 patch across four projects [5][6].

<!-- tactical-insight -->

## What I'd watch:

The instructive part of the myQ story is the deadline, not the retreat. The original terms were drafted by December 1 and set to take effect January 6. That is 26 days between the first draft on the Wayback record and the date the grab would have gone live [3]. Those 26 days were also the window in which pushback could still change the deal — and it did, because the old text was archived where nobody could quietly delete it. The security side runs on the same clock. The flaw was made public on the 10th, so the patch window was visible too [5]. Both paths are ruled by dates you can see, and that is what makes them checkable. What I am watching next is whether vendors keep publishing effective dates before terms bite. A quiet date is the dangerous variant — a grab that slips through an app-store prompt, three weeks before you notice, with no snapshot to appeal to.

<!-- nuanced-takeaway -->

## The catch

My reading, held loosely: after a week like this there is no option where you pay nothing and risk nothing. I checked both doors, and both had a bill behind them. The self-hosted week included a flaw that could run code on your machine and a relay switched off under your feet [5][6]. That is the tinkering tax, paid in hours and in a weekend you did not choose. The paid path's gain is real but on loan. myQ's narrower license stands today, and the AI-training toggle is an opt-out today [2][4]. But terms pages change, and the only version of the old grab we can still point to is the one a stranger archived on December 1 [3]. So my working rule is to pay the currency I can check again. Dollars are checkable on a pricing page [7]. Patch hours are checkable on a changelog [6]. Rights are checkable only while the old text is still archived — which is why I snapshot terms pages now, and why the one currency that compounds in silence is the one you should be snapshotting too.

## Sources
- [1] Home Assistant blog, "Critical security update in Home Assistant 2026.12.2," 2026-12-11 (Nabu Casa disabled Link remote access for 2026.12.1 and older) — https://www.home-assistant.io/blog/2026/12/11/critical-security-update-in-home-assistant-2026-12-2/
- [2] myQ Terms of Service 2027, live text, fetched 2026-12-12 ("licensed, not sold"; "To become effective 1/6/27; last revised 12/10/26"; §2.8(a)/(b)) — https://www.myq.com/terms-of-use-2027
- [3] Wayback Machine snapshot of the myQ 2027 ToS, 2026-12-01 (pre-revision irrevocable license language) — https://web.archive.org/web/20261201181211/https://www.myq.com/terms-of-use-2027
- [4] Scharon Harding, Ars Technica, "myQ revises terms of service after seeking 'irrevocable' rights to users' footage," 2026-12-11 (revision after backlash; hardware-title concession; ratgdo pointer) — https://arstechnica.com/gadgets/2026/12/myq-revises-terms-of-service-after-seeking-irrevocable-rights-to-users-footage/
- [5] Trail of Bits, "Unpatched critical vulnerabilities in orjson," disclosed 2026-12-10 — https://blog.trailofbits.com/2026/12/10/unpatched-critical-vulnerabilities-in-orjson/
- [6] Home Assistant blog, 2026-12-11 (2026.12.2 replaces orjson with meteorjson across Home Assistant, Supervisor, Music Assistant, ESPHome) — https://www.home-assistant.io/blog/2026/12/11/critical-security-update-in-home-assistant-2026-12-2/
- [7] Nabu Casa pricing page, Home Assistant Link, $6.50/month / $65.00/year, observed 2026-12-12 — https://www.nabucasa.com/pricing/
- [8] Home Assistant blog, "2026.12: Under cover," 2026-12-02 (Cloud becomes Link, "Same service") — https://www.home-assistant.io/blog/2026/12/02/release-202612

<!-- internal-links -->

<!-- internal-links:start — generated from context/internal_links.json by scripts/internal_links.py; edits between these markers are overwritten -->
<!-- internal-links:end -->
