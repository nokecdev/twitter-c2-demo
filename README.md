## Background & Inspiration

This project is inspired by real-world threat actor techniques where
public platforms (such as social media or code hosting services) were
abused as covert command-and-control (C2) channels.

Similar techniques have been observed in multiple Advanced Persistent
Threat (APT) campaigns, including but not limited to:

- APT29 (Cozy Bear / Nobelium), which leveraged public GitHub content
  as a command distribution mechanism.
- APT28 (Fancy Bear), which used Twitter posts and steganographic
  techniques to retrieve commands.
- OceanLotus (APT32), known to abuse social media platforms for
  low-noise C2 communication.

This project is a **defensive simulation**, demonstrating how such
channels can be detected, constrained, and audited.
No malicious payloads are executed.


„This project demonstrates how social media content can be abused as a command channel, and how to defensively constrain execution through strict validation and sandboxing.”

