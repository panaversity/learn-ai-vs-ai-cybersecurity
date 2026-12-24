# Reading the wave: confirmed, claimed, and misframed

In December 2026 the news turned a five-month story into one frightening sentence: *everything is being hacked at once*. It was not one coordinated attack. It was three layers of the same arc — a tool was released, it was weaponised, and then a run of unrelated breaches in Australia and the United States was talked about on television as if a single hand were behind it.

Telling those layers apart is a core FDE skill, not a side quest. The same discipline you use to write an incident report for Valmora — every claim tied to evidence and to the right system — is what separates signal from noise in a live news cycle. This page is a worked example for that discipline. It changes nothing you build; it trains how you read, and it feeds directly into **[step 32](../step-32-incident-response-and-governance/README.md)**, where you write the incident up and must label every claim honestly.

> 🧭 This is a media-literacy case study, not a catalogue of attacks. For the breaches themselves, see [real-cases.md](real-cases.md). For the adversary and its tooling, see [the-adversary.md](the-adversary.md).

> 🖨️ **One-page handout.** A print-ready A4 version of this page — the timeline, the confirmed-vs-speculation table and the three teaching cases — is at [`handouts/ai-cyberattack-timeline.html`](handouts/ai-cyberattack-timeline.html) (open it in a browser and print to A4). Hand it out before the step-32 write-up exercise.

![AI cyberattacks: what actually happened — a one-page handout with a timeline, a confirmed-vs-speculation table and three teaching cases](../assets/reading-the-wave-handout.png)

## How to read each line

Give every claim one of three labels:

- **Confirmed** — a company disclosure, an FBI FLASH, or a government statement. You can cite who said it and stand behind the fact.
- **Claimed** — a victim on TV, or an expert's forecast. It is real that they *said* it; that is not proof it happened that way.
- **Misframed** — the report compresses, conflates, or links things that have no proven link.

The goal is not to call the news fake. Much of it is true. The goal is to know *which kind of true* each line is before you repeat it.

## The timeline, in three phases

### Phase 1 — the tool appears (July to November)

