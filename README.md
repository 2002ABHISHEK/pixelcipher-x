<div align="center">

<img src="banner.svg" alt="IMAGEENCODEX — PixelVault" width="100%">

# IMAGEENCODEX — PixelVault

**Image steganography · Educational encode / decode**

[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Linux](https://img.shields.io/badge/Platform-Linux-101510?style=for-the-badge&logo=linux&logoColor=9AFF2D)](https://www.kernel.org/)
[![License](https://img.shields.io/badge/License-MIT-00B85A?style=for-the-badge)](LICENSE)
[![Interface](https://img.shields.io/badge/Interface-CLI-0D2015?style=for-the-badge&logo=gnometerminal&logoColor=9AFF2D)](#terminal-interface)

**Maintained by [Abhishek Jyant](https://github.com/2002ABHISHEK)**

[Overview](#overview) · [Capabilities](#capabilities) · [Architecture](#architecture) · [Quick start](#quick-start) · [Command reference](#command-reference) · [Examples](#worked-example) · [License](#license)

</div>

---

## Overview

ImageEncodeX PixelVault is an educational image steganography program for understanding how text can be embedded inside a lossless digital image using least-significant-bit (LSB) modification. The interactive CLI supports local encoding and decoding, a user-provided key and message recovery verification.

**This is a learning project, not a secure encryption product.** The existing implementation uses repeating-key XOR; it does not provide modern authenticated encryption. Use synthetic, non-sensitive messages.

| Project attribute | Detail |
|---|---|
| Language | Python |
| Image library | Pillow |
| Interface | Interactive terminal menu |
| Input | Local image and educational text message |
| Preferred output | PNG (lossless) |
| Key protection | Educational repeating-key XOR |
| Integrity check | SHA-256 of plaintext; not a keyed MAC |

## Capabilities

| Capability | Description |
|---|---|
| Local encoding | Embeds the program's message representation into RGB least-significant bits. |
| Local decoding | Attempts to recover a payload using the matching key. |
| Capacity check | Detects whether the image provides enough storage space for the payload. |
| Structured header | Uses binary markers and length information for recovery. |
| Error detection | A SHA-256 checksum helps detect corrupted or incorrectly decoded messages. |
| Linux menu | Choose encode, decode or exit without a graphical dependency. |

## Architecture

```mermaid
flowchart LR
  A[Local cover image] --> E[LSB embedding]
  B[Educational message] --> C[Message representation]
  D[Demo key] --> C
  C --> E
  E --> F[Lossless stego image]
  F --> G[Local decode with same key]
  G --> H[Checksum check and recovery]
```

The visual image and the educational message are handled locally. Re-encoding, resizing or lossy compression may change the embedded bits and prevent recovery.

## Quick start

**Requirements:** Python 3.9+, Git, Bash, and Pillow. A private repository requires authenticated GitHub access.

```bash
sudo apt update
sudo apt install -y git python3 python3-venv
git clone https://github.com/2002ABHISHEK/pixelcipher-x.git
cd pixelcipher-x
bash install.sh
bash run.sh
```

The installer creates a repository-local virtual environment and installs the Python dependencies. The launcher also initializes it if missing. Neither script uses sudo.

## Command reference

```bash
bash run.sh
```

| Menu option | Function |
|---|---|
| 1 | Encode an educational message into a local image. |
| 2 | Decode a previously produced local image. |
| 3 | Exit the application. |

## Worked example

1. Open the menu with `bash run.sh`.
2. Select **1 — Encode**.
3. Use the included [synthetic cover image](sample-cover.png) or your own non-sensitive PNG.
4. Supply an output filename, a harmless demonstration message and a demonstration key when requested.
5. Select **2 — Decode**, provide the generated PNG and the same key.
6. Verify that the decoded message equals your original example.

The test cover image is generated specifically for this project; it contains no private visual information.

## Terminal interface

![Original ImageEncodeX Linux terminal](imageencodex-terminal.webp)

The original terminal branding is preserved. PixelVault is the repository's presentation identity.

## Repository structure

| File | Purpose |
|---|---|
| `pixelcipher.py` | Original encode/decode implementation and terminal UI. |
| `install.sh` | Isolated Python dependency setup. |
| `run.sh` | Linux launcher. |
| `requirements.txt` | Pillow dependency constraint. |
| `sample-cover.png` | Synthetic local test image. |
| `imageencodex-terminal.webp` | Original Linux screenshot. |
| `index.html` | Static project documentation preview. |

## Security and limitations

- Repeating-key XOR is not modern secure encryption, and an unkeyed checksum is not cryptographic authentication.
- Lossy formats, resampling, color changes and recompression can damage embedded information.
- Do not use this implementation for sensitive, confidential or production data.
- Do not assume that embedded data is undetectable.

## Troubleshooting

| Symptom | What to check |
|---|---|
| Repository is not found | Confirm the URL and authenticated access to this private repository. |
| `python3: command not found` | Install Python 3 with your Linux distribution's package manager. |
| File not found | Check the filename, extension and working directory. Quote paths containing spaces. |
| Output is unexpected | Retry with the provided synthetic sample or a known local input. |

If Pillow is missing, run `bash install.sh` and verify the virtual environment. Use lossless PNG for a reproducible round trip.

## Development roadmap

- Add deterministic PNG round-trip and capacity tests.
- Improve error messages and input-path handling.
- Document evaluation of distortion and robust local recovery using synthetic images.

## Contribution guide

1. Fork or create a development branch if you have repository access.
2. Describe your change and the intended behavior.
3. Add small, deterministic local test fixtures and avoid real user data.
4. Test the relevant workflow and update the documentation before opening a pull request.

## Responsible use

Operate only with data and systems you are authorized to access. Keep sensitive information out of issue reports, screenshots, sample files and shared reports. The documented local utilities do not perform external network assessments.

## License

This repository contains the **MIT License** in [`LICENSE`](LICENSE). MIT applies to code and contributions for which the licensor holds rights; third-party materials retain their original notices and terms. See the attribution notes where applicable.

<div align="center">

**Built for reproducible learning, careful evidence handling and responsible research.**

[GitHub profile](https://github.com/2002ABHISHEK) · [CYBER//ARSENAL](https://github.com/2002ABHISHEK/cyber-arsenal)

</div>
