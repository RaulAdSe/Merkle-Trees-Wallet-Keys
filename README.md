# 🌳 Merkle Trees + 🔐 Wallet Keys (Python)

**A comprehensive learning project for cryptographic fundamentals**

## 🎯 Overview

Build two powerful CLI tools while learning cryptography theory and practice:

- **`merkprove`**: Create Merkle trees, generate proofs, and verify them
- **`miniwallet`**: Generate secp256k1 keypairs, sign messages, and verify signatures (with Ethereum-style addresses)

**Key Concepts:** Cryptographic hashing, Merkle proofs, elliptic curves (secp256k1), ECDSA, address derivation (keccak)

## 📋 Requirements

- **Python 3.11+**
- **macOS/Linux/Windows**
- **Recommended:** `uv` for dependency management

## 🚀 Quick Start

### 1. Setup Environment
```bash
# Clone the repository
git clone https://github.com/RaulAdSe/Merkle-Trees-Wallet-Keys.git
cd Merkle-Trees-Wallet-Keys

# Create virtual environment
uv venv
source .venv/bin/activate

# Install dependencies
uv pip install cryptography coincurve click matplotlib numpy
```

### 2. Interactive Learning Tutorial
```bash
# Run the comprehensive Merkle tree tutorial
python3 main.py
```

**The tutorial includes:**
- 🏗️ **Step-by-step tree construction** (even/odd leaves)
- 🔐 **Proof generation and verification**
- 📊 **Efficiency visualizations** (node retrieval comparison)
- 🎯 **Real-world Bitcoin examples**
- 📚 **Mathematical foundations and security proofs**

### 3. CLI Tools

#### Merkle Tree Operations
```bash
# Build a Merkle tree
python3 -m src.crypto_tools.merkprove build "alice" "bob" "charlie"

# Generate a proof
python3 -m src.crypto_tools.merkprove prove "alice" --data "alice" --data "bob" --data "charlie"

# Verify a proof
python3 -m src.crypto_tools.merkprove verify [proof_data]

# Learn theory
python3 -m src.crypto_tools.merkprove theory
```

#### Wallet Operations (Coming Soon)
```bash
# Generate keypair
python3 -m src.crypto_tools.miniwallet keygen

# Sign message
python3 -m src.crypto_tools.miniwallet sign "Hello World" --key [private_key]

# Verify signature
python3 -m src.crypto_tools.miniwallet verify [signature] [message] [public_key]

# Derive Ethereum address
python3 -m src.crypto_tools.miniwallet address [public_key]
```

## 📊 What You'll Learn

### 🌳 Merkle Trees
- **Construction**: Build binary trees from transaction data
- **Proofs**: Generate O(log n) cryptographic proofs
- **Verification**: Mathematically verify inclusion without full data
- **Efficiency**: Understand why blockchain SPV works
- **Bitcoin**: Real-world applications in cryptocurrency

### 🔐 Cryptographic Wallets
- **Key Generation**: secp256k1 elliptic curve cryptography
- **Digital Signatures**: ECDSA signing and verification
- **Address Derivation**: Ethereum-style address generation
- **Security**: Best practices for key management

## 📈 Efficiency Demonstrations

The tutorial shows dramatic efficiency gains:

| Transactions | Traditional (All Nodes) | Merkle Proof (Log N) | Efficiency Gain |
|-------------|-------------------------|---------------------|----------------|
| 100         | 100 nodes              | 7 nodes             | 93.0%          |
| 1,000       | 1,000 nodes            | 10 nodes            | 99.0%          |
| 3,000       | 3,000 nodes            | 12 nodes            | 99.6%          |

**Why this matters:**
- 🔒 **Privacy**: Don't reveal unnecessary data
- ⚡ **Speed**: Download 99%+ less data
- 🛡️ **Security**: Cryptographic proof of inclusion
- 🚀 **Scalability**: Works with millions of transactions

## 🏗️ Project Structure

```
├── src/crypto_tools/
│   ├── merkprove.py          # Merkle tree implementation & CLI
│   └── miniwallet.py         # Wallet operations (coming soon)
├── main.py                   # Interactive tutorial
├── pyproject.toml           # Project configuration
├── requirements.txt         # Dependencies
└── README.md               # This file
```

## 🎓 Educational Features

- **Theory + Practice**: Learn concepts then implement them
- **Interactive Tutorial**: Run code, see results immediately
- **Visual Learning**: ASCII charts and matplotlib graphs
- **Real Examples**: Bitcoin block efficiency comparisons
- **Mathematical Proofs**: Understand the cryptographic foundations
- **Progressive Complexity**: Start simple, build up to advanced topics

## 🌟 What Makes This Special

1. **Hands-on Learning**: Write code, see immediate results
2. **Visual Understanding**: Charts show efficiency gains clearly
3. **Real-world Applications**: Bitcoin SPV, Ethereum light clients
4. **Complete Implementation**: From basic hashing to full proofs
5. **Best Practices**: Production-ready code structure

## 🔮 Next Steps

- [ ] Complete `miniwallet` implementation
- [ ] Add comprehensive tests
- [ ] Zero-knowledge proof extensions
- [ ] Blockchain integration examples
- [ ] Performance benchmarking

## 📚 Additional Resources

- **Bitcoin Whitepaper**: Understanding SPV
- **Ethereum Yellow Paper**: Address derivation
- **RFC 6979**: Deterministic ECDSA
- **NIST Standards**: Cryptographic best practices

---

**Start your cryptography journey today!** 🚀

```bash
python3 main.py
```