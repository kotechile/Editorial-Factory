---
kind: news
vertical: smart_home_telemetry
persona: pro_homeowner
date: 2026-12-08
---

# Samsung Now Charges $4.99 a Month to Keep Your Smart Home Talking — and the Meter Starts December 15

<!-- lead -->
On December 15, about 200,000 Home Assistant setups stop talking to Samsung. That count comes from Matter Alpha, an estimate; the cutoff itself does not. Samsung said so in writing on October 30: any app on its cloud platform whose owner has not picked a paid plan loses its keys that day.

<!-- tldr -->
## At a glance

Samsung has put a meter on the link between Home Assistant and its appliances: $4.99 a month, live since November 4, buying a monthly allowance of calls and up to 10 connected apps, personal homes only. If a Samsung fridge, washer, oven, TV or robot vacuum runs through Home Assistant, you are in scope — the link is not local, it runs through Samsung's servers.

<!-- tension -->
## The bill and the exit arrived in the same week

Samsung's defense, as reported by Matter Alpha from a July statement, is a capacity argument: a free tier that could survive would need call limits strict enough to break the always-on routines people actually run. The Samsung app itself stays free. What is metered is the direct connection — the kind you use once you have left the vendor's app behind.

The plan went live on November 4: $4.99 a month buys 100,000 calls, capped at 10 apps, personal households only. I read that pricing page twice before accepting that a smart-home platform was now billing like a phone carrier — so many calls, so many lines, no exceptions.

Home Assistant 2026.12, out on December 2, did not fight the fee. It folded the fee in, asking new Samsung setups for a personal access token — a key tied to one paying account — and its docs now say in plain words that access requires the plan. The same release renamed Home Assistant Cloud to Home Assistant Link, with nothing to reconfigure.

That release pushed the other way too. Home batteries are now measured, not guessed. A new Zigbee page flags devices that are badly connected or never finished pairing — the slow rot that used to hide until a routine failed on some random morning. Button presses now do more across brands: double, triple, long press. And the notes logged nearly 50,000 code changes from the community this year. The project is not retreating from local control; it is charging a toll at the one door Samsung still owns.

<!-- tactical-insight -->
## What to do before the 15th

My own line is simple: I pay the $4.99 only when Home Assistant controls a Samsung appliance nothing else can reach. If that is you, pay this week and set up the new token flow while the old link still works. If Samsung is just a bridge for plugs, bulbs and sensors, cut it out and move them to Zigbee, Z-Wave or Matter — protocols that run locally, with no fee and no key that can expire. Then check your routines on December 16, because that is when the failures will show.

<!-- nuanced-takeaway -->
## The part you own

Running a hub of my own has taught me the local-first smart home is not free either. I pay in attention instead — diagnosing a mesh, swapping a cloud-only bridge for a device that runs locally. I will take that bill over Samsung's, because mine stops when I stop. Samsung's $4.99 recurs whether your routines run or not.

The smart home's free ride ended quietly, mid-November, on a pricing page. What survived the month untouched is the part you own: the hub on your shelf, and the dashboard that keeps running when someone else's servers say no.

## Sources
(none)
