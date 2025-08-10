import base64
import json
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

# AES key (hex -> bytes)
aes_key_hex = ""
aes_key = bytes.fromhex(aes_key_hex)

log_entry = {}

# Decrypt the payload
def decrypt_payload(payload_b64: str, aes_key: bytes) -> dict:
    try:
        encrypted_data = base64.b64decode(payload_b64)
        iv = encrypted_data[:12] 
        ciphertext = encrypted_data[12:]
        aesgcm = AESGCM(aes_key)
        plaintext = aesgcm.decrypt(iv, ciphertext, None)
        return json.loads(plaintext.decode())
    except Exception as e:
        print(f"Decryption failed: {e}")
        return None

# Run decryption
decrypted_message = decrypt_payload(log_entry["payload"], aes_key)

# Display result
if decrypted_message:
    print(f"[{log_entry['timestamp']}] From: {log_entry['sender_name']} ({log_entry['sender_uuid']})")
    print(json.dumps(decrypted_message, indent=4))
else:
    print("Failed to decrypt the message.")
