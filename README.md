# C2 Trigger Simulation (Defensive Demo)

> Disclaimer <br />
> This project is created strictly for educational and defensive research purposes. <br />
> It does not encourage hacking, unauthorized access, or malicious activity. <br />
> All techniques demonstrated here are intended to help understand how real-world <br />
threat actors operate — in order to better detect, prevent, and defend against them. <br />

## 📌 Overview

This repository demonstrates a simplified command-and-control (C2) trigger mechanism commonly seen in real-world Remote Code Execution (RCE) scenarios.

The implementation is intentionally minimal and transparent, focusing on:

- polling-based trigger logic

- server-side execution control

- client-side agent behavior

- logging and auditability

No malicious payloads are executed.
The project serves as a defensive simulation and learning exercise.

## 🏛️ Background & Inspiration

This project is inspired by real-world threat actor techniques where public or semi-public platforms
(e.g. social media, code hosting services, simple HTTP endpoints) were abused as covert
command-and-control (C2) channels.

Similar techniques have been observed in multiple Advanced Persistent Threat (APT) campaigns,
including but not limited to:

**APT29 (Cozy Bear / Nobelium)**
Used public GitHub repositories and content as command distribution channels.

**APT28 (Fancy Bear)**
Leveraged Twitter posts and steganographic techniques to retrieve execution instructions.

**OceanLotus (APT32)**
Known for abusing social media platforms for low-noise C2 communication.

This project demonstrates how such channels could be abused, but more importantly, how they can be constrained, audited, and detected.

“This project demonstrates how simple web-accessible content can be abused as a command channel,
and how execution can be defensively constrained through strict validation and server-side control.”

## Architecture (MVP / Demo)

### Controller (Server)

* Runs a simple Python-based web server

* Decides whether execution is allowed (trigger logic)

* Receives and logs data from the agent

### Agent (Client / Target)

* Runs on the target machine

* Periodically polls the controller endpoint

* Executes logic only if the server-side trigger allows it

* Sends extracted data back to the controller

### The key design principle:

* The execution decision is never trusted to the agent.

### How It Works

* The agent script (agent_watcher.ps1) runs on the target machine.

* It continuously sends polling requests to the controller.

* The controller decides whether execution is allowed (e.g. based on time, state, or configuration).

__Once triggered:__
* the agent performs a predefined, harmless action
* extracted data is sent back to the controller

### The controller logs:
* timestamp
* received data

# 🚀 How to Run (Demo)
Start the Controller (Server)
``` python controller.py ```

Expected output:
Server started http://localhost:8080

The server can be easily modified or refreshed (e.g. via SSH or VM access), making it suitable for rapid demo iteration.

## Run the Agent

Place agent_watcher.ps1 on the client (target) machine

The agent can be executed manually or configured to run in the background

Execution will not occur unless the server explicitly allows it

## Output & Logging

After a successful trigger and execution, a log file will appear on the server:

__received.log__

Example contents:
```
Timestamp: 2026-01-04 21:31:44.113387 | Received Data: Trigger received from C2
Timestamp: 2026-01-04 21:31:59.904256 | Received Data: Trigger received from C2
```

This confirms that:

1. the agent successfully polled the controller

2. execution was server-authorized

3. data was extracted and received correctly

## Key Takeaways

Simple HTTP endpoints can act as C2-style trigger mechanisms

Server-side control is critical for constraining execution

Polling-based agents are easy to implement but also detectable

Logging and timestamps are essential for forensic visibility

## Final Notes

This repository is intentionally minimal:

no obfuscation

no persistence abuse

no destructive actions

The goal is understanding, not exploitation.

If you are interested in defensive security, threat modeling, or malware analysis,
this project provides a clean and approachable starting point.