# lab/secrets: never committed

This folder holds the lab's generated secrets: Wazuh's passwords and agent enrolment token (`wazuh.env`), the NetBox API token, the lab bridge's signing key and anything else a step tells you to keep here. Everything in it except this file is git-ignored.

- Your agent may write a generated secret here and point configs at the file, but never prints a secret into the chat.
- If a secret from here ever reaches a commit, a screenshot or a chat, rotate it at once.
- These are practice-lab secrets. Never reuse a real password here, and never reuse these anywhere else.
