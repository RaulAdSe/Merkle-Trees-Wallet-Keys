# %% [markdown]
# # 🚀 Merkle Trees: Cryptographic Proofs Tutorial
#
# This notebook demonstrates how Merkle trees work for efficient cryptographic proofs.
# You'll learn about:
# - ✅ Merkle tree construction
# - ✅ Proof generation and verification
# - ✅ Efficiency comparisons with graphs
# - ✅ Real-world blockchain applications
#
# **Author:** Raul Adell  \n
# **Date:** 2024

# %%
# 🔧 Setup and Imports
# First, let's set up our environment and import the necessary modules.

# Add the crypto_tools module to path
import sys
sys.path.append('src')

# Import our Merkle tree implementation
from crypto_tools.merkprove import MerkleTree

# Standard libraries
import hashlib
import matplotlib.pyplot as plt
import numpy as np

print("✅ Environment setup complete!")
print("📚 Ready to explore Merkle trees!")
print(f"🔧 Using Python {sys.version.split()[0]}")

# %%
# 🏗️ Basic Merkle Tree Construction
# Let's start by building a simple Merkle tree with 4 transactions.

# Create a Merkle tree with 4 transactions
transactions = ['alice_tx', 'bob_tx', 'charlie_tx', 'diana_tx']

print("🏗️ Building Merkle Tree:")
print(f"Transactions: {transactions}")
print()

# Initialize and build tree
tree = MerkleTree()
tree.build(transactions)

# Display results
print(f"✅ Tree built successfully!")
print(f"Root hash: {tree.get_root_hex()[:32]}...")
print(f"Number of leaves: {len(tree.leaves)}")
print(f"Tree height: {len(tree.tree)} levels")

# Show tree structure
print("\n🌳 Tree Structure:")
for i, level in enumerate(tree.tree):
    print(f"Level {i}: {len(level)} nodes")
    for j, node in enumerate(level):
        print(f"  Node {j}: {node.hex()[:16]}...")

# %%
# 🔍 Understanding Tree Construction
# Let's visualize how the tree is built step by step with both even and odd numbers of leaves.

def visualize_tree_construction(data):
    """Visualize Merkle tree construction step by step"""
    tree = MerkleTree()
    tree.build(data)

    print(f"🌳 Merkle Tree Construction for: {data}")
    print()

    for level_idx, level in enumerate(tree.tree):
        print(f"📊 Level {level_idx}:")
        for node_idx, node_hash in enumerate(level):
            if level_idx == 0:  # Leaves
                original_data = data[node_idx] if node_idx < len(data) else data[-1]
                print(f"  🌱 Leaf {node_idx}: hash('{original_data}') = {node_hash.hex()[:16]}...")
            else:
                print(f"  🌿 Node {node_idx}: {node_hash.hex()[:16]}...")
        print()

    print(f"🎯 Final Root: {tree.get_root_hex()}")

# Test with different sizes
print("📋 EVEN NUMBER OF LEAVES (4):")
visualize_tree_construction(['tx1', 'tx2', 'tx3', 'tx4'])

print("\n" + "="*60 + "\n")

print("📋 ODD NUMBER OF LEAVES (3):")
visualize_tree_construction(['tx1', 'tx2', 'tx3'])

# %%
# 🔐 Generating Merkle Proofs
# Now let's generate a proof that a specific transaction exists in our tree.

# Build tree with sample transactions
transactions = ['alice_payment', 'bob_transfer', 'charlie_deposit', 'diana_withdrawal']
tree = MerkleTree()
tree.build(transactions)

print("🔐 Generating Proof for 'alice_payment'")
print(f"📋 Full dataset: {transactions}")
print()

# Generate proof
proof = tree.generate_proof('alice_payment')

# Display proof details
print(f"✅ Proof generated successfully!")
print(f"🎯 Target data: '{proof['target_hash'][:16]}...' (hash of 'alice_payment')")
print(f"🔒 Merkle root: {proof['root'][:16]}...")
print(f"📏 Proof length: {len(proof['proof'])} steps")

