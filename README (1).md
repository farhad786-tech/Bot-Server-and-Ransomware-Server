# Ethical Hacking — Bot Server & Ransomware Lab

**Repository:** [Bot-Server-and-Ransomware-Server](https://github.com/farhad786-tech/Bot-Server-and-Ransomware-Server)

Offensive and defensive security exercises accompanying chapters 4, 5 and 6 of *Ethical Hacking: A Hands-on Introduction to Breaking In* by Daniel G. Graham. Covers stealth scanning, multi-client socket servers, and symmetric/asymmetric cryptography over sockets.

> ⚠️ **Educational use only.** This repository contains offensive security
> code written in an isolated VirtualBox host-only sandbox with no external
> network access. Running any of it against systems you do not own or have
> explicit written permission to test is illegal.

## Environment

All tasks were performed, verified and captured live in a VirtualBox host-only sandbox using an attacker / victim architecture:

- **Attacker** — Kali Linux (`192.168.56.105`)
- **Victim** — Ubuntu Server (`192.168.56.104`)

## Chapter 4: Network Tools & Botnets

### A Multiclient Bot Server

A bot server capable of managing multiple client connections concurrently, similar to a Command and Control (C2) server. Implemented using Python's socket and threading libraries, where a thread is mapped to each connection and the listening socket is never blocked.

![Bot server accepting a connection](bot_server.png)

### SYN Scans

A stealth engine built with Scapy using raw sockets. Flags are set to identify whether a destination port is tracking traffic without performing a full 3-way handshake, keeping the process undetected by basic application logging.

**Verification & Operation** — Kali runs the client script as root (`sudo`), targeting an active port (8080) on the Ubuntu server.

![SYN scan reporting port 8080 open](syn_scan.png)

### Detecting XMas Scans

A Scapy `sniff` rule that identifies TCP packets with the FIN, PSH, and URG flags set and flags them as an XMas scan.

**Verification & Operation** — A payload is sent across the wire from the Ubuntu server over a host-only adapter to confirm detection. The engine runs with root privileges on Kali.

![XMas scan packet detected alert](xmas_detection.png)

## Chapter 5: Ransomware & Key Exfiltration

### The Ransomware Server & Extended Client

An evaluation of symmetric file-locking techniques, split into two components:

1. **Client (`ransom_client.py`)** — uses a repeating stream cipher (XOR) to modify file blocks, rendering the target data unreadable.
2. **Key Authority Server (`ransom_server.py`)** — a remote listener that gathers and logs the key over an active TCP socket.

**Verification & Operation** — A test file (`victim_data.txt`) is placed on the target client; the client encrypts its bytes and sends the key payload to the server over port 9999.

![Client encrypting the target file](ransom_client.png)

![Server receiving the exfiltrated key](ransom_server.png)

### Unsolved Codes

Decoding the alphabetic shift cipher challenge at the end of Chapter 5 yields:

```text
The quick brown fox jumps over the lazy dog
```

## Chapter 6: Enterprise Grade Ransomware

### Add Encryption to Your Ransomware Server

In Chapter 5 the symmetric key was sent over the network in clear text, where it could be intercepted by packet-capture tools. The fix uses asymmetric cryptography:

- The server acts as a Key Generation Authority and generates a unique 2048-bit RSA keypair (public key *e*, private key *d*).
- During a handshake, the server sends its public key to the client in PEM format.
- The client encrypts its symmetric key with the server's public key using OAEP padding.
- The encrypted key is transmitted; only the server, holding the private key, can recover the symmetric key.

**Verification & Operation** — Each script runs on its own host-only adapter. The server completes the handshake on port 9991, delivers the public key, and successfully decrypts the payload with the private key to recover the raw symmetric secret.

![RSA key authority decrypting the key](secure_ransom_server.png)

## Summary

The lab combines networking and cryptography to reflect real-world scenarios: implementing a multithreaded server, decoding anomalous packet combinations, and applying asymmetric cryptographic payloads. It demonstrates the balance between attacking and defending mechanisms, validated end-to-end in a controlled sandbox.

---

## Repository Layout

| File | Purpose |
| --- | --- |
| `bot_server.py` | Threaded multi-client C2-style socket server (Ch. 4) |
| `syn_scan.py` | Scapy stealth SYN port scan (Ch. 4) |
| `detect_xmas.py` | Scapy sniffer flagging FIN/PSH/URG packets (Ch. 4) |
| `ransom_client.py` | XOR file encryption + key transmission (Ch. 5) |
| `ransom_server.py` | Listener logging the received key (Ch. 5) |
| `secure_ransom_server.py` | 2048-bit RSA key authority (Ch. 6) |
| `secure_ransom_client.py` | RSA-OAEP key wrapping (Ch. 6) |
| `*.png` | Live verification screenshots referenced above |

## Requirements

- Python 3.x
- [`scapy`](https://scapy.net/) — raw-packet crafting / sniffing (chapter 4; run with `sudo`)
- [`cryptography`](https://cryptography.io/) — RSA/OAEP (chapter 6)

```bash
pip install scapy cryptography
```
