# Class 9 of 15: Passwords and the directory, the report, and segmentation

> 🎓 **At the 26-class beginner pace,** this workspace covers classes 16 to 17: work only on the steps [your class lists](../semester-edition.md#the-beginner-pace-26-classes).

**Steps:** [17 Passwords and the Directory](../../step-17-passwords-and-the-directory/), [18 Write It Up](../../step-18-write-it-up/), [19 Segmentation and Zero Trust](../../step-19-segmentation-and-zero-trust/).

**After this class:** finish the steps at home, record the defence, and submit milestone 3.

> 🤝 **Use Claude Code or [OpenCode](../set-up-opencode.md) for this class.** The prompts, the evidence and the grading are the same.
>
> 🛡️ **Our pick for the security work is OpenCode.** You choose the model, so one company's safety checks can't stop allowed work; and it can run free or entirely on your laptop ([all the reasons](../set-up-opencode.md#why-opencode-is-our-pick-for-security-work)). Its fence tests must pass first ([Step 00](../../step-00-ready-scoped-and-sworn/), instruction 10). The scope guard works only in Claude Code, so in OpenCode read every target before you approve it. **Did Claude switch to an older model, or stop?** [What to do](../when-claude-switches-models.md).

## Before class: read

**Step 17.**

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [Samba as an Active Directory domain controller](https://wiki.samba.org/index.php/Setting_up_Samba_as_an_Active_Directory_Domain_Controller): the directory server you harden and attack
- [NIST SP 800-63B: authentication](https://pages.nist.gov/800-63-4/sp800-63b.html): modern password and authentication rules
- [Passkeys (FIDO Alliance)](https://fidoalliance.org/passkeys/): phishing-resistant sign-in
- [hashcat wiki](https://hashcat.net/wiki/): crack hashes from your own lab
- [BloodHound Community Edition](https://bloodhound.specterops.io/): map attack paths through your own directory
- [Impacket](https://github.com/fortra/impacket): the directory protocol tools

**Step 18.**

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [NIST SP 800-115: technical guide to security testing](https://csrc.nist.gov/pubs/sp/800/115/final): a standard shape for a security test report
- [ISO/IEC 29147: vulnerability disclosure](https://www.iso.org/standard/72311.html): how to disclose a vulnerability responsibly
- [CVSS v4.0 specification (FIRST)](https://www.first.org/cvss/v4-0/): scoring each finding consistently

**Step 19.**

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [nftables wiki](https://wiki.nftables.org/wiki-nftables/index.php/Main_Page): firewall rules between the zones, on the Linux routers
- [OPNsense documentation](https://docs.opnsense.org/): a full firewall option with a console
- [Cloudflare Access](https://developers.cloudflare.com/cloudflare-one/policies/access/): identity-aware access to a protected service
- [MITRE ATT&CK](https://attack.mitre.org/): lateral movement, the technique you block

## The plan for 3 hours

| Time | What |
| --- | --- |
| 0:00 to 0:15 | The idea of the day, explained by the instructor, with AI closed; questions |
| 0:15 to 0:30 | Start each step's thread; the design call written and committed |
| 0:30 to 1:15 | Step 17: instructions 1 to 4, every command approved and explained |
| 1:15 to 2:00 | Step 18: instructions 1 to 4, every command approved and explained |
| 2:00 to 2:45 | Step 19: instructions 1 to 4, every command approved and explained |
| 2:45 to 2:45 | Check, commit and push what you have; note where you stopped |
| 2:45 to 3:00 | Show one result to a classmate and explain one command you approved |

## Step 17: Passwords and the Directory

> 🏦 **Valmora's ask:** Farah knows most break-ins end at the directory, where one over-privileged account opens everything. She wants passwords that resist guessing and a directory where no single account is a master key.

**In class:** instructions 1 to 4. **At home:** the rest, the practice questions and `NOTES.md`.

### In class

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 17 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-17-passwords-and-the-directory/README.md first. Start step-17-passwords-and-the-directory/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: What is Valmora's password and lockout policy, and where do passkeys fit?** Decide length, rotation, lockout threshold and window, rate limits, and whether passkeys are offered or required for admins. The sharp question: how do you stop lockout becoming a denial-of-service against your own users? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 17 in the Decisions table of step-17-passwords-and-the-directory/NOTES.md. The question is: What is Valmora's password and lockout policy, and where do passkeys fit? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Set a modern password policy and harden sign-in.

```text
On Valmora's portal, set the policy from my design call: a long minimum, no forced rotation, a blocklist of common and breached passwords, Argon2 hashing, rate limits and lockout with a cooling-off, and MFA. Offer passkeys and require them for admin accounts. Show me each control and explain why it follows current guidance rather than old complexity rules.
```

**4.** Crack lab hashes to see why slow hashing matters.

```text
Export the password hashes from the lab's own directory. Run hashcat against them with a small wordlist inside Kali. Show me how fast weak passwords fall and how a strong passphrase resists. Then switch a test account to Argon2 and show the difference. Add these as findings.
```

### At home

**5.** Guess against your own sign-in page, within limits.

```text
Run a small, rate-limited password-guessing attempt with Hydra against Valmora's own portal login only, to show the lockout and rate limits firing. Stop as soon as they do. Show me the Wazuh alert for repeated failures (ATT&CK T1110), and confirm nothing left the lab.
```

**6.** Tidy the directory: tiers, delegation, Kerberos.

```text
In the Samba directory, list every account with elevated rights, separate admin accounts from everyday ones (tiered admin), remove any unconstrained delegation, and give service accounts strong passwords. Explain each change in plain words and write it in FINDINGS.md.
```

**7.** Walk an attack path, then cut it.

```text
Run the BloodHound collector against the lab directory and show me the shortest path from a normal user to directory admin. Pick the one edge cheapest to cut (for example a Kerberoastable service account or a bad group membership), fix it, and show BloodHound finding no path after. Add a detection rule for the technique (for example a service-ticket request flood).
```

**8. AI versus AI drill.** Raider tries to reach directory admin; Sentinel should see it.

```text
Approve this drill: Raider, from a foothold on a staff desktop, tries to reach directory admin in the lab using the paths you didn't cut. Show me how far it got, which steps Sentinel caught, and what you need to fix next. Record it in NOTES.md.
```

**9. AI-closed check.** Read a set of Kerberos and sign-in logs with AI closed and point out the Kerberoasting attempt and the password-spraying attempt, with the ATT&CK id for each. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-17-passwords-and-the-directory. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-17-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Done today when

Your sign-in resists small-scale guessing (lockout and rate limits fire, hashes are slow); the directory has no unconstrained delegation and no crackable service-account password; BloodHound shows a path before your fix and none after; and each finding has a detection rule.

## Step 18: Write It Up

> 🏦 **Valmora's ask:** Farah has to take your findings to the board and to the regulator. She needs a report that a non-technical director understands in the first page and a fixer can act on in the rest, with proof that what you reported is really fixed.

**In class:** instructions 1 to 4. **At home:** the rest, the practice questions and `NOTES.md`.

### In class

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 18 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-18-write-it-up/README.md first. Start step-18-write-it-up/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: How do you rank findings for a board: by technical severity or by business impact?** A high-severity flaw on a low-value system versus a medium on the payments path: which leads your report? Decide and apply it. Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 18 in the Decisions table of step-18-write-it-up/NOTES.md. The question is: How do you rank findings for a board: by technical severity or by business impact? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Gather the evidence from milestone 3.

```text
Collect the findings from steps 13 to 17 (the FINDINGS.md files, scan outputs, the exploit proof, the BloodHound paths) and list them with their evidence files. Flag any finding whose evidence is thin, so I can strengthen it before it goes in the report.
```

**4.** Write the executive summary.

```text
Draft an executive summary for REPORT.md following my design-call ranking: in plain language, what was tested, the three things that matter most, and what Valmora should do first. No jargon. I'll edit it; show me where you've assumed a technical reader and fix it.
```

### At home

**5.** Write the findings.

```text
For each finding, write a section: title, CVSS 4.0 severity, where it is, business impact, evidence (with the file), how to reproduce it in the lab, and the fix. Keep attacker detail to what a fixer needs. Order them by my ranking.
```

**6.** Retest every finding.

```text
Rerun the check for each finding and mark it closed or still open in the report, with the evidence of the retest. For anything still open, say why and what the risk is meanwhile.
```

**7.** Write a responsible-disclosure letter.

```text
Write disclosure-letter.md: a template letter reporting a hypothetical flaw found in a system Valmora doesn't own, to its owner and to the national CERT (PKCERT in Pakistan, or the learner's own). Include what to say, what not to say, and how long to wait. Make clear it is a template and is sent to no one.
```

**8. Go further (optional, not graded).** Test again after every change. A fix can come undone when somebody changes a firewall rule or rebuilds a server, and a yearly test won't notice. So big companies are starting to test all the time. You do the same in your lab, on demand.

```text
Build a retest that I can run again after every lab change. In raider/retest/, keep a list of the findings I have closed in steps 13 to 17, each with the exact check that proved it closed. This is not a new attack: Raider runs only the checks on that list, plans nothing and tries nothing else. Every check goes through the one function in raider/ that starts tools, with its scope check, limits and stop switch. If a check needs a tool that function doesn't allow, put the finding on a retest-by-hand list; don't add the tool. One command runs the whole list and gives each finding one of three results: still closed, reopened, or couldn't check. A check that failed to run is never still closed. Write a drill plan in NOTES.md with every command and wait for my approval; a new or changed check needs my approval again. Then prove that it works: with my approval, undo one fix in the lab, run the list and show me that finding reopened, put the fix back, and show me it closed. I start every run myself; don't schedule it and don't put it in GitHub's CI, which can't reach my lab.
```

**9. AI-closed check.** Given one finding's evidence, write its executive-summary line and its business-impact sentence yourself, with AI closed, then compare. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-18-write-it-up. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-18-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Done today when

The report's first page would let Farah brief the board, every finding has evidence and a fix an engineer could follow, each one is retested and marked closed or open, and the disclosure letter is one a real owner could act on without needing to chase you.

## Step 19: Segmentation and Zero Trust

> 🏦 **Valmora's ask:** In the rival bank's robbery, the attackers got onto a staff desktop and walked straight to the payments server. Farah wants a network where getting one desktop gets you almost nothing.

**In class:** instructions 1 to 4. **At home:** the rest, the practice questions and `NOTES.md`.

### In class

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 19 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-19-segmentation-and-zero-trust/README.md first. Start step-19-segmentation-and-zero-trust/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Which flows between zones does Valmora actually need, and what is the default?** List the real flows (staff to web, ATM to controller, and so on). Everything else is denied. The sharp question: what breaks the day you turn on default deny, and how do you find out safely? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 19 in the Decisions table of step-19-segmentation-and-zero-trust/NOTES.md. The question is: Which flows between zones does Valmora actually need, and what is the default? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write default-deny rules between the zones.

```text
Turn my step 3 zones into nftables rules on the lab routers with a default-deny stance: list only the flows the business needs, each with a comment and a business reason, in lab/configs/firewall/. Apply them and show me what still works and what stopped. Roll back anything that broke a needed flow and add that flow explicitly.
```

**4.** Prove the segmentation with a test.

```text
Extend tests/zones.sh to try every cross-zone move an attacker might: staff to payments, guest to staff, ATM to directory, and so on. Each must be blocked unless it's a listed flow. Save the matrix to evidence/segmentation.txt.
```

### At home

**5.** Add identity-aware access to the payments server.

```text
Put the payments server behind identity-aware access so reaching it needs an approver's identity and a managed device, not just being on the staff VLAN. Use Cloudflare Access for its edge, or a lab reverse proxy that checks the Better Auth session and a device marker. Show me an approver reaching it and an analyst, on the same network, refused.
```

**6.** Let Raider try to move, and block it.

```text
Approve this drill plan: from a foothold on a staff desktop, Raider tries to reach the payments server by every route. Run it in the lab and show me each attempt blocked, and which control blocked it (firewall, identity-aware access or the directory fix from step 17).
```

**7.** Detect the attempt.

```text
Write a detection rule (Suricata or Wazuh) that fires when a host tries to open a connection across a zone boundary it shouldn't, mapped to ATT&CK lateral movement. Test it by repeating one blocked move and showing the alert and a Sentinel case.
```

**8. AI versus AI drill.** Raider tries to move from a staff desktop to the payments server.

```text
Run the full drill: Raider attempts lateral movement across Valmora HQ. Record time to reach any new zone (should be none), which controls held, which detection rules fired, and anything that got further than you expected. Put it in NOTES.md.
```

**9. AI-closed check.** Read a firewall ruleset with AI closed and say which of five flows it allows, and whether a staff desktop could reach the payments server. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-19-segmentation-and-zero-trust. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-19-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Done today when

From a compromised staff desktop, no path reaches the payments server; every allowed flow has a business reason; the cross-zone test proves it; and an attempt to cross a boundary raises an alert.

---

[Your class, week by week](README.md) · [Semester edition](../semester-edition.md) · [Class 10 →](class-10.md)
