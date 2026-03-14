import socket
from itertools import cycle

# Target machine details
HOST = '10.10.x.x'  # REPLACE THIS with your current TryHackMe IP
PORT = 1337

def solve():
    try:
        # 1. Establish a network connection to the server
        print(f"[*] Connecting to {HOST}:{PORT}...")
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(5)
        s.connect((HOST, PORT))
        
        # 2. Receive the encrypted hex string from the server
        data = s.recv(2048).decode().strip()
        print(f"[*] Data Received: {data}")
        
        # Extract the hex part from the text
        hex_encoded = data.split(': ')[1].strip()
        cipher_bytes = bytes.fromhex(hex_encoded)
        
        # 3. Known Plaintext Attack (KPA) logic
        # We know the flag starts with 'THM{' and ends with '}'
        # By XORing the ciphertext with the known plaintext, we reveal the key
        key_chars = []
        for i in range(4):
            key_chars.append(chr(cipher_bytes[i] ^ ord("THM{"[i])))
        
        # Get the 5th character of the key using the last byte of the flag '}'
        key_chars.append(chr(cipher_bytes[-1] ^ ord("}")))
        key = "".join(key_chars)
        
        print(f"[!] Mathematically Derived Key: {key}")
        
        # 4. Decrypt the full message using the derived key
        decrypted = "".join(chr(c ^ ord(k)) for c, k in zip(cipher_bytes, cycle(key)))
        print(f"\n[+] Decrypted Flag 1: {decrypted.split('flag 1: ')[1]}")
        
        # 5. Send the key back to the server to get Flag 2
        print("[*] Sending key to retrieve Flag 2...")
        s.sendall((key + "\n").encode())
        response = s.recv(1024).decode()
        print(f"[+] Server Response: {response.strip()}")
        
        s.close()
        
    except Exception as e:
        print(f"[!] Error: {e}")
        print("Make sure your TryHackMe machine is active and the IP is correct!")

if __name__ == "__main__":
    solve()