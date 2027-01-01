# The practice network: Valmora HQ on your laptop

Nothing physical is needed. Every router, switch and server is a small container, and one text file, `lab/valmora.clab.yml`, wires them together. It ships ready-made in this repo: the devices and the cables. **You** give it its addresses, switching, routing, services and security in Milestone 1, from your own address plan, and your agent shows the Cisco IOS form of every configuration beside it.

## Where you practise

| Where | What it is | What you do there | Who drives it |
| --- | --- | --- | --- |
| **Valmora's lab** (default, graded) | [containerlab](https://containerlab.dev/): routers run [FRRouting](https://docs.frrouting.org/) (OSPF, BGP, a Cisco-like command line, `vtysh`), switches are Linux bridges with VLANs, servers, staff desktops and the Kali attacker are containers | Design, build, break and fix the network; every attack and defence from step 13 on | Your agent, through the command line, with you approving every command |
| Cisco Packet Tracer (optional) | Cisco's own simulator for real IOS commands | Typing the IOS that CCNA tests, if you choose. Never graded | You (it has only a screen) |
| Cisco Modeling Labs Free (optional) | Real Cisco router and switch images, up to 5 network devices | Real IOS that your agent can reach over SSH | Your agent; x86 Windows laptops only |

## The topology

```mermaid
flowchart LR
  subgraph HQ["Head office"]
    HQR["hq-rtr (router and firewall)"]
    SW1["hq-sw1 (core switch)"]
    ADM["hq-admin (admin desktop)"]
    STF["hq-staff1"]
    SRV["servers from step 3: dc1, files, web, mail, juice"]
  end
  subgraph SOC["SOC network (from step 14)"]
    WAZ["wazuh"]
  end
  B1["br1-rtr + br1-staff1"]
  B2["br2-rtr + br2-staff1"]
  B3["br3-rtr + br3-staff1"]
  EDGE["edge (the lab's simulated internet)"]
  KALI["kali (attacker)"]
  HQR --- SW1
  SW1 --- ADM
  SW1 --- STF
  SW1 --- SRV
  HQR --- B1
  HQR --- B2
  HQR --- B3
  HQR --- EDGE
  EDGE --- KALI
  KALI -. "spare cable, plugged in for an inside attack" .- B1
  HQR --- WAZ
```

- **Head office:** `hq-rtr` (an FRRouting router that is also the firewall, from step 19), `hq-sw1` (the core switch; step 3 adds `hq-sw2` with two cables, for spanning tree and link aggregation, and on it a second staff desktop, a guest laptop, an ATM and a desk phone, all small Linux machines), an admin desktop and a staff desktop.
- **Three branches,** each a router and a staff desktop, joined to head office over simulated WAN links. Your plan covers 40 branches on paper; three are built, and adding a fourth is step 7's timed drill.
- **The servers** (`lab/up.sh --servers`, in step 1 for its web page and from step 3): `dc1` (a Samba Active Directory-compatible directory), `files` (Samba file shares), `web` (Valmora's internet banking front page, made up), `mail` (the lab's own mail server, made-up staff only) and `juice` ([OWASP Juice Shop](https://owasp.org/www-project-juice-shop/), a deliberately insecure practice shop).
- **The SOC** (`lab/up.sh --soc`, from step 14): Wazuh on its own network, which the lab can reach but not pass through.
- **The edge:** a router standing in for the internet, on the documentation range `203.0.113.0/24`. Kali sits behind it, as an outside attacker; a spare cable puts it inside a branch for an inside attack.

## Addresses

The lab lives inside **`10.66.0.0/16`** (IPv4) and **`fd66::/32`** (IPv6), the blocks in [SCOPE.md](../SCOPE.md). Your step 2 address plan for 40 branches must fit inside them, so every address you ever configure is in scope. The other ranges the lab uses are fixed:

| Range | What |
| --- | --- |
| `10.66.0.0/16`, `fd66::/32` | Valmora: your plan from step 2 |
| `203.0.113.0/24` | The lab's simulated internet edge (a documentation range, never routed on the real internet) |
| `10.67.0.0/24` | The SOC network (Wazuh) |
| `10.68.0.0/16`, `fd68::/32` | Your capstone company's lab (step 33) |

Step 1 comes before your plan, so `lab/step-01-setup.sh` gives the devices it uses temporary addresses from Valmora's block. They are never saved, and the next `lab/up.sh` starts blank again.

Servers take their addresses from your DHCP server (step 6) by reservation: `lab/up.sh --servers` prints each server's hardware (MAC) address, and step 13 has you reserve one address for each.

## The seal

The lab is sealed, and Step 00 proves it:

- **No management network.** containerlab normally gives every device a management connection to your computer. This lab turns it off, so no device has a path out through it.
- **No route out.** No device has a route to a private network outside the lab's own ranges, or to the real internet. The edge router's "internet" is the documentation range only.
- **Tools join only when a step needs them.** NetBox, Batfish, the Suricata and Zeek sensors, GoPhish, BloodHound CE, Velociraptor and the AI red-team toolbox are tool groups that `lab/up.sh --with <group>` starts; the sensors share hq-rtr's network and GoPhish runs inside Kali, so neither adds a way out ([the list](../lab/README.md#tool-groups)).
- **Outbound traffic dropped.** The lab can download packages only while `lab/build-images.sh` builds the images, before the seal; after that, nothing leaves.
- **Attack tools live only in Kali.** Your agent runs them as `docker exec clab-valmora-kali <tool> ...`, and every target is checked first: by the scope guard in Claude Code, by you in OpenCode.

Tested on a Mac on 20 December 2026: with the lab sealed, Kali couldn't reach the internet or the old management network, even after adding a route itself; Wazuh's network could be reached from the lab but not passed through.

## The SOC: Wazuh 5, and what to expect

A SOC is the team that watches a company's systems around the clock ([what it does, and who works in one](the-soc.md)). In the lab, it is this network, Sentinel and you.

Wazuh 5 differs from the 4.x guides you'll find online: alerts are called **findings** and agents enrol with a **token**. Its generated passwords and the enrolment token are written to `lab/secrets/`, which never goes into git. Two things the Mac test found, which become exercises:

- **Wazuh ships its Suricata rules switched off.** Step 14 turns them on.
- **Wazuh labels a port scan as data exfiltration** rather than reconnaissance. Step 14 has you spot the wrong label and write your own rule mapped to MITRE ATT&CK T1046.

## Measured on a Mac (20 December 2026)

Apple M1 Max, 32 GB, Docker Desktop, containerlab 0.83.0, FRRouting 10.7.1, Wazuh 5.0.0 (arm64), Suricata 8.0.9:

The first prototype:

- The network (four routers, two VLANs, web and file servers, three desktops, Kali) started in about 4 seconds and used about 105 MB.
- OSPF reached Full in under a minute; pings crossed branch to head office; tshark captured them; `nmap -sV -oX` from Kali found the servers.
- Wazuh used about 3.7 GB; the whole lab with Wazuh about 4.9 GB, peaking at 5.5 GB of Docker's 8 GB once events flowed. One script started the lab, the IDS and Wazuh in 72 seconds, with detection live about 5 minutes later.
- An nmap scan from Kali became a Wazuh finding naming Kali as the source.

This repo's final lab files, which run more in each machine than the prototype, were then run end to end on the same Mac (network isolation, monitoring and alerting, all scope-guard tests, and the emergency stop all checked). **Plan with these figures:** the core lab used about 1.1 GB, and the whole lab with the servers, intrusion detection and Wazuh about 6.2 GB of Docker's 8 GB. **Still to be tested:** Windows laptops (WSL2), Intel Macs, and the 16 GB memory floor — until those are measured, treat the 16 GB figure as a target.

## Still to add to the lab

IPv6 on every link, a second switch for spanning tree, access lists, NAT, DHCP and DNS, router logs into Wazuh and SSH to the routers are built by you in Milestone 1 rather than shipped, because building them is the CCNA work.

---

[Back to the README](../README.md) · [Set up your computer](set-up-your-computer.md) · [Safety and scope](safety-and-scope.md)
