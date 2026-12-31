"""VPN tunnel confidentiality demo.

A simple symmetric stream cipher stands in for a real VPN's encryption.
FOR LEARNING ONLY: real VPNs use vetted ciphers such as AES-GCM or
ChaCha20-Poly1305, with proper key exchange and integrity protection.
"""
import hashlib
import secrets

NONCE_SIZE = 16


def keystream(key: bytes, nonce: bytes, length: int) -> bytes:
    """Generate pseudo-random bytes from the key, the nonce and a counter."""
    stream = bytearray()
    counter = 0
    while len(stream) < length:
        stream += hashlib.sha256(key + nonce + counter.to_bytes(8, "big")).digest()
        counter += 1
    return bytes(stream[:length])


def xor(data: bytes, stream: bytes) -> bytes:
    return bytes(a ^ b for a, b in zip(data, stream))


def encrypt(key: bytes, plaintext: bytes) -> bytes:
    """Sender side of the tunnel. A new nonce is used for every packet."""
    nonce = secrets.token_bytes(NONCE_SIZE)
    return nonce + xor(plaintext, keystream(key, nonce, len(plaintext)))


def decrypt(key: bytes, packet: bytes) -> bytes:
    """Receiver side of the tunnel."""
    nonce, ciphertext = packet[:NONCE_SIZE], packet[NONCE_SIZE:]
    return xor(ciphertext, keystream(key, nonce, len(ciphertext)))


def show(data: bytes) -> str:
    """Show bytes as readable text, with '.' for unprintable bytes."""
    return "".join(chr(b) if 32 <= b < 127 else "." for b in data)


def main() -> None:
    message = b"USER=doctor01; PASSWORD=Secret@123; RECORD=Patient 4521"
    shared_key = secrets.token_bytes(32)    # known only to both VPN endpoints
    attacker_key = secrets.token_bytes(32)  # the attacker can only guess

    print("=== Without VPN ===")
    print("Attacker captures :", show(message))

    packet = encrypt(shared_key, message)
    print("\n=== With VPN tunnel ===")
    print("Original message  :", show(message))
    print("Captured (hex)    :", packet.hex())
    print("Captured (text)   :", show(packet))

    print("\n=== Attacker tries a wrong key ===")
    wrong = decrypt(attacker_key, packet)
    print("Result            :", show(wrong))

    print("\n=== Receiver uses the shared key ===")
    received = decrypt(shared_key, packet)
    print("Result            :", show(received))

    assert received == message and wrong != message
    print("\nConclusion: the captured data is unreadable without the shared key.")


if __name__ == "__main__":
    main()
