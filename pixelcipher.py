#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PixelStego with Key
-------------------

A working image steganography tool that:
- Encodes a secret text message into an image using LSB
- Uses a key to encrypt/decrypt the message
- Can encode and decode via a simple menu

Dependencies:
    pip install pillow

"""

import os
import sys
import hashlib
from PIL import Image

# ======================================================
# BANNER
# ======================================================

def banner():
    print(r"""
==========================================================================================================================


  █████                                             ██████████                                  █████          █████ █████
░░███                                             ░░███░░░░░█                                 ░░███          ░░███ ░░███ 
 ░███  █████████████    ██████    ███████  ██████  ░███  █ ░  ████████    ██████   ██████   ███████   ██████  ░░███ ███  
 ░███ ░░███░░███░░███  ░░░░░███  ███░░███ ███░░███ ░██████   ░░███░░███  ███░░███ ███░░███ ███░░███  ███░░███  ░░█████   
 ░███  ░███ ░███ ░███   ███████ ░███ ░███░███████  ░███░░█    ░███ ░███ ░███ ░░░ ░███ ░███░███ ░███ ░███████    ███░███  
 ░███  ░███ ░███ ░███  ███░░███ ░███ ░███░███░░░   ░███ ░   █ ░███ ░███ ░███  ███░███ ░███░███ ░███ ░███░░░    ███ ░░███ 
 █████ █████░███ █████░░████████░░███████░░██████  ██████████ ████ █████░░██████ ░░██████ ░░████████░░██████  █████ █████
░░░░░ ░░░░░ ░░░ ░░░░░  ░░░░░░░░  ░░░░░███ ░░░░░░  ░░░░░░░░░░ ░░░░ ░░░░░  ░░░░░░   ░░░░░░   ░░░░░░░░  ░░░░░░  ░░░░░ ░░░░░ 
                                 ███ ░███                                                                                
                                ░░██████                                                                                 
                                 ░░░░░░    


                       ███████████████████████████████████████████████████████████
                       ███  ImageEncoderX - Image Steganography with Key       ███
                       ███  Hide and extract encrypted messages in images      ███
                       ███████████████████████████████████████████████████████████
=========================================================================================================================
    """)

# ======================================================
# XOR "ENCRYPTION" (SYMMETRIC WITH SAME KEY)
# ======================================================

def xor_encrypt(data: bytes, key: str) -> bytes:
    """
    XOR-based stream encryption/decryption.
    Same function is used for both encrypt and decrypt.
    NOTE: This is for demonstration, not strong cryptography.
    """
    key_bytes = key.encode('utf-8')
    if not key_bytes:
        raise ValueError("Key must not be empty!")

    out = bytearray()
    for i, b in enumerate(data):
        out.append(b ^ key_bytes[i % len(key_bytes)])
    return bytes(out)


# ======================================================
# BIT / BYTE HELPERS
# ======================================================

def bytes_to_bits(data: bytes):
    """
    Yield bits (0 or 1) from a bytes object.
    """
    for byte in data:
        for i in range(7, -1, -1):   # from MSB to LSB
            yield (byte >> i) & 1


def bits_to_bytes(bits):
    """
    Convert iterable of bits (0/1) into bytes.
    Extra bits that don't fill a full byte are discarded.
    """
    bits = list(bits)
    if not bits:
        return b""

    # Only full bytes
    length = len(bits) - (len(bits) % 8)
    bits = bits[:length]

    result = bytearray()
    for i in range(0, length, 8):
        byte = 0
        for bit in bits[i:i+8]:
            byte = (byte << 1) | bit
        result.append(byte)
    return bytes(result)


# ======================================================
# CORE STEGO ENCODE / DECODE
# ======================================================

def encode_message_into_image(image_path: str, out_path: str, message: str, key: str):
    """
    Encode the given message into the image with given key.
    Saves output to out_path.
    """
    if not os.path.isfile(image_path):
        raise FileNotFoundError(f"Source image not found: {image_path}")

    if not message:
        raise ValueError("Message is empty, nothing to encode.")

    if not key:
        raise ValueError("Key is empty, please provide a key.")

    # Open image
    img = Image.open(image_path)
    if img.mode != "RGB":
        img = img.convert("RGB")

    width, height = img.size
    num_pixels = width * height
    capacity_bits = num_pixels * 3  # 1 bit per color channel

    # ---------- Prepare data to hide ----------
    # Inner plaintext data:
    #   "MSG1" (4 bytes)
    #   plaintext length (4 bytes big-endian)
    #   sha256(plaintext) (32 bytes)
    #   plaintext bytes (UTF-8)
    plaintext_bytes = message.encode('utf-8')
    inner_magic = b"MSG1"
    plen = len(plaintext_bytes)
    plen_bytes = plen.to_bytes(4, 'big')
    phash = hashlib.sha256(plaintext_bytes).digest()

    inner_plain = inner_magic + plen_bytes + phash + plaintext_bytes

    # Encrypt inner_plain with key (XOR)
    cipher = xor_encrypt(inner_plain, key)

    # Outer header (NOT encrypted):
    #   "STG1"  (4 bytes)
    #   cipher_len (4 bytes big-endian)
    outer_magic = b"STG1"
    clen = len(cipher)
    clen_bytes = clen.to_bytes(4, 'big')

    full_payload = outer_magic + clen_bytes + cipher

    # Convert payload to bits
    bits = list(bytes_to_bits(full_payload))
    needed_bits = len(bits)

    if needed_bits > capacity_bits:
        raise ValueError(
            f"Message too large for this image.\n"
            f"Needed bits: {needed_bits}, Capacity bits: {capacity_bits}"
        )

    # ---------- Embed bits into image ----------
    pixels = list(img.getdata())
    new_pixels = []
    bit_index = 0
    total_bits = len(bits)

    for (r, g, b) in pixels:
        if bit_index < total_bits:
            r = (r & ~1) | bits[bit_index]
            bit_index += 1
        if bit_index < total_bits:
            g = (g & ~1) | bits[bit_index]
            bit_index += 1
        if bit_index < total_bits:
            b = (b & ~1) | bits[bit_index]
            bit_index += 1

        new_pixels.append((r, g, b))

    # Create and save stego image
    stego_img = Image.new("RGB", img.size)
    stego_img.putdata(new_pixels)

    # Determine format from extension
    ext = os.path.splitext(out_path)[1].lower()
    if ext in [".jpg", ".jpeg"]:
        # JPEG is lossy, not recommended for stego; force PNG instead
        print("[!] JPEG is lossy and may break hidden data. Saving as PNG instead.")
        out_path = out_path.rsplit(".", 1)[0] + ".png"
        stego_img.save(out_path, "PNG")
    else:
        stego_img.save(out_path)

    print(f"[+] Encoding complete. Stego image saved as: {out_path}")


def decode_message_from_image(image_path: str, key: str) -> str:
    """
    Decode hidden message from image using the provided key.
    Returns the plaintext message.
    """
    if not os.path.isfile(image_path):
        raise FileNotFoundError(f"Stego image not found: {image_path}")

    if not key:
        raise ValueError("Key is empty, please provide a key.")

    img = Image.open(image_path)
    if img.mode != "RGB":
        img = img.convert("RGB")

    pixels = list(img.getdata())

    # Extract all LSBs from the image
    extracted_bits = []
    for (r, g, b) in pixels:
        extracted_bits.append(r & 1)
        extracted_bits.append(g & 1)
        extracted_bits.append(b & 1)

    # Convert bits to bytes
    data_bytes = bits_to_bytes(extracted_bits)

    if len(data_bytes) < 8:
        raise ValueError("No hidden data found (too few bytes).")

    # Outer header: STG1 + cipher_len
    outer_magic = data_bytes[0:4]
    if outer_magic != b"STG1":
        raise ValueError("No valid stego header found. Maybe no data or wrong image.")

    clen = int.from_bytes(data_bytes[4:8], 'big')

    if len(data_bytes) < 8 + clen:
        raise ValueError("Encoded data seems incomplete or corrupted.")

    cipher = data_bytes[8:8+clen]

    # Decrypt inner data
    inner_plain = xor_encrypt(cipher, key)

    if len(inner_plain) < 4 + 4 + 32:
        raise ValueError("Decrypted data too short. Possibly wrong key or corrupted.")

    inner_magic = inner_plain[0:4]
    if inner_magic != b"MSG1":
        raise ValueError("Wrong key or corrupted data (inner magic mismatch).")

    plen = int.from_bytes(inner_plain[4:8], 'big')
    stored_hash = inner_plain[8:40]

    if len(inner_plain) < 40 + plen:
        raise ValueError("Decrypted data incomplete (length mismatch).")

    plaintext_bytes = inner_plain[40:40+plen]
    calc_hash = hashlib.sha256(plaintext_bytes).digest()

    if calc_hash != stored_hash:
        # Key is wrong OR data tampered.
        raise ValueError("Hash mismatch. Wrong key or data corrupted.")

    # Decode UTF-8 text
    try:
        message = plaintext_bytes.decode('utf-8')
    except UnicodeDecodeError:
        message = plaintext_bytes.decode('utf-8', errors='replace')

    return message


# ======================================================
# USER-FACING ENCODE / DECODE WRAPPERS
# ======================================================

def encode_cli():
    print("\n[+] ENCODE MODE")
    src = input("Enter source image name (with extension): ").strip()
    msg = input("Enter message to hide: ").strip()
    key = input("Enter secret key (for encryption): ").strip()
    out = input("Enter output (stego) image name (with extension): ").strip()

    if not out:
        print("[!] Invalid output file name.")
        return

    try:
        encode_message_into_image(src, out, msg, key)
    except Exception as e:
        print(f"[!] Encoding failed: {e}")


def decode_cli():
    print("\n[+] DECODE MODE")
    src = input("Enter stego image name (with extension): ").strip()
    key = input("Enter secret key (for decryption): ").strip()

    try:
        message = decode_message_from_image(src, key)
        print("\n[+] Decoded message:")
        print("--------------------------------------------------")
        print(message)
        print("--------------------------------------------------")
    except Exception as e:
        print(f"[!] Decoding failed: {e}")


# ======================================================
# MAIN MENU
# ======================================================

def main_menu():
    while True:
        banner()
        print(":: Main Menu ::")
        print("1. Encode message into image")
        print("2. Decode message from image")
        print("3. Exit")
        choice = input("\nSelect an option (1/2/3): ").strip()

        if choice == '1':
            encode_cli()
        elif choice == '2':
            decode_cli()
        elif choice == '3':
            print("\n[+] Exiting PixelStego. Stay stealthy.")
            sys.exit(0)
        else:
            print("\n[!] Invalid choice. Please enter 1, 2, or 3.")

        input("\nPress Enter to return to the menu...")


if __name__ == "__main__":
    main_menu()




