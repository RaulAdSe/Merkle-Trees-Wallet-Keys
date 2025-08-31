1) Merkle Trees + Wallet Keys (Python)
Overview

Build two small CLI tools:

merkprove: create Merkle trees, generate proofs, and verify them.

miniwallet: generate secp256k1 keypairs, sign messages, and verify signatures (optionally derive Ethereum-style addresses).

Concepts: cryptographic hashing, Merkle proofs, elliptic curves (secp256k1), ECDSA, address derivation (keccak).

Requirements

Python 3.11+

macOS/Linux/Windows

Recommended: uv or pip for deps

Install

## Quick Start

### Using the Interactive Notebook
```bash
# Install Jupyter (optional)
pip install jupyter

# Run the comprehensive tutorial
jupyter notebook merkle_trees_tutorial.ipynb
```

### Using the CLI Tool
```bash
# Activate virtual environment
source .venv/bin/activate

# Build a Merkle tree
python3 -m src.crypto_tools.merkprove build "alice" "bob" "charlie"

# Generate a proof
python3 -m src.crypto_tools.merkprove prove "alice" --data "alice" --data "bob" --data "charlie"

# View theory
python3 -m src.crypto_tools.merkprove theory
```