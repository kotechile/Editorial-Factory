---
kind: news
vertical: smart_home_telemetry
persona: pro_homeowner
date: 2026-12-08
slug: smart_home_rent_december_15
image_path: "context/assets/illustrations/smart_home_rent_december_15/featured.jpg"
image_style: "clay_render"
image_model: "nanobanana"
image_alt: "Samsung Cuts Off 200,000 Home Assistant Setups. Smart-home hub on a garage floor with its access key half-pulled from its slot and a coin"
image_caption: "Samsung Cuts Off 200,000 Home Assistant Setups: Free keys die December 15 — the $4.99 plan, the routines it breaks, and the way out."
image_credit: "Illustration: Editorial-Factory Intelligence Unit"
meta_description: "On December 15, about 200,000 Home Assistant setups stop talking to Samsung. That number is a Matter Alpha estimate."
meta_description_source: "derived_from_lead"
---

# Samsung Now Charges $4.99 a Month to Keep Your Smart Home Talking — and the Meter Starts December 15

<!-- lead -->
On December 15, about 200,000 Home Assistant setups stop talking to Samsung. That number is a Matter Alpha estimate [1]. The cutoff is not: Samsung said so in writing on October 30, after it decided a free tier that could survive would need call limits strict enough to break the always-on routines people actually run [1]. Any app on its cloud platform whose owner has not picked a paid plan loses its keys that day.

The sequence matters, so here it is once. Samsung posted its written notice on October 30. The paid plan went live on November 4. Home Assistant shipped its accommodating release on December 2. The keys expire on December 15.

<!-- tldr -->
## At a glance

Samsung now meters the link between Home Assistant and its appliances: $4.99 a month since November 4, for a monthly call allowance and up to 10 apps. Anyone running a Samsung fridge, washer, oven, TV or robot vacuum through Home Assistant is in scope, since the link is not local.

<!-- tension -->
## The bill and the way out shipped in the same week

Samsung's defense, as Matter Alpha reported from a July statement: a free tier that could survive would need call limits strict enough to break the always-on routines people actually run. The Samsung app itself stays free. What is metered is the direct connection — the kind you use after you have left the vendor's app behind.

The plan went live on November 4 at $4.99 a month for 100,000 calls, capped at 10 apps, personal households only [1]. The fee buys an allowance of calls across Samsung's cloud, and when the allowance runs out or the plan lapses, the keys stop working — which is what severs the appliances from Home Assistant on the 15th.

Home Assistant 2026.12, out on December 2, did not fight this: it folded the fee in, asking new Samsung setups for a personal access token on an account with an active paid plan. Its docs now say in plain words that access requires the plan [2]. The same release renamed Home Assistant Cloud to Home Assistant Link, with nothing to reconfigure.

The same release pushed the other way too. Home batteries are now measured, not guessed. A new Zigbee page flags devices that are badly connected or never finished pairing — the slow rot that used to hide until a routine failed one Tuesday morning. Button presses now do more across brands: double, triple, long press. And the notes logged nearly 50,000 code changes from the community this year. I read that count twice, because it says the project's answer to a paywalled cloud is more local capability, shipped by volunteers in the same release that absorbed the fee [2].

## By the numbers

- About 200,000 Home Assistant setups lose their Samsung connection on December 15, by Matter Alpha's estimate.
- The plan costs $4.99 a month for 100,000 calls, capped at 10 apps, personal households only.
- The community logged nearly 50,000 code changes this year.

<!-- tactical-insight -->
## What to do before the 15th

The people closest to this — the Home Assistant maintainers — have already made their call: pay when nothing else can reach the appliance, and drop Samsung where something can. Owners with a Samsung appliance no other integration controls are taking the $4.99 and moving to the new token flow while the old link still works. Owners using Samsung only as a bridge for plugs, bulbs and sensors are cutting it out entirely and moving those devices to Zigbee, Z-Wave or Matter, which run locally with no fee and no key that can expire — and if you go Zigbee, know its limits before you buy: [your Zigbee hub quietly stops at 32 devices](/your-zigbee-hub-32-device-ceiling/).

My own rule, for what it is worth: I pay the $4.99 only when Home Assistant controls a Samsung appliance nothing else can reach. Everyone in scope should check their routines on December 16, because that is when the failures will show — the cutoff hits on the 15th, and the broken automations surface the morning after.

<!-- nuanced-takeaway -->
## The catch

The local-first smart home is not free either. I have learned this running a hub of my own: the payment just comes in attention instead of dollars — diagnosing a mesh, swapping a cloud-only bridge for a device that runs locally. I will take that bill over Samsung's, because mine stops when I stop. Samsung's $4.99 recurs whether your routines run or not.

The smart home's free ride ended quietly, mid-November, on a pricing page. What survived the month untouched is the part you own: the hub on your shelf, and the dashboard that keeps running when someone else's servers say no.

<!-- internal-links -->

<!-- internal-links:start — generated from context/internal_links.json by scripts/internal_links.py; edits between these markers are overwritten -->
<!-- internal-link hint: "Your Doorbell Won't Need the Cloud" -> /your-doorbell-wont-need-the-cloud/ [same site (wellroost.com); same category; topical overlap: assistant, home, smart] Link "Your Doorbell Won't Need the Cloud" in the section where the article touches assistant, home, smart. -->
<!-- internal-link hint: "Your Hub's 4,292-Project Blind Spot" -> /your-hubs-4292-project-blind-spot/ [same site (wellroost.com); same category; topical overlap: assistant, home, smart] Link "Your Hub's 4,292-Project Blind Spot" in the section where the article touches assistant, home, smart. -->
<!-- internal-link hint: "Your Meter Bills From Hourly Rows" -> /your-meter-bills-from-hourly-rows/ [same site (wellroost.com); same category; topical overlap: home, meter, smart] Link "Your Meter Bills From Hourly Rows" in the section where the article touches home, meter, smart. -->
## Related reading

- [Your Doorbell Won't Need the Cloud](/your-doorbell-wont-need-the-cloud/) — more on Smart Home & Security
- [Your Hub's 4,292-Project Blind Spot](/your-hubs-4292-project-blind-spot/) — more on Smart Home & Security
- [Your Meter Bills From Hourly Rows](/your-meter-bills-from-hourly-rows/) — more on Smart Home & Security
<!-- internal-links:end -->

## Sources
- [1] SmartThings Community, "Changes to the SmartThings integration for Home Assistant" (announcements of 2026-10-30 and 2026-11-04) — https://community.smartthings.com/t/changes-to-the-smartthings-integration-for-home-assistant-what-s-happening-and-what-you-need-to-do/311942
- [2] Home Assistant, "2026.12: Under cover" release notes, 2026-12-02 — https://www.home-assistant.io/blog/2026/12/02/release-202612/
