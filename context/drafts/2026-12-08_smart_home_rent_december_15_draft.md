---
kind: news
vertical: smart_home_telemetry
persona: pro_homeowner
date: 2026-12-08
---

# Samsung Now Charges $4.99 a Month to Keep Your Smart Home Talking — and the Meter Starts December 15

<!-- lead -->
On December 15, about 200,000 Home Assistant setups stop talking to Samsung. That number is a Matter Alpha estimate [1]. The cutoff is not: Samsung said so in writing on October 30, after it decided a free tier that could survive would need call limits strict enough to break the always-on routines people actually run [1]. Any app on its cloud platform whose owner has not picked a paid plan loses its keys that day.

<!-- tldr -->
## At a glance

Samsung now meters the link between Home Assistant and its appliances: $4.99 a month, live since November 4, for a monthly allowance of calls and up to 10 connected apps, personal homes only. Anyone running a Samsung fridge, washer, oven, TV or robot vacuum through Home Assistant is in scope, because the link is not local — it runs through Samsung's servers.

<!-- tension -->
## The bill and the way out shipped in the same week

Samsung's defense, as reported by Matter Alpha from a July statement: a free tier that could survive would need call limits strict enough to break the always-on routines people actually run [1]. The Samsung app itself stays free. What is metered is the direct connection — the kind you use after you have left the vendor's app behind.

The plan went live on November 4 at $4.99 a month for 100,000 calls, capped at 10 apps, personal households only [1].

Home Assistant 2026.12, out on December 2, did not fight this: it folded the fee in, asking new Samsung setups for a personal access token on an account with an active paid plan. Its docs now say in plain words that access requires the plan [2]. The same release renamed Home Assistant Cloud to Home Assistant Link, with nothing to reconfigure.

The same release pushed the other way too. Home batteries are now measured, not guessed. A new Zigbee page flags devices that are badly connected or never finished pairing — the slow rot that used to hide until a routine failed one Tuesday morning. Button presses now do more across brands: double, triple, long press. And the notes logged nearly 50,000 code changes from the community this year, which I read as the project's answer to a paywalled cloud: more local capability, shipped by volunteers [2].

<!-- tactical-insight -->
## What to do before the 15th

I will be blunt about my own setup: I pay the $4.99 only when Home Assistant controls a Samsung appliance nothing else can reach. If that is you, pay this week and set up the new token flow while the old link still works. If Samsung is just a bridge for plugs, bulbs and sensors, cut it out and move them to Zigbee, Z-Wave or Matter, which run locally with no fee and no key that can expire. Then check your routines on December 16, because that is when the failures will show.

<!-- nuanced-takeaway -->
## The part you own

Here is what I have learned running a hub of my own: the local-first smart home is not free either. I pay for it in attention — diagnosing a mesh, swapping a cloud-only bridge for a device that runs locally. I will take that bill over Samsung's, because mine stops when I stop. Samsung's $4.99 recurs whether your routines run or not.

The smart home's free ride ended quietly, mid-November, on a pricing page. What survived the month untouched is the part you own: the hub on your shelf, and the dashboard that keeps running when someone else's servers say no.
