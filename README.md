![PixelCipher-X](banner.svg)

# PIXELCIPHER-X · Secrets in Plain Sight

[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)](https://python.org) ![Pillow](https://img.shields.io/badge/Pillow-Image%20Processing-b8a0ff) ![Mode](https://img.shields.io/badge/Mode-LSB%20Steganography-8056ed)

> Image steganography using one least-significant bit in each RGB channel, a keyed XOR transformation, explicit binary payload headers, and SHA-256 verification on recovery.

## Features
- Interactive menu-based encode / decode workflow.
- UTF-8 message insertion into RGB image least significant bits.
- Capacity checks before writing.
- `STG1` outer header and `MSG1` internal structure with length fields.
- SHA-256 message checksum for **integrity/error detection**.
- Repeating-key XOR cipher for **educational demonstration only**.
- Detects requested JPEG output and saves PNG to avoid lossy corruption.

## Install
```bash
sudo apt update
sudo apt install -y python3 python3-venv
git clone https://github.com/2002ABHISHEK/pixelcipher-x.git
cd pixelcipher-x
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run
```bash
python3 pixelcipher.py
```
At the menu, enter `1` to encode or `2` to decode. Encoding asks for **source image**, **message**, **key**, and **output image**. Decoding asks for **stego image** and the **same key**.

### Example interaction
```text
1. Encode message into image
2. Decode message from image
3. Exit
Select an option: 1
Enter source image name: cover.png
Enter message to hide: Research demo
Enter secret key: demo-only-key
Enter output (stego) image name: stego.png
```
The file paths are relative to the directory where you launch Python.

## Payload design
`STG1` (4-byte outer marker) + ciphertext length (4 bytes) + XOR(`MSG1` + plaintext length + SHA-256(plaintext) + UTF-8 plaintext). Each embedded bit occupies the least significant bit of one RGB channel.

## Important security caveat
**Do not use this tool to secure confidential information.** Repeating-key XOR is trivially vulnerable to cryptanalysis, and SHA-256 here is **unkeyed**, so it does not provide cryptographic authentication. This is an educational steganography tool, not modern authenticated encryption. For a secure successor, use a vetted AEAD construction (e.g. AES-GCM) with proper key derivation, salts and nonces.

## Front interface
Open `index.html` for the browser-based terminal visualization. The functional program is the Python CLI.