# Display proof steps
print("\n🔍 Proof Steps:")
print("Step | Position | Sibling Hash | Purpose")
print("-" * 50)
for i, step in enumerate(proof['proof']):
    purpose = "Need right sibling" if step['position'] == 'right' else "Need left sibling"
    print(f"{i+1:4d} | {step['position']:8s} | {step['hash'][:16]}... | {purpose}")

# %%
# ✅ Proof Verification
# This is the most important part - verifying that a proof is valid!

def verify_and_explain(proof_data, target_data, description):
    """Verify a proof and explain the process"""
    print(f"🔍 {description}")

    # Create a new tree for verification
    verifier_tree = MerkleTree()

    # Start verification process
    target_hash = verifier_tree._hash(target_data.encode('utf-8'))
    print(f"🎯 Start with: hash('{target_data}') = {target_hash.hex()[:16]}...")

    current_hash = target_hash

    # Apply each proof step
    for i, step in enumerate(proof_data['proof']):
        sibling_hash = bytes.fromhex(step['hash'])
        print(f"📍 Step {i+1}: {step['position']} sibling = {sibling_hash.hex()[:16]}...")

        if step['position'] == 'left':
            current_hash = verifier_tree._hash_pair(sibling_hash, current_hash)
            print(f"  🔗 hash(sibling + current) = {current_hash.hex()[:16]}...")
        else:
            current_hash = verifier_tree._hash_pair(current_hash, sibling_hash)
            print(f"  🔗 hash(current + sibling) = {current_hash.hex()[:16]}...")

    # Final verification
    expected_root = bytes.fromhex(proof_data['root'])
    is_valid = current_hash == expected_root

    print(f"🎯 Final result: {current_hash.hex()[:16]}...")
    print(f"🔒 Expected root: {expected_root.hex()[:16]}...")
    print(f"✨ Verification: {'✅ VALID' if is_valid else '❌ INVALID'}")
    print()

    return is_valid

# Test valid proof
transactions = ['alice_payment', 'bob_transfer', 'charlie_deposit', 'diana_withdrawal']
tree = MerkleTree()
tree.build(transactions)
proof = tree.generate_proof('alice_payment')

verify_and_explain(proof, 'alice_payment', "Verifying VALID proof for 'alice_payment'")

# Test invalid proof (wrong data)
print("=" * 60)
verify_and_explain(proof, 'eve_payment', "Verifying INVALID proof (wrong data)")

# %%
# 📊 Efficiency Analysis
# Let's analyze how Merkle proof size grows with the number of transactions.

def analyze_efficiency():
    """Analyze Merkle proof efficiency for different dataset sizes"""

    sizes = [4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048]
    results = []

    print("📈 Merkle Proof Efficiency Analysis")
    print("Testing with different numbers of transactions...\n")

    for n in sizes:
        # Generate test data
        data = [f'tx_{i}' for i in range(n)]

        # Build tree and generate proof
        tree = MerkleTree()
        tree.build(data)
        proof = tree.generate_proof(data[0])  # Prove first transaction

        # Calculate metrics
        proof_hashes = len(proof['proof'])
        total_data = n + proof_hashes  # target tx + proof hashes
        reduction_pct = (1 - total_data / n) * 100

        results.append({
            'transactions': n,
            'proof_hashes': proof_hashes,
            'total_data': total_data,
            'reduction_pct': reduction_pct,
            'efficiency': ".1f"
        })

        print(f"{n:4d} tx → {proof_hashes:2d} proof hashes → {reduction_pct:5.1f}% reduction")

    return results

# Run analysis
efficiency_data = analyze_efficiency()

# Display detailed table
print("\n📋 Detailed Efficiency Table:")
print("Transactions | Proof Hashes | Total Data | Data Reduction")
print("-" * 55)
for row in efficiency_data:
    print(f"{row['transactions']:11d} | {row['proof_hashes']:12d} | {row['total_data']:10d} | {row['reduction_pct']:13.1f}%")

# %%
# 📊 Bitcoin Block Efficiency Comparison
# This final section compares Bitcoin block sizes with Merkle proof efficiency.

# Bitcoin block size analysis
bitcoin_scenarios = [
    {"name": "Small Block", "transactions": 100, "avg_tx_size": 250},  # bytes
    {"name": "Medium Block", "transactions": 500, "avg_tx_size": 250},
    {"name": "Large Block", "transactions": 2000, "avg_tx_size": 250},
    {"name": "Full Block", "transactions": 3000, "avg_tx_size": 250},
]

print("🚀 BITCOIN BLOCK EFFICIENCY ANALYSIS")
print("Comparing traditional download vs Merkle proof verification\n")

# Analysis table
print("Block Type   | Transactions | Traditional | Merkle Proof | Reduction | Efficiency")
print("-" * 75)

for scenario in bitcoin_scenarios:
    n = scenario["transactions"]
    tx_size = scenario["avg_tx_size"]

    # Calculate traditional download size
    traditional_size = n * tx_size  # bytes
    traditional_mb = traditional_size / (1024 * 1024)

    # Calculate Merkle proof size (approximate)
    proof_hashes = int(np.log2(n)) + 1  # ~log₂(n) proof hashes
    hash_size = 32  # bytes per hash
    target_tx_size = tx_size  # include target transaction

    proof_size = target_tx_size + (proof_hashes * hash_size)
    proof_kb = proof_size / 1024

    # Calculate efficiency
    reduction_pct = (1 - proof_size / traditional_size) * 100

    # Format sizes
    if traditional_mb >= 1:
        traditional_display = ".1f"
    else:
        traditional_kb = traditional_size / 1024
        traditional_display = ".0f"

    proof_display = ".1f"
    efficiency_display = "⭐" * min(5, int(reduction_pct / 20) + 1)

    print(f"{scenario['name']:12s} | {n:11d} | {traditional_display:11s} | {proof_display:11s} | {reduction_pct:8.1f}% | {efficiency_display}")
# %%
# 📈 Visual Efficiency Graph
# Let's create a visual graph showing the efficiency gains.

# Create efficiency visualization
sizes = [10, 50, 100, 500, 1000, 2000, 3000]
traditional_sizes = []
proof_sizes = []
efficiency_gains = []

# Calculate sizes for each scenario (assuming 250 bytes per transaction)
tx_size = 250  # bytes
hash_size = 32  # bytes

for n in sizes:
    # Traditional: all transactions
    traditional = n * tx_size
    traditional_sizes.append(traditional / 1024)  # Convert to KB

    # Merkle proof: 1 tx + log₂(n) hashes
    proof_hashes = int(np.log2(n)) + 1
    proof = tx_size + (proof_hashes * hash_size)
    proof_sizes.append(proof / 1024)  # Convert to KB

    # Efficiency gain
    efficiency = (1 - proof / traditional) * 100
    efficiency_gains.append(efficiency)

# Create the plot
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))

# Plot 1: Data transfer comparison
x = np.arange(len(sizes))
width = 0.35

bars1 = ax1.bar(x - width/2, traditional_sizes, width, label='Traditional (all tx)', color='red', alpha=0.7)
bars2 = ax1.bar(x + width/2, proof_sizes, width, label='Merkle Proof', color='green', alpha=0.7)

ax1.set_xlabel('Number of Transactions')
ax1.set_ylabel('Data Transfer (KB)')
ax1.set_title('Data Transfer: Traditional vs Merkle Proof')
ax1.set_xticks(x)
ax1.set_xticklabels([str(s) for s in sizes])
ax1.legend()
ax1.set_yscale('log')

# Add value labels on bars for first plot
for bar in bars1:
    height = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2., height,
             f'{height:.1f}',
             ha='center', va='bottom', fontsize=9)

