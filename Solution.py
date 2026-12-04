# Lab 03 - SHA-256 and Four-Leaf Merkle Trees
# Colab ke liye - bas paste karo aur Run karo

import hashlib
from pathlib import Path

def H(b):
    return hashlib.sha256(b).hexdigest()

def merkle(leaves):
    # Leaves ke hash banao
    row = [H(x.encode()) for x in leaves]
    print("LEAF HASHES:")
    for i, h in enumerate(row):
        print(f"  H{i} = {h}")
    # Pair bana ke upar jao
    while len(row) > 1:
        if len(row) % 2:
            row.append(row[-1])
        row = [H(bytes.fromhex(row[i]) + bytes.fromhex(row[i+1])) for i in range(0, len(row), 2)]
        print(f"  NEXT LEVEL: {row}")
    return row[0]

# --- Step 1 & 2: Save and Hash ---
s = "Certificate: C-001"
Path("hash_sample.txt").write_text(s, encoding="utf-8")

original = H(s.encode())
changed = H((s + "!").encode())
changed_bits = (int(original, 16) ^ int(changed, 16)).bit_count()

print("TEXT:", repr(s), "SHA-256:", original)
print("ONE-CHAR CHANGE SHA-256:", changed)
print("DIFFERENT HASH BITS:", changed_bits, "out of 256")

# --- Step 4 & 5: Four-Leaf Merkle Tree ---
items = ['issue C-001', 'issue C-002', 'revoke C-001', 'issue C-003']
print("\nTRANSACTIONS:", items)
print("MERKLE LEAVES:", len(items))

root = merkle(items)
print("MERKLE ROOT:", root)

edited_items = items[:1] + ['issue C-999'] + items[2:]
root_after_edit = merkle(edited_items)
print("MERKLE ROOT AFTER EDIT:", root_after_edit)

print("COMPARE the saved file with: sha256sum hash_sample.txt")

assert original != changed
assert root != root_after_edit
print("PASS: input changes change hashes and Merkle commitments.")
