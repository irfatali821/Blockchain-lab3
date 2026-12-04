# Lab 03 - SHA-256 and Four-Leaf Merkle Trees

## What this lab does
This lab shows how SHA-256 creates a fixed 256-bit digest for any input,
and how a Merkle tree combines 4 leaf hashes into one root commitment.
If any leaf changes, the root also changes.

## Files
- `solution.py` / `Lab_03.ipynb` - Main code
- `hash_sample.txt` - Saved text: Certificate: C-001
- `lab03.db` - SQLite database with results table
- `lab03_results.csv` - Same results in CSV format
- `output.png` - Colab output screenshot

## How to run
1. Open `Lab_03.ipynb` in Google Colab
2. Run the first cell - It prints SHA-256, changed bits and Merkle Root
3. Run the second cell - It creates `lab03.db` and `lab03_results.csv` and downloads them
4. Verify with Linux command: `sha256sum hash_sample.txt`

## Expected Output
- TEXT: 'Certificate: C-001'
- DIFFERENT HASH BITS: 132 out of 256
- MERKLE LEAVES: 4
- MERKLE ROOT: de30aa76ab200d1c7ecfe8f7daae63dae940cf4ad6562691054349d8e23d3b2f
- MERKLE ROOT AFTER EDIT: 6b4ac8a7a5d6fe69decdff429582dd9fd242f014ba4ea2f6551ad2ff1515fe3d
- PASS: input changes change hashes and Merkle commitments.

## Key Concepts
- SHA-256 is a hash, not encryption. No decryption key exists.
- Hash only commits to bytes, it does not authenticate issuer.
- One extra newline adds one byte and changes the whole digest.
- Merkle Root = H(H01 + H23), where H01 = H(H0+H1), H23 = H(H2+H3)
- Avalanche effect: 1 char change changes ~132/256 bits.

## Viva Answers
Q1. Digest is not encryption because there is no key to decrypt it.
Q2. Block hash does not authenticate issuer, signature/key is needed.
Q3. Extra newline changes file bytes, so SHA-256 changes completely.
