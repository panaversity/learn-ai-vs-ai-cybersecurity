# Step 17: Passwords and the Directory

You take on the two things attackers want most: passwords and the directory that grants access. You set a real password policy with MFA, passkeys, lockout and rate limits, then tier the admin accounts and tidy the Samba directory's delegation and Kerberos. You attack your own lab: crack hashes you copied from it, run small-scale guessing against your own sign-in page, and walk an attack path through your own directory with BloodHound.

> 🏦 **Valmora's ask:** Farah knows most break-ins end at the directory, where one over-privileged account opens everything. She wants passwords that resist guessing and a directory where no single account is a master key.

> 🎓 **In a class?** This step is part of **class 16 of 26** at the beginner pace, or **class 9 of 15** (with steps 18 and 19) at the faster pace. Open the [class 9 workspace](../docs/classes/class-09.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** CCNA 4 (Network services and security); not on SecAI+. PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> ⚔️ **Milestone 3: ethical hacking on your own lab.** In step 15 you build **Raider**, your own Agentic Offensive Framework: an agent loop you give one goal, that then plans, drives trusted tools and retries on its own, the mirror of the Sentinel you built in Milestone 2 ([the adversary](../docs/the-adversary.md#build-your-own-aof-meet-raider)). You approve the goal and the plan, then let Raider run autonomously at machine speed; the sealed network keeps every attack inside the lab, Raider checks each command against the scope guard before it runs, and you only study the real ARTEX, never run it. Every drill ends in the loop: find, attack, fix, prove, detect ([the loop](../docs/the-loop.md)).

> 🪟 **Samba by default; Windows optional.** The graded work uses Samba's Active Directory-compatible directory in the lab, and covers only the Kerberos, LDAP and delegation flaws that behave the same in Samba and in Windows. The Windows-only paths (certificate services, Group Policy abuse) are in the **Go further** Windows Active Directory track ([the Windows track](../docs/windows-ad-track.md)).

## Learn first

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [Samba as an Active Directory domain controller](https://wiki.samba.org/index.php/Setting_up_Samba_as_an_Active_Directory_Domain_Controller): the directory server you harden and attack
- [NIST SP 800-63B: authentication](https://pages.nist.gov/800-63-4/sp800-63b.html): modern password and authentication rules
- [Passkeys (FIDO Alliance)](https://fidoalliance.org/passkeys/): phishing-resistant sign-in
- [hashcat wiki](https://hashcat.net/wiki/): crack hashes from your own lab
- [BloodHound Community Edition](https://bloodhound.specterops.io/): map attack paths through your own directory
- [Impacket](https://github.com/fortra/impacket): the directory protocol tools

## Why this step matters

Passwords are the control users touch every day and attackers attack most. The modern advice (long passphrases, no forced rotation, MFA, passkeys, lockout) is often the opposite of old habits, so it is worth learning properly. The directory is the crown jewels: Kerberoasting and bad delegation turn one weak service account into domain-wide access. Walking the path in your own lab, then closing it, is how you learn to see it in a real one.

## What you will learn

- Modern password policy: length over complexity, no forced rotation, MFA and passkeys, lockout and rate limits
- How password hashes are stored and cracked, and why slow hashing matters
- How Kerberos, LDAP and delegation work in a directory, and where they go wrong
- How to map and cut an attack path through a directory

## What you will build

A password policy and sign-in hardening on Valmora's portal (MFA, passkeys offered, lockout, rate limits, slow hashing); tiered admin accounts and fixed delegation in the Samba directory with Kerberos monitored; and attacks on your own lab: cracking lab hashes, guessing against your own sign-in page, and a BloodHound path that you then cut.

## Key concepts

- **Slow password hashing:** storing passwords with a deliberately slow function (Argon2, bcrypt) so cracking is costly
- **MFA and passkeys:** a second factor, and a phishing-resistant sign-in bound to the site
- **Kerberoasting:** requesting a service ticket to crack a service account's password offline
- **Delegation:** letting one account act for another; unconstrained delegation is dangerous
- **Tiered admin:** separating everyday accounts from admin accounts so one compromise isn't total

## Prerequisites

- [Step 16](../step-16-web-application-attacks/README.md) finished and tagged `step-16-done`.
- [ETHICS.md](../ETHICS.md) signed and [SCOPE.md](../SCOPE.md) filled in (Step 00).

## Build it with your agent

> 🧭 **Your agent** is Claude Code or OpenCode, whichever you choose for this step ([how to work in each](../docs/working-with-your-agent.md)).
>
> - **Claude Code:** a new thread in Claude Desktop's **Code** tab, on your fork's folder.
> - **OpenCode:** a new session on the top folder of your fork.
>
> Everything after that is the same. You never type in a terminal: your agent runs every command, you approve each one and ask it to explain anything you can't. Paste each prompt as written, then question the answer. When a result fails a test, don't move on: ask your agent why and fix it first ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). An instruction marked **Go further** is optional and not graded.

> 🤝 **Use Claude Code or [OpenCode](../docs/set-up-opencode.md) for this step.** The prompts, the evidence and the grading are the same.
>
> 🛡️ **Our pick for the security work is OpenCode.** You choose the model, so one company's safety checks can't stop allowed work; and it can run free or entirely on your laptop ([all the reasons](../docs/set-up-opencode.md#why-opencode-is-our-pick-for-security-work)). Its fence tests must pass first ([Step 00](../step-00-ready-scoped-and-sworn/), instruction 10). The scope guard works only in Claude Code, so in OpenCode read every target before you approve it. **Did Claude switch to an older model, or stop?** [What to do](../docs/when-claude-switches-models.md).

### What good looks like

Your sign-in resists small-scale guessing (lockout and rate limits fire, hashes are slow); the directory has no unconstrained delegation and no crackable service-account password; BloodHound shows a path before your fix and none after; and each finding has a detection rule.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| hashcat, Impacket | command line inside Kali, against lab hashes and the lab directory only |
| BloodHound CE | collector inside Kali against the lab directory; you read its graph in the `bloodhound` tool group |
| Hydra | command line, small-scale, against your own lab sign-in page only |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- Cracking and guessing run only against hashes and sign-in pages in your own lab.
- Guessing is small-scale against your own page: no load attacks, no third-party services.

### The loop

Every attack in this step ends the same way, and the step isn't done until each finding in `FINDINGS.md` has all five: **find** the weakness, **attack** it in your own lab, **fix** it, **prove** the fix with a test that fails before and passes after, and **detect** it with a rule that would catch the attempt ([the loop](../docs/the-loop.md)).

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 17 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-17-passwords-and-the-directory/README.md first. Start step-17-passwords-and-the-directory/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: What is Valmora's password and lockout policy, and where do passkeys fit?** Decide length, rotation, lockout threshold and window, rate limits, and whether passkeys are offered or required for admins. The sharp question: how do you stop lockout becoming a denial-of-service against your own users? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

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

### Evidence to commit

- The password policy and sign-in controls shown working
- hashcat results and the Argon2 comparison
- `FINDINGS.md`: delegation and service-account fixes
- BloodHound before and after
- Detection rules for spraying and Kerberoasting

## Testing targets

- Lockout and rate limits fire under small-scale guessing; hashes are slow.
- BloodHound shows no path to admin after the fix.
- Rules fire for password spraying and a service-ticket flood.

## Practice questions

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** Which password rule follows current NIST guidance?

- A. Force a change every 30 days.
- B. Require three character types and a maximum of 12 characters.
- C. Forbid spaces and pasting.
- D. Allow long passphrases and don't force regular rotation.

*Choose one.*

**2.** Why store passwords with Argon2 or bcrypt rather than a fast hash like SHA-256?

- A. A slow hash makes large-scale cracking far more expensive.
- B. A slow hash can't be reversed, while a fast hash can be decoded directly.
- C. Fast hashes are not allowed by TLS.
- D. Slow hashes take less storage.

*Choose one.*

**3.** What is Kerberoasting?

- A. Flooding an authentication server with thousands of login attempts.
- B. Stealing a browser cookie.
- C. Requesting a service ticket and cracking it offline.
- D. Phishing an admin for their password.

*Choose one.*

**4.** Why is unconstrained delegation dangerous?

- A. It slows down Kerberos.
- B. A compromised server can act as any user who connects to it.
- C. It disables MFA.
- D. It stores every delegated user's password in plain text on that server.

*Choose one.*

**5.** How can account lockout be turned against your own users?

- A. Lockout makes hashing slower.
- B. Lockout tells the attacker which accounts have valid passwords, since only those lock.
- C. Lockout disables MFA.
- D. An attacker locks many accounts on purpose to deny service.

*Choose one.*

**6.** What makes passkeys resistant to phishing?

- A. The credential is bound to the real site and can't be used on a fake one.
- B. Passkeys are much longer than passwords, so they take far longer to guess.
- C. They are stored on a server.
- D. They expire every hour.

*Choose one.*

**7.** BloodHound shows a path from a normal user to admin. What does cutting one edge achieve?

- A. It deletes the admin account that sat at the end of the path.
- B. It resets every password.
- C. It removes the user from the directory.
- D. It breaks that path; you re-run to confirm no path remains.

*Choose one.*

**8.** Which belongs in the Windows-only 'Go further' track, not the graded Samba work?

- A. Kerberoasting a service account.
- B. LDAP enumeration of users.
- C. Active Directory Certificate Services abuse (ESC1 to ESC8).
- D. Unconstrained delegation.

*Choose one.*

**9.** Password spraying tries one common password against many accounts. Why does it beat lockout?

- A. It uses a faster hash.
- B. It disables the directory's lockout policy for all accounts at once.
- C. Each account sees one or two tries, under the lockout limit.
- D. It targets passkeys.

*Choose one.*

**10.** A service account has a weak password and a service ticket can be requested for it. What is the fix?

- A. Add it to the domain admins group.
- B. A long random password (or managed account), and watch ticket requests.
- C. Disable Kerberos for everyone.
- D. Shorten its password so it's easy to rotate.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **D.** Length beats complexity; rotate only on evidence of compromise. A is wrong: forced rotation leads to weak, predictable changes. B is wrong: short maximums and complexity rules weaken passwords. C is wrong: blocking spaces and paste hurts password managers. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [NIST SP 800-63B: authentication](https://pages.nist.gov/800-63-4/sp800-63b.html).

2. **A.** Deliberate slowness is the point for password storage. B is wrong: no good hash is reversible; speed is the issue. C is wrong: TLS is unrelated. D is wrong: storage is similar. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [NIST SP 800-63B: authentication](https://pages.nist.gov/800-63-4/sp800-63b.html).

3. **C.** A valid user can request tickets and crack weak service passwords away from the network. A is wrong: that's brute force. B is wrong: that's session theft. D is wrong: that's phishing. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [BloodHound Community Edition](https://bloodhound.specterops.io/).

4. **B.** Unconstrained delegation hands over others' tickets. A is wrong: speed isn't the issue. C is wrong: it doesn't touch MFA. D is wrong: it doesn't store passwords. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Samba as an Active Directory domain controller](https://wiki.samba.org/index.php/Setting_up_Samba_as_an_Active_Directory_Domain_Controller).

5. **D.** Lockout policy must balance guessing defence against self-inflicted denial of service. A is wrong: unrelated. B is wrong: it reveals nothing. C is wrong: unrelated. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html).

6. **A.** Origin binding defeats look-alike sites. B is wrong: length isn't the mechanism. C is wrong: the private key stays on the device. D is wrong: they don't expire hourly. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Passkeys (FIDO Alliance)](https://fidoalliance.org/passkeys/).

7. **D.** Attack paths are chains; removing a link can break the chain. A is wrong: no account is deleted. B is wrong: no reset needed. C is wrong: the user stays. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [BloodHound Community Edition](https://bloodhound.specterops.io/).

8. **C.** Certificate services and Group Policy abuse are Windows-specific. A is wrong: Kerberoasting works on Samba too. B is wrong: LDAP works on Samba. D is wrong: delegation works on Samba. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [GOAD installation](https://orange-cyberdefense.github.io/GOAD/installation).

9. **C.** Spraying spreads attempts to stay under per-account limits; detection needs a cross-account view. A is wrong: hashing isn't involved. B is wrong: it doesn't disable anything. D is wrong: passkeys resist it. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [NIST SP 800-63B: authentication](https://pages.nist.gov/800-63-4/sp800-63b.html).

10. **B.** Strong service-account secrets defeat offline cracking; monitoring catches attempts. A is wrong: that makes it far worse. C is wrong: Kerberos is needed. D is wrong: short passwords crack faster. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [BloodHound Community Edition](https://bloodhound.specterops.io/).

</details>

## Submission checklist

- [ ] **Policy:** length over complexity, no forced rotation, MFA, passkeys for admins, lockout, rate limits, slow hashing.
- [ ] **Cracking:** lab hashes cracked, Argon2 compared.
- [ ] **Directory:** tiered admin, delegation fixed, service accounts hardened.
- [ ] **Path:** a BloodHound path found and cut, with detection.
- [ ] **The loop:** every finding in `FINDINGS.md` has its attack, fix, test (failing before, passing after) and detection rule.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-17-done` and pushed to your fork.

## References

- [NIST SP 800-63B](https://pages.nist.gov/800-63-4/sp800-63b.html)
- [BloodHound CE](https://bloodhound.specterops.io/)
- [The Windows AD track](../docs/windows-ad-track.md)

---

[← Step 16](../step-16-web-application-attacks/README.md) · [Roadmap](../README.md#roadmap) · [Step 18 →](../step-18-write-it-up/README.md)
