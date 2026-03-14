 # W1seGuy XOR Decryptor 🚩

## Overview
This project is a Python-based solution for the **W1seGuy** room on TryHackMe. It demonstrates a **Known Plaintext Attack** against a server using a randomized, rotating XOR cipher.

## The Challenge
The target server provides a hex-encoded string encrypted with a 5-character XOR key. This key changes every session, making static decryption impossible.

## The Solution
By utilizing the properties of XOR math, this script derives the 5-character key by comparing the known flag header (`THM{`) and the known footer (`}`) against the encrypted bytes. 

**Logic:** $Plaintext \oplus Ciphertext = Key$

## Features
* **Socket Programming:** Connects directly to the remote server.
* **Automated Cryptanalysis:** Calculates the key in real-time.
* **Dynamic Decryption:** Handles randomized keys without manual intervention.

## How to Run
1. Ensure you have Python installed.
2. Update the `HOST` variable with the target IP.
3. Run the script: `py solve.py`
