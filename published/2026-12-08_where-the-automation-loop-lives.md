---
title: "$300 Hub, Dead Switch: Ask the Kill-Switch Question"
vertical: smart_home_telemetry
meta_title: "$300 Hub, Dead Switch: Ask the Kill-Switch Question"
meta_description: "Revolv bricked a $300 hub by remote kill-switch, Wink turned ownership into $4.99 monthly rent, and Insteon's cloud died silently. Where the loop runs decides who owns your house."
primary_keyword: local-first smart home
secondary_keywords: [cloud hub kill-switch, Home Assistant local control, smart home vendor shutdown]
kind: evergreen
archetype: evergreen
evergreen: true
persona: pro_homeowner
one_big_thing: "Three vendors killed or rented out their customers' smart homes. The lesson is one question: where does the automation loop run when the vendor is gone?"
date: 2026-12-08
slug: where-the-automation-loop-lives
image_alt: "Ask The Kill-Switch Question. Smart home hub opened on a closet shelf, copper control loop exposed inside, cabled to a wall switch still"
image_caption: "Ask The Kill-Switch Question: Revolv, Wink and Insteon proved it — where the loop runs decides who owns your house."
image_credit: "Illustration: Editorial-Factory Intelligence Unit"
image_path: "context/assets/illustrations/where-the-automation-loop-lives/featured.jpg"
image_style: "component_assembly"
image_model: "nanobanana"
---

<!-- lead -->
In 2016, a $300 smart home hub stopped working on purpose: its maker flipped a remote kill-switch and killed a device people had bought outright [1]. That was not a broken radio or a buggy app. It was a control loop — the software that reads your sensors and flips your switches — running on someone else's servers, and the vendor turned it off. The local-first smart home wins the kill-switch test because its loop stays in the house. So before you buy any hub, ask one question: does the switch still flip when the vendor vanishes?

<!-- tldr -->
## At a glance
This piece reviews three closed smart home failures — Revolv, Wink and Insteon — for homeowners choosing between cloud hubs and local platforms. The finding: where the automation loop runs, not the radio or the app, decides whether your house survives the vendor.

<!-- tension -->
## Three dead clouds, one failure mode

I want to walk the timeline once, because the pattern only shows when the cases sit side by side. Nest said it would shut down Revolv's service, and on May 15, 2016, the $300 hub and its app stopped working for good [1]. Four years later, on May 13, 2020, Wink told customers they would pay $4.99 per month to keep using devices they already owned [2]. Then, on April 14, 2022, Insteon shut down all sales and service and turned off its cloud with no warning — and many devices kept working on local controls [3].

What separates the survivors from the dead gear is not the hardware. It is where the control loop runs. A loop on the vendor's servers dies with the vendor, and a loop on hardware in your house answers the wall switch no matter what happens to the company. Insteon proved this by accident: the gear whose loop stayed local outlived the company, and the cloud-bound gear went dark with it [3]. The radio was the same in both cases. The location of the loop was not.

## By the numbers
- **$300:** the most a Revolv owner could claim after the kill-switch, case by case. [1]
- **$4.99 per month:** the fee Wink charged to keep reaching devices its customers already owned. [2]
- **92.8k stars:** the community behind Home Assistant, an Apache-2.0 platform that puts local control first. [4]

<!-- tactical-insight -->
## What I'd watch at purchase

I read these three cases as a buying test, not a brand blacklist. The owners who came out whole were the ones whose automation ran on hardware inside the house. That is why this ledger points toward Home Assistant, an open-source project anyone may run, inspect and change, with 92.8k stars on GitHub and a stated push to put "local control and privacy first" [4]. The check that answers the open question is small: log the vendor's app out and see what still works. If the lights, locks and scenes need that login, you are holding rented gear at an owned-product price. To price that risk the way you would size any other asset, [run the hold-versus-sell tradeoff the way an investor would](/calculators/rsu-hold-vs-sell/).

<!-- nuanced-takeaway -->
## The catch

The honest counter-argument is that local control is not free, and I do not want to oversell it. A local platform puts the setup, the updates and the fixes on you: the vendor's servers are gone, but so is the vendor's help desk. A misconfigured box in your closet also fails in a different way than a data center does. And this record is three failures from a market where many cloud hubs have run for years without trouble, so it proves the failure mode exists, not that it hits every buyer. What the cases do settle is the shape of the risk: a hub that needs the cloud to flip a switch is a subscription you have not been billed for yet, and only a control loop running inside your house outlives the vendor.

<!-- internal-links -->

<!-- internal-links:start — generated from context/internal_links.json by scripts/internal_links.py; edits between these markers are overwritten -->
<!-- internal-link hint: "Smart Home & Security" -> /categories/smart-home-security/ [same site (wellroost.com); same category; the article's own category hub (Smart Home & Security); topical overlap: home, smart] Link "Smart Home & Security" in the section where the article touches home, smart. -->
<!-- internal-link hint: "Home Energy Monitor" -> /your-164-watts-never-sleep/ [same site (wellroost.com); same category; topical overlap: home, smart] Link "Home Energy Monitor" in the section where the article touches home, smart. -->
<!-- internal-link hint: "Samsung Now Charges $4.99 a Month to Keep Your Smart Home…" -> /smart_home_rent_december_15/ [same site (wellroost.com); same category; topical overlap: home, smart] Link "Samsung Now Charges $4.99 a Month to Keep Your Smart Home…" in the section where the article touches home, smart. -->
## Related reading

- [Smart Home & Security](/categories/smart-home-security/) — more on Smart Home & Security
- [Home Energy Monitor](/your-164-watts-never-sleep/) — more on Smart Home & Security
- [Samsung Now Charges $4.99 a Month to Keep Your Smart Home…](/smart_home_rent_december_15/) — more on Smart Home & Security
<!-- internal-links:end -->

## Sources
- [1] The Register, "Nest kills Revolv" — https://www.theregister.com/2016/04/06/nest_kills_revolv/
- [2] The Register, "Wink subscription" — https://www.theregister.com/2020/05/11/wink_subscription
- [3] TinkerTry, "Insteon turns off cloud but local controls still work" — https://tinkertry.com/articles/insteon-turns-off-cloud-but-local-controls-still-work
- [4] GitHub, "home-assistant/core" — https://github.com/home-assistant/core
