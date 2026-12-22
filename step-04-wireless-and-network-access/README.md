# Step 04: Wireless and Network Access

You control who gets onto Valmora's network at all. In the lab, staff sign in to the wired network through 802.1X against a RADIUS server, and port security limits what can plug in. For the branches' Wi-Fi, you write a reviewed design: WPA3, lightweight access points under a wireless LAN controller, one WLAN per zone, and the right AP modes and roaming. Your agent designs the Wi-Fi and you check every WLAN against the zones of step 3.

> 🏦 **Valmora's ask:** A contractor once plugged a laptop into a branch wall socket and got the staff network. Farah wants the network to ask who you are before it lets you in, and branch Wi-Fi where a guest can never reach a teller.

> 🎓 **In a class?** This step is part of **class 5 of 26** at the beginner pace, or **class 3 of 15** (with step 05) at the faster pace. Open the [class 3 workspace](../docs/classes/class-03.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** CCNA 2 (Switching and network access); not on SecAI+. PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 🖧 **Milestone 1 builds the network the rest of the bootcamp attacks and defends.** You configure FRRouting and Linux in the lab, and your agent shows the Cisco IOS form of every configuration beside it in `ios/`, so you learn to read IOS as CCNA expects. Typing IOS yourself in Cisco Packet Tracer is optional exam practice ([the practice network](../docs/the-practice-network.md)).

> 📶 **Wi-Fi is a reviewed design, not a lab.** Containers can't radiate, so the wireless half of this step is a written design that you check and defend. Building it hands-on in Cisco Packet Tracer is in **Go further**, optional and not graded.

## Learn first

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf): domain 2's wireless and network-access topics
- [FreeRADIUS documentation](https://www.freeradius.org/documentation/): the RADIUS server in the lab
- [hostapd and IEEE 802.1X (wpa_supplicant project)](https://w1.fi/hostapd/): the 802.1X authenticator on the switch port

## Why this step matters

Most break-ins start with getting onto the network. 802.1X turns a wall socket from an open door into a sign-in, and port security limits the damage of a laptop that shouldn't be there. Wi-Fi is the door without a wall: a guest WLAN that lands in the wrong VLAN undoes all of step 3's work, so every WLAN is checked against the zones.

## What you will learn

- How 802.1X works: supplicant, authenticator and authentication server, with RADIUS between them
- How port security limits MAC addresses on a port, and what each violation mode does
- How a WLC and lightweight APs work (CAPWAP), the AP modes, and how WLANs map to VLANs
- Why WPA3 (SAE) replaces WPA2's pre-shared key, and how to plan channels

## What you will build

A FreeRADIUS server in the lab with staff accounts (synthetic), 802.1X on staff access ports so only signed-in devices reach the staff VLAN and the rest are blocked or quarantined as your design call says, port security on ATM ports, and `wifi-design.md`: a branch Wi-Fi design with a WLC, lightweight APs, WLANs mapped to zones, WPA3, AP modes, channels and roaming.

## Key concepts

- **Supplicant, authenticator, authentication server:** the device asking in, the switch port or AP enforcing, and the RADIUS server deciding
- **RADIUS:** the protocol switches and APs use to ask a central server whether a user or device may connect
- **Port security:** a limit on which or how many MAC addresses a switch port accepts, with a violation mode: protect, restrict or shutdown
- **WLC and lightweight AP:** a controller that manages many APs over CAPWAP tunnels, so policy lives in one place
- **WPA3-Personal (SAE):** a Wi-Fi handshake that resists offline password guessing, unlike WPA2's pre-shared key

## Prerequisites

- [Step 03](../step-03-switching/README.md) finished and tagged `step-03-done`.
- [ETHICS.md](../ETHICS.md) signed and [SCOPE.md](../SCOPE.md) filled in (Step 00).

## Build it with your agent

> 🧭 **Your agent** is Claude Code or OpenCode, whichever you choose for this step ([how to work in each](../docs/working-with-your-agent.md)).
>
> - **Claude Code:** a new thread in Claude Desktop's **Code** tab, on your fork's folder.
> - **OpenCode:** a new session on the top folder of your fork.
>
> Everything after that is the same. You never type in a terminal: your agent runs every command, you approve each one and ask it to explain anything you can't. Paste each prompt as written, then question the answer. When a result fails a test, don't move on: ask your agent why and fix it first ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). An instruction marked **Go further** is optional and not graded.

> 🤝 **Use Claude Code or [OpenCode](../docs/set-up-opencode.md) for this step.** The prompts, the evidence and the grading are the same. **Did Claude switch to an older model, or stop?** [What to do](../docs/when-claude-switches-models.md).

### What good looks like

A staff desktop that signs in lands in the staff VLAN; one that doesn't is blocked or quarantined as you decided; a second device on an ATM port is blocked; and the Wi-Fi design passes your own zone check line by line, with a guest provably unable to reach staff systems.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| FreeRADIUS | command line inside its container, `radtest` to check users |
| hostapd and wpa_supplicant | command line on the switch and desktop containers |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 04 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-04-wireless-and-network-access/README.md first. Start step-04-wireless-and-network-access/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: What happens to a device that fails 802.1X: blocked, or a quarantine VLAN?** Blocking is simple; a quarantine VLAN lets a broken laptop reach the help desk. Decide, and say what the quarantine VLAN may reach. Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 04 in the Decisions table of step-04-wireless-and-network-access/NOTES.md. The question is: What happens to a device that fails 802.1X: blocked, or a quarantine VLAN? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Start a RADIUS server with synthetic staff accounts.

```text
Use the lab's FreeRADIUS server (the radius node, cabled to hq-sw1 port 4) and put it on the management VLAN. Create five synthetic staff accounts (marked fake) with generated passwords stored in lab/secrets/. Test one with radtest and show me the Access-Accept and an Access-Reject for a wrong password.
```

**4.** Turn on 802.1X for the staff ports.

```text
Configure 802.1X on the staff access ports of the HQ switch using hostapd's wired authenticator against our RADIUS server, with the failure behaviour from my design call. Configure a staff desktop as a supplicant. Show me a desktop that signs in reaching the staff VLAN and one that doesn't landing where my design call says. Write the IOS form beside it in ios/access.txt (aaa new-model, radius server, dot1x system-auth-control, authentication port-control auto).
```

**5.** Lock the ATM ports with port security.

```text
Limit each ATM access port to one known MAC address with a violation mode that shuts the port. Then connect a second container to an ATM port and show me what happens. Explain the three violation modes (protect, restrict, shutdown) and write the IOS form in ios/access.txt (switchport port-security maximum 1, mac-address sticky, violation shutdown).
```

**6.** Have your agent design branch Wi-Fi. Then check it against your zones.

```text
Write step-04-wireless-and-network-access/wifi-design.md: Wi-Fi for a typical Valmora branch with a WLC at HQ and lightweight APs in the branch over CAPWAP. Give one WLAN per zone (staff with WPA3-Enterprise against our RADIUS, guest with WPA3-Personal and client isolation), the VLAN each WLAN maps to, the AP mode for each AP (local or FlexConnect, and one monitor-mode AP for rogue detection), 2.4 GHz channels 1, 6 and 11, 5 GHz channel plan and how roaming works. I'll check each WLAN against my step 3 zones myself.
```

**7.** Check every WLAN against the zones, with AI closed, and record what you'd change.

**8. Go further (optional, not graded).** Build the branch Wi-Fi in Cisco Packet Tracer with a WLC and two lightweight APs, and show a guest can't reach a staff host.

**9. AI-closed check.** Read the 802.1X log from a failed sign-in and say, without AI, which of the three roles refused it and why. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-04-wireless-and-network-access. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-04-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- RADIUS and 802.1X configurations in `lab/configs/`
- `ios/access.txt`
- Captures of an 802.1X sign-in (EAPOL and RADIUS)
- `wifi-design.md` with your zone check
- Port-security violation output

## Testing targets

- A signed-in staff desktop reaches the staff VLAN; an unsigned one doesn't.
- A second MAC on an ATM port shuts it.
- Every WLAN in `wifi-design.md` maps to the right zone, checked by you.

## Practice questions

> 📝 Ten scenario questions in the CCNA style, tagged with the PCCD-F paper and domain they practise. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** In 802.1X, what role does the switch port play?

- A. The authenticator.
- B. The supplicant.
- C. The authentication server.
- D. The certificate authority.

*Choose one.*

**2.** An ATM port is set to `switchport port-security violation restrict`. A second device connects. What happens?

- A. The port shuts down until an engineer re-enables it.
- B. Its frames are dropped, and a log message and counter record it.
- C. Its frames are dropped silently, with no log message or counter to show it.
- D. The port lets both devices in and logs it.

*Choose one.*

**3.** Why does WPA3-Personal resist offline password guessing better than WPA2-Personal?

- A. It forces a longer password by default, so guessing takes much longer.
- B. It hides the network's name.
- C. It encrypts only the first packet.
- D. SAE doesn't expose a handshake an attacker can test passwords against offline.

*Choose one.*

**4.** Which AP mode lets a branch AP keep switching traffic locally if its link to the WLC at HQ goes down?

- A. FlexConnect
- B. Local
- C. Monitor
- D. Sniffer

*Choose one.*

**5.** Which 2.4 GHz channels don't overlap in most countries?

- A. 1, 2 and 3
- B. 1, 5 and 9
- C. 6, 11 and 13
- D. 1, 6 and 11

*Choose one.*

**6.** What carries traffic between a lightweight AP and its WLC?

- A. 802.1Q trunks
- B. CAPWAP tunnels
- C. GRE over IPsec
- D. LACP bundles

*Choose one.*

**7.** A guest WLAN is mapped to the staff VLAN by mistake. What is the result?

- A. Guests are refused at the WPA3 handshake.
- B. The WLC stops every WLAN until the mapping is fixed.
- C. Guests get an address on the staff network.
- D. Guests get internet access only.

*Choose one.*

**8.** Which protocol does an 802.1X device use to talk to the switch before it is allowed in?

- A. RADIUS
- B. DHCP
- C. EAPOL (EAP over LAN)
- D. CAPWAP

*Choose one.*

**9.** What does `switchport port-security mac-address sticky` do?

- A. Locks the port to any MAC that has ever connected.
- B. Copies the MAC address to the RADIUS server.
- C. Learns the MAC and saves it in the running config.
- D. Keeps the port up even after a violation.

*Choose one.*

**10.** Why should the guest WLAN use client isolation?

- A. So guests can't reach the internet until they accept the terms.
- B. So one guest's device can't reach another guest's device.
- C. So guests don't need a password.
- D. So guests roam faster between APs.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **A.** The switch enforces: it relays EAP between the device and RADIUS and opens the port only on success. B is wrong: the supplicant is the device asking in. C is wrong: that is the RADIUS server. D is wrong: 802.1X has no CA role of its own. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* Read: [FreeRADIUS documentation](https://www.freeradius.org/documentation/).

2. **B.** Restrict drops and logs; protect drops silently; shutdown error-disables the port. A is wrong: that is shutdown. C is wrong: that is protect. D is wrong: no mode allows the extra device. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

3. **D.** WPA2's four-way handshake can be captured and cracked offline; SAE needs a live exchange per guess. A is wrong: password length is still up to the owner. B is wrong: hiding the SSID isn't security. C is wrong: it encrypts all traffic. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

4. **A.** FlexConnect APs can switch locally and keep serving clients when the WAN fails. B is wrong: local mode tunnels all traffic to the WLC. C is wrong: monitor mode doesn't serve clients. D is wrong: sniffer mode captures for analysis only. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

5. **D.** Channels are 5 MHz apart and 20 MHz wide, so 1, 6 and 11 are clear of each other. A is wrong: those overlap heavily. B is wrong: adjacent pairs still overlap. C is wrong: 11 and 13 overlap, and 13 isn't allowed everywhere. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

6. **B.** CAPWAP has a control tunnel and a data tunnel between AP and controller. A is wrong: trunks carry VLANs between switches. C is wrong: that's for site-to-site VPNs. D is wrong: LACP bundles links. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

7. **C.** The WLAN-to-VLAN map decides which zone a wireless client lands in; that's why each WLAN is checked. A is wrong: the handshake succeeds; the mapping is the problem. B is wrong: the WLC carries on happily. D is wrong: the VLAN, not the WLAN name, decides what they reach. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

8. **C.** EAPOL carries EAP on the wire to the switch, which relays it to RADIUS. A is wrong: RADIUS runs between the switch and the server. B is wrong: DHCP comes after access is granted. D is wrong: CAPWAP is AP to controller. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* Read: [FreeRADIUS documentation](https://www.freeradius.org/documentation/).

9. **C.** Sticky learning saves the first MAC seen so it doesn't have to be typed. A is wrong: it learns up to the maximum, not every MAC ever seen. B is wrong: RADIUS isn't involved. D is wrong: violations still apply. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

10. **B.** Isolation stops guests attacking each other on the same WLAN. A is wrong: internet access is what the guest WLAN is for. C is wrong: it has nothing to do with the password. D is wrong: roaming isn't affected. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

</details>

## Submission checklist

- [ ] **RADIUS:** synthetic staff accounts, accept and reject shown.
- [ ] **802.1X:** staff ports require sign-in; failures handled as your design call says.
- [ ] **Port security:** ATM ports limited and a violation shown.
- [ ] **Wi-Fi design:** WLC, APs, WLANs per zone, WPA3, AP modes, channels and roaming, checked against the zones.
- [ ] **AI-closed:** the failed sign-in explained from the log.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-04-done` and pushed to your fork.

## References

- [Cisco CCNA v2.0 exam topics](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf)
- [FreeRADIUS documentation](https://www.freeradius.org/documentation/)

---

[← Step 03](../step-03-switching/README.md) · [Roadmap](../README.md#roadmap) · [Step 05 →](../step-05-routing-between-sites/README.md)