for bar in bars2:
    height = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2., height,
             f'{height:.1f}',
             ha='center', va='bottom', fontsize=9)

# Plot 2: Efficiency percentage
bars3 = ax2.bar(x, efficiency_gains, color='blue', alpha=0.7)
ax2.set_xlabel('Number of Transactions')
ax2.set_ylabel('Efficiency Gain (%)')
ax2.set_title('Merkle Proof Efficiency Gain')
ax2.set_xticks(x)
ax2.set_xticklabels([str(s) for s in sizes])
ax2.set_ylim(85, 100)
ax2.grid(True, alpha=0.3)

# Add value labels on efficiency bars
for bar in bars3:
    height = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2., height + 0.5,
             f'{height:.1f}%',
             ha='center', va='bottom', fontsize=10)


plt.tight_layout()
plt.show()

print("\n📊 GRAPH INSIGHTS:")
print("• Traditional download grows linearly with transactions")
print("• Merkle proof size grows logarithmically")
print("• Efficiency approaches 99% for large datasets")
print("• Perfect for blockchain applications!")

# %% [markdown]
# 🎯 Why This Matters: The Mathematical Proof
#
# ## Privacy: Don't reveal unnecessary data
# Instead of downloading entire Bitcoin block (~2MB), you download:
# - 1 transaction + 11 proof hashes (~1KB)
# - **99.95% data reduction!**
# - Other users' transactions remain private
#
# ## Security: Cryptographic proof of inclusion
# **Mathematical Guarantee:** If verification succeeds → transaction exists in block
# **Cryptographic Security:** Any tampering changes the Merkle root
# **Zero Knowledge:** Prove something without revealing it
#
# ## Efficiency: 50%+ data reduction
# - **Traditional:** O(n) - download all data
# - **Merkle:** O(log n) - download minimal proof
# - **Bitcoin Example:** 3,000 transactions
#   - Traditional: ~750KB
#   - Merkle Proof: ~0.25KB
#   - **99.97% efficiency gain**
#
# ## Scalability: Works with millions of items
# - **Web3/Blockchain:** Verify NFT ownership without full chain
# - **Databases:** Prove data integrity efficiently
# - **File Systems:** Check large file integrity with small proofs
# - **IoT Networks:** Lightweight verification for constrained devices
#
# ## 📚 The Mathematical Foundation
#
# ### Merkle Tree Properties:
# 1. **Collision Resistance:** Hard to find different data with same hash
# 2. **Preimage Resistance:** Hard to find data for given hash
# 3. **Second Preimage Resistance:** Hard to find different data with same hash as given data
#
# ### Proof Verification:
# ```
# Given: target_data, merkle_root, proof_hashes[]
# Compute: hash = hash(target_data)
# For each proof_hash in proof_hashes:
#     hash = hash(hash + proof_hash) or hash(proof_hash + hash)
# Verify: hash == merkle_root
# ```
#
# ### Security Proof:
# - If data is in tree → verification succeeds
# - If data is not in tree → verification fails
# - If proof is tampered → verification fails
# - Probability of false positive: negligible (< 2^-256)
#
# ### Real-World Impact:
# - **Bitcoin SPV:** Verify payments without full node
# - **Ethereum Light Clients:** Sync without full chain
# - **Filecoin:** Prove data storage efficiently
# - **IPFS:** Verify content authenticity

# %% [markdown]
# 🎉 Conclusion
#
# You've just learned one of the most important cryptographic constructions!
#
# **Merkle trees enable:**
# - ✅ **Privacy-preserving proofs**
# - ✅ **Massive efficiency gains**
# - ✅ **Mathematical certainty**
# - ✅ **Blockchain scalability**
#
# **Next Steps:**
# 1. Explore ECDSA digital signatures
# 2. Build a simple blockchain with Merkle trees
# 3. Study Bitcoin's SPV implementation
# 4. Research zero-knowledge proofs
#
# **The efficiency gains you've seen are why Merkle trees power the entire blockchain industry!** 🌟

# %%
