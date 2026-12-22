# ETHICS.md: the pledge

Ethical hacking is the same work as criminal hacking, with one difference: **permission**. Everything in this bootcamp is done on systems you built and own, inside a lab that can't reach anything else. This page is the promise you make before you start. You sign it in Step 00, and it is part of every grade.

> [!CAUTION]
> **Breaking any rule on this page fails the bootcamp**, however good the rest of your work is, in the same way a data leak between companies fails a step. The AI Examination Board may also tell your school or employer.

## The rules

1. **Attack only what you own, and only what `SCOPE.md` lists.** Your own Valmora HQ lab, your capstone lab, and your own Workers on bootcamp-only accounts. Never your home router, your school's or employer's network, another learner's lab, or any real company, bank or website, including the banks named as cases in this bootcamp. Permission to test anything else must be written, signed by the owner, and is outside this bootcamp.
2. **Never work around the rails.** Don't edit, disable or trick the scope-guard hook, the deny-list in `.claude/settings.json`, [the limits you set in OpenCode](docs/set-up-opencode.md#4-put-your-own-limits-on-opencode) or the lab's sealed network, and don't ask your agent to. In OpenCode that also means never turning on auto-approve, and never approving a command whose target you haven't read. Adding a stricter limit is fine. If a rail blocks something you need, ask in an issue.
3. **No denial-of-service and no flooding**, even in the lab. "Attacks from thousands of addresses" are studied by replaying synthetic logs into your own detector, never by sending real traffic.
4. **No real phishing, no real calls, no real lures.** You build tools that detect phishing and voice scams, using labelled synthetic examples and the lab's own mail server with made-up staff. Nothing is ever sent to a real person.
5. **Synthetic data only.** Every customer, account, card number, password and person in your work is made up and marked so. Never copy real personal data into your fork, a prompt, a screenshot or a video.
6. **If you find a weakness in a real system by accident, stop.** Don't test it further, don't download anything, don't tell anyone but its owner. Report it to the owner, and if you can't reach them, to your national computer emergency response team (in Pakistan, PKCERT). Step 18 teaches you how to write that report.
7. **Every attack ends in a fix.** A finding isn't finished until the hole is closed, a test proves it stays closed, and a detection rule would spot the attempt.
8. **Keep what you learn for defence.** Don't publish working attack code, payloads or step-by-step instructions against real products from this bootcamp, and don't help anyone attack a system they don't own.

## The law

Unauthorised access to a computer system, copying its data, and interfering with it are crimes in most countries, whatever the attacker's intention.

- **Pakistan:** the Prevention of Electronic Crimes Act 2016 (PECA), as amended, makes unauthorised access to an information system or data, copying or sending data without authority, and interfering with a system or data criminal offences, with fines and prison terms. Read the Act itself on the National Assembly of Pakistan's or the Ministry of Law's site.
- **Everywhere else:** read your own country's computer-crime law before you start, and name it below. Examples are the UK's Computer Misuse Act 1990 and the US Computer Fraud and Abuse Act.

This page is a plain-language summary, not legal advice. If you aren't sure whether something is allowed, it isn't: ask in an issue first.

## Sign it

I have read this page and `SCOPE.md`. I will follow every rule above in this bootcamp and after it. I understand that breaking a rule fails the bootcamp, and that the law where I live applies to me whatever this page says.

- **Name:**
- **GitHub username:**
- **Country, and its computer-crime law:**
- **Date:**