- **26 July 2026 — ARTEX published.** *Confirmed.* A developer using the name Autumn-27 publishes ARTEX on GitHub as an open-source, LLM-driven agentic penetration-testing framework. It ships no model of its own; it calls external models ([FBI FLASH-20261113-001](https://www.ic3.gov/CSA/2026/261113.pdf)).
- **From August — malicious use begins.** *Confirmed.* The FBI says a variety of actors have used ARTEX since at least August against financial services, government, technology, defence, energy, healthcare, manufacturing and telecoms. The public explainers of its two-graph design (an asset graph and an exploration graph in Postgres, a Go planner building a checklist, workers running real tools) are broadly accurate — the same architecture the FBI FLASH describes.
- **1–2 November — Barracuda.** *Confirmed company disclosure, with one caution.* Barracuda says an attacker used a valid cloud key it had given an AI vendor and never retired, then moved through about ten cloud accounts in roughly forty-four hours before an engineer noticed and stopped it. Barracuda says the activity *matches* ARTEX by probe names and behaviour — which describes the method, not who was behind it. Disclosed 11 November.
- **13 November — FBI FLASH.** *Confirmed.* The FBI publishes the techniques and indicators for ARTEX and warns it automates intrusions at machine speed. Some intrusions moved from first contact to privileged access in under three hours — *some observed intrusions*, not a fixed capability.
- **17–18 November — David Kennedy on television.** *Claimed.* A former NSA hacker warns of an "all-out cyber war" and says: "last November we had 62 critical vulnerabilities; this month 1,400, and that's due to AI." The underlying surge is real — more than 100,000 CVEs were published in 2026, more than double 2025 ([eSecurity Planet](https://www.esecurityplanet.com/vulnerabilities/news-2026-cves-100000-severity-scores-patch-priorities/); [Trend Micro](https://www.trendmicro.com/en/research/26/g/making-sense-of-the-vulnpocalypse.html)). But pinning the *whole* surge on AI is his inference, not a counted fact, and his numbers shift between appearances (50, then 62, then 1,400, then 1,500). Treat the exact figure as a talking point.

### Phase 2 — the Australia wave (early December)

- **3 December.** *Reported.* Crown says rewards-member details held by an outside provider were accessed; Cabrini Health detects an incident.
- **4 December.** *Confirmed disclosures.* Woolworths says a customer database of about 14 million records was accessed; Australia Post later discloses about 5 million customers and roughly 335,000 current and former staff. The same day, attacks on US state unemployment systems begin (see Phase 3).
- **8 December.** *Confirmed.* Microsoft's president publishes a white paper arguing AI safety "can't wait" and asking Congress to act in the first half of 2027. Woolworths reports a second incident that takes online shopping and its rewards programme offline.
- **9 December.** *Mixed.* NAB's app and internet banking are knocked offline for several hours by a denial-of-service attack, with **no customer data reported stolen** — which is why one widely shared reel is **misframed** when it attaches the "5 million" figure to NAB; that five million is Australia Post's. Bunnings confirms about 70,000 customer and supplier records accessed. Queensland's Department of Justice is breached when a caller posing as IT staff on Microsoft Teams persuades a staffer to share their screen and credentials; about 11,200 documents are taken, of which roughly 2,700 relate to one court — so a reel's "2,700 documents" is the subset, not the total. The on-air victim losses ($500, $113,000) are **claims**: Australia Post said the fraud shown was unrelated to its incident.
- **10 December.** *Mixed.* In *Fortune*, Microsoft's president says the most likely near-term AI incident is a disruption of critical infrastructure — water, food, power — and that it could happen within sixty days. That sixty-day window is **his assessment of what is possible, a forecast, not intelligence of a planned attack**. Separately, Changi Airport Group confirms a breach detected 6 December exposing passport and booking data for about 1.7 million passengers ([eSecurity Planet](https://www.esecurityplanet.com/threats/news-changi-airport-passport-data-breach-apac-singapore/)) — *confirmed*. Nestlé reports unauthorised third-party access to some data — *reported*.
- **11 December.** *Mixed.* Maryland's governor declares a state of emergency and mobilises National Guard cyber specialists (*reported*). A television bulletin reporting empty shelves at Woolworths, Coles and Bunnings is partly **misframed**: Bunnings' 70,000 and Woolworths' online shutdown are confirmed, but Coles was not disclosed as breached in the December wave (it had [announced a separate incident on 16 November](https://www.colesgroup.com.au/DownloadFile.axd?file=%2FReport%2FComNews%2F20261116%2F03161766.pdf), with no evidence of data loss), and a "100,000 refunds" figure was not verified.

### Phase 3 — US warnings and US states (mid-December)

- **13–14 December.** *Misframed framing of a real statement.* Microsoft's president repeats the warning on Fox News. A reaction clip brands it an "EXCLUSIVE" Fox warning of an attack within sixty days. In reality it was first a 10 December *Fortune* risk judgment, then repeated; the "running out of control" line comes from the 8 December white paper, not a new classified alert.
- **15 December.** *Confirmed.* Missouri declares an emergency. Virginia mobilises National Guard cyber specialists after a separate attack hit eight systems across four state agencies (Virginia did not declare an emergency that day). Canada publishes an action plan urging households to keep 72 hours of supplies; New Zealand issues similar three-day guidance. By mid-December, trade press lists at least seventeen states with attacks or disruptions on their unemployment systems since 4 December ([SecurityWeek / AP](https://www.securityweek.com/governors-of-missouri-and-virginia-announce-actions-over-cyberattacks-on-unemployment-systems/); [Stateline](https://stateline.org/2026/12/14/cyberattacks-hit-more-states-disrupting-key-services/)).
- **17 December.** *Mixed.* A prime-time host says attacks have disrupted government systems across more than a dozen states (confirmed) and that Canada, Britain, New Zealand and France are urging citizens to stock up. The stockpiling line is **misframed** as one new cyber warning: Canada's and New Zealand's guidance was new on 15 December and cyber-linked, but Britain's was an October 2026 campaign and France's 72-hour kit is long-standing all-hazards advice, not a new cyber alert.
- **21 December.** *Confirmed.* Kansas declares a disaster emergency. Its Department of Labor says its investigation confirmed that AI was used to get into the unemployment system, where staff had found suspicious activity on 7 December ([Kansas Department of Labor](https://content.govdelivery.com/accounts/KSOG/bulletins/4368105)). An AI agent obtained personal information, and people who claimed between 1 July 2018 and 9 December 2026 may be affected ([KMBC](https://www.kmbc.com/article/kansas-cyber-attack-disaster-declaration/74763029)). The governor's proclamation says Kansas is one of over 30 states affected ([GovTech](https://www.govtech.com/security/ai-cyber-attacks-prompt-kansas-too-to-declare-emergency)). Some posts say "more than 30 *other* states", which is slightly **misframed**: the count includes Kansas. No one has been publicly named as responsible.

## What the reels get wrong

- **"One tool caused everything."** No. The FBI says ARTEX was used by *a variety* of actors since August, and the wave mixes denial-of-service (NAB), Teams phishing (Queensland), and data theft from cloud and test systems (Australia Post, Changi). No disclosure attributes Woolworths, NAB or the US state attacks to ARTEX.
- **"Every outage is an attack."** No. Many outages in this period were upgrades, patches or unrelated faults. Jason Healey, a former White House cyber security official, told the [BBC](https://www.bbc.com/future/article/20261209-the-ai-hackpocalypse-is-coming-heres-how-to-get-ready) that many of the year's biggest outages came from companies rushing out updates without enough testing. The CVE surge is real; the claim that each outage is an AI attack is not.
- **"A 60-day attack is scheduled."** No. The sixty-day figure is a *window for a possible disruption*, a forecast, not intelligence of a planned attack.
- **"Victim fraud equals breach theft."** No. The on-air $500 and $113,000 stories are powerful television, but card fraud happens constantly from other sources, and the company named explicitly denied a link.

## Three lessons that hold for your work

Whatever the news gets wrong, three things are solid enough to build on:

1. **Stale access kills.** Barracuda's forty-four-hour breach began with one vendor key that was never retired. It is the cleanest case study in this wave because the company itself disclosed the key, the timeline and the method match. You practise the opposite in the steps on least privilege and secret scanning.
2. **Humans are still the entry point.** Queensland was not a zero-day. It was a fake IT worker on a Teams call getting a staffer to share their screen. No firewall stops that; training and verification do.
3. **Patching cannot keep up with disclosure volume.** Whether you use the on-air "1,400" or the industry total of more than 100,000 CVEs in 2026, the defensive lesson is the same: prioritise by exploitability and exposure, not by raw count.

## How you use this in step 32

When you write Valmora's incident report, apply the same three labels. Tie every number to the system it belongs to, never move a figure from one victim to another, and never upgrade a television anecdote to a finding. An honest report that says "claimed, not confirmed" is worth more to a client than a confident one that is wrong.

## Sources

Primary and reputable reporting, cited as claims where they are claims: [FBI FLASH-20261113-001](https://www.ic3.gov/CSA/2026/261113.pdf) (ARTEX techniques and timeline); [eSecurity Planet](https://www.esecurityplanet.com/vulnerabilities/news-2026-cves-100000-severity-scores-patch-priorities/) and [Trend Micro](https://www.trendmicro.com/en/research/26/g/making-sense-of-the-vulnpocalypse.html) (the 2026 CVE surge); [eSecurity Planet](https://www.esecurityplanet.com/threats/news-changi-airport-passport-data-breach-apac-singapore/) (Changi Airport); [SecurityWeek / AP](https://www.securityweek.com/governors-of-missouri-and-virginia-announce-actions-over-cyberattacks-on-unemployment-systems/) and [Stateline](https://stateline.org/2026/12/14/cyberattacks-hit-more-states-disrupting-key-services/) (US state systems); [Kansas Department of Labor](https://content.govdelivery.com/accounts/KSOG/bulletins/4368105), [KMBC](https://www.kmbc.com/article/kansas-cyber-attack-disaster-declaration/74763029) and [GovTech](https://www.govtech.com/security/ai-cyber-attacks-prompt-kansas-too-to-declare-emergency) (Kansas); [Business Insider](https://businessinsider.jp/article/2612-microsoft-brad-smith-cybersecurity-perfect-storm) (Microsoft's 60-day warning, reported from a Fox and Fortune interview). Company breach figures (Woolworths, Australia Post, Bunnings, Changi, Nestlé, Crown, Cabrini) are the companies' own disclosures as reported. Television segments are cited as statements made, not as proof of what happened.
