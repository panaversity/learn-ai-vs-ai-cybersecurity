# Set up your computer

You use the Windows laptop or Mac you already have, as it is: **no dual boot, no reinstall, no Linux-only track**. The lab (Valmora HQ) runs in Docker containers inside a small Linux system on your computer, and your agent, Claude Code or OpenCode, drives it. Step 00 walks you through this page in a thread, one screen at a time, and your agent checks each result.

| | Windows laptop | Mac |
| --- | --- | --- |
| Where the lab runs | Docker Desktop with its **WSL2** backend (Ubuntu) | Docker Desktop (or OrbStack) |
| Claude Code | The **Code** tab of Claude Desktop, in a **WSL session** | The **Code** tab of Claude Desktop |
| OpenCode | Runs inside Ubuntu, and you use it in your browser | OpenCode Desktop |
| Memory | 16 GB laptop (target minimum); give WSL2 8 GB (6 GB when Wazuh is off) | 16 GB Mac; give Docker 8 GB |
| Free disk | About 25 GB | About 25 GB |
| Status | **Still being tested** | Tested on an Apple Silicon Mac (M1 Max, 20 December 2026); Intel Macs still being tested |

**Before you start:** at least one agent (OpenCode, or Claude Desktop with a paid plan, Pro or above; [how to choose](working-with-your-agent.md#which-one-to-use)), GitHub Desktop, your fork cloned, and about an hour on a good connection (the lab images are large).

## Windows: WSL2 and Docker Desktop

1. **Switch on virtualization.** Most laptops have it on. If Docker later says it is off, it is a setting in your laptop's firmware (often called Intel VT-x, AMD-V or SVM); your laptop maker's support page shows where.
2. **Install WSL2 with Ubuntu.** You type this command yourself, once, because it needs an administrator window (with only OpenCode, you also type [a few to install it](set-up-opencode.md#1-install-opencode)): open PowerShell as administrator, run `wsl --install`, restart, then open **Ubuntu** from the Start menu and choose a Linux user name and password ([Microsoft's guide](https://learn.microsoft.com/windows/wsl/install)).
3. **Install Docker Desktop** and, in its settings, turn on the **WSL 2 based engine** and **WSL integration** for Ubuntu ([Docker's guide](https://docs.docker.com/desktop/features/wsl/)).
4. **Give WSL2 enough memory.** Your agent writes a `.wslconfig` file in your Windows home folder with `memory=8GB` (or `6GB` on a 16 GB laptop when you don't run Wazuh) and asks you to restart WSL.
5. **Keep your fork inside Ubuntu,** for example `/home/<you>/code/learn-ai-vs-ai-cybersecurity`, so the lab's files are fast to reach. In GitHub Desktop, **File → Add local repository** and give the WSL path (`\\wsl.localhost\Ubuntu\home\<you>\code\...`). If GitHub Desktop is slow with it, use VS Code's Source Control view with its WSL extension for commits instead.
6. **Open your agent there.** *Claude Code:* in Claude Desktop's Code tab, start a session and choose your Ubuntu distribution as where it runs (**Runs on**, then **Other machines**, or **WSL** in the environment selector), then pick your fork's folder. *OpenCode:* [install it inside Ubuntu](set-up-opencode.md#1-install-opencode).

## Mac: Docker Desktop (or OrbStack)

1. **Install Docker Desktop** for your chip (Apple Silicon or Intel) and give it **8 GB** of memory in **Settings → Resources**. OrbStack works too, and uses less memory.
2. **Open your agent on your fork's folder:** Claude Code in the Code tab, set to local, or [OpenCode Desktop](set-up-opencode.md#1-install-opencode).
3. Nothing else: containerlab runs from its own container image, so it doesn't need installing on your Mac. On Apple Silicon the routers use FRRouting's ARM build.

## Both: start the lab

Your agent does these with you in Step 00, and you approve each command:

1. `lab/build-images.sh --tools` pulls and builds the lab's images and every tool group's (once; they took about 20 GB on the test Mac, so have 25 GB of disk free).
2. `lab/up.sh` starts the network; `lab/status.sh` shows what is running and how much memory it uses.
3. The fence tests prove the lab is sealed ([safety and scope](safety-and-scope.md)).
4. `lab/down.sh` is the emergency stop. Time it.

**Memory rules of thumb** (from the Mac test): the core lab uses about 1.1 GB, and the whole lab with the servers, intrusion detection and Wazuh (step 14 on) about 6.2 GB of Docker's 8 GB. So on a 16 GB laptop, run Wazuh only in the steps that need it (`lab/up.sh --soc`), and close other heavy apps.

## Set up both agents if you can

Claude Code and OpenCode are equal partners, and either can do every step. We recommend OpenCode as the best coding agent for the cybersecurity work: you choose the model, and it can run free or entirely on your laptop ([all the reasons](set-up-opencode.md#why-opencode-is-our-pick-for-security-work)). [Set it up](set-up-opencode.md) and pass its fence tests before you use it in the lab.

## Optional extras

- **Cisco Packet Tracer** (free with a Cisco Networking Academy account) for typing IOS by hand: optional exam practice, never graded.
- **Cisco Modeling Labs Free** (x86 Windows only): real Cisco router images. Optional.
- **The Windows Active Directory track** in step 17 needs a 32 GB x86 laptop or a short-lived cloud lab ([the Windows track](windows-ad-track.md)). Optional.

---

[Back to the README](../README.md) · [The practice network](the-practice-network.md)
