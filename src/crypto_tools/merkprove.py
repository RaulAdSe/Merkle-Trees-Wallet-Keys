#!/usr/bin/env python3
"""Merkle Tree Proof Generator and Verifier.

This CLI tool allows you to:
- Create Merkle trees from data
- Generate inclusion/exclusion proofs
- Verify proofs against tree roots
"""

import hashlib
import json
import sys
from typing import List, Optional, Dict, Any
import click
from rich.console import Console
from rich.table import Table

console = Console()


class MerkleTree:
    """A simple Merkle tree implementation using SHA-256."""

    def __init__(self, hash_func: str = "sha256"):
        """Initialize an empty Merkle tree.

        Args:
            hash_func: Hash function to use ('sha256' or 'sha3_256')
        """
        self.hash_func = hash_func
        self.leaves: List[bytes] = []
        self.tree: List[List[bytes]] = []
        self.root: Optional[bytes] = None

    def _hash(self, data: bytes) -> bytes:
        """Hash data using the configured hash function."""
        if self.hash_func == "sha256":
            return hashlib.sha256(data).digest()
        elif self.hash_func == "sha3_256":
            return hashlib.sha3_256(data).digest()
        else:
            raise ValueError(f"Unsupported hash function: {self.hash_func}")

    def _hash_pair(self, left: bytes, right: bytes) -> bytes:
        """Hash a pair of nodes."""
        return self._hash(left + right)

    def build(self, data: List[str]) -> None:
        """Build Merkle tree from a list of strings."""
        if not data:
            raise ValueError("Cannot build tree from empty data")

        # Convert strings to bytes and hash them (leaves)
        self.leaves = [self._hash(item.encode('utf-8')) for item in data]

        # Build the tree level by level
        current_level = self.leaves.copy()
        self.tree = [current_level.copy()]

        while len(current_level) > 1:
            next_level = []
            for i in range(0, len(current_level), 2):
                left = current_level[i]
                right = current_level[i + 1] if i + 1 < len(current_level) else left
                next_level.append(self._hash_pair(left, right))
            current_level = next_level
            self.tree.append(current_level)

        self.root = current_level[0] if current_level else None

    def get_root_hex(self) -> str:
        """Get the root hash as a hex string."""
        return self.root.hex() if self.root else ""

    def generate_proof(self, target_data: str) -> Dict[str, Any]:
        """Generate a Merkle proof for the given data.

        Args:
            target_data: The data to generate proof for

        Returns:
            Dictionary containing proof data
        """
        if not self.root:
            raise ValueError("Tree not built yet")

        target_hash = self._hash(target_data.encode('utf-8'))

        # Find the leaf index
        try:
            leaf_index = self.leaves.index(target_hash)
        except ValueError:
            return {"found": False, "proof": []}

        proof = []
        current_index = leaf_index

        # Build proof from bottom up
        for level in self.tree[:-1]:  # Don't include root level
            if current_index % 2 == 0:
                # Left sibling
                if current_index + 1 < len(level):
                    proof.append({
                        "position": "right",
                        "hash": level[current_index + 1].hex()
                    })
            else:
                # Right sibling
                proof.append({
                    "position": "left",
                    "hash": level[current_index - 1].hex()
                })
            current_index //= 2

        return {
            "found": True,
            "target_hash": target_hash.hex(),
            "root": self.get_root_hex(),
            "proof": proof
        }

    def verify_proof(self, proof_data: Dict[str, Any], target_data: str) -> bool:
        """Verify a Merkle proof.

        Args:
            proof_data: Proof dictionary from generate_proof
            target_data: The original data

        Returns:
            True if proof is valid
        """
        if not proof_data.get("found", False):
            return False

        target_hash = self._hash(target_data.encode('utf-8'))
        current_hash = target_hash

        # Apply proof hashes
        for proof_item in proof_data["proof"]:
            if proof_item["position"] == "left":
                sibling_hash = bytes.fromhex(proof_item["hash"])
                current_hash = self._hash_pair(sibling_hash, current_hash)
            else:
                sibling_hash = bytes.fromhex(proof_item["hash"])
                current_hash = self._hash_pair(current_hash, sibling_hash)

        return current_hash.hex() == proof_data["root"]


@click.group()
def cli():
    """Merkle Tree Proof Generator and Verifier."""
    pass


@cli.command()
@click.argument('data', nargs=-1, required=True)
@click.option('--hash-func', default='sha256', type=click.Choice(['sha256', 'sha3_256']),
              help='Hash function to use')
@click.option('--output', '-o', type=click.Path(), help='Save tree to JSON file')
def build(data, hash_func, output):
    """Build a Merkle tree from the provided data."""
    if not data:
        console.print("[red]Error: No data provided[/red]")
        sys.exit(1)

    try:
        tree = MerkleTree(hash_func=hash_func)
        tree.build(list(data))

        console.print(f"[green]✓[/green] Merkle tree built successfully!")
        console.print(f"Root hash: [bold cyan]{tree.get_root_hex()}[/bold cyan]")
        console.print(f"Number of leaves: {len(tree.leaves)}")
        console.print(f"Tree height: {len(tree.tree)} levels")

        if output:
            tree_data = {
                "hash_function": hash_func,
                "root": tree.get_root_hex(),
                "leaves": [leaf.hex() for leaf in tree.leaves],
                "height": len(tree.tree)
            }
            with open(output, 'w') as f:
                json.dump(tree_data, f, indent=2)
            console.print(f"[green]✓[/green] Tree saved to {output}")

    except Exception as e:
        console.print(f"[red]Error building tree:[/red] {e}")
        sys.exit(1)


@cli.command()
@click.argument('target_data')
@click.option('--tree-file', '-t', type=click.Path(exists=True),
              help='Load tree from JSON file')
@click.option('--hash-func', default='sha256', type=click.Choice(['sha256', 'sha3_256']),
              help='Hash function to use')
@click.option('--data', multiple=True, help='Build tree from this data instead of file')
def prove(target_data, tree_file, hash_func, data):
    """Generate a Merkle proof for the given data."""
    try:
        tree = MerkleTree(hash_func=hash_func)

        if tree_file:
            # Load tree from file
            with open(tree_file, 'r') as f:
                tree_data = json.load(f)
            # Rebuild tree from leaves
            leaves_data = [bytes.fromhex(h) for h in tree_data["leaves"]]
            # Convert back to strings (this is a limitation - we lose original data)
            string_data = [h.hex() for h in leaves_data]
            tree.build(string_data)
            console.print(f"[green]✓[/green] Tree loaded from {tree_file}")
        elif data:
            tree.build(list(data))
        else:
            console.print("[red]Error: Must provide either --tree-file or --data[/red]")
            sys.exit(1)

        proof = tree.generate_proof(target_data)

        if proof["found"]:
            console.print(f"[green]✓[/green] Proof generated for: [bold]{target_data}[/bold]")
            console.print(f"Target hash: {proof['target_hash']}")
            console.print(f"Root hash: {proof['root']}")
            console.print(f"Proof length: {len(proof['proof'])} steps")

            # Display proof steps in a table
            if proof["proof"]:
                table = Table("Step", "Position", "Hash")
                for i, step in enumerate(proof["proof"]):
                    table.add_row(str(i+1), step["position"], step["hash"][:16] + "...")
                console.print("\nProof steps:")
                console.print(table)
        else:
            console.print(f"[yellow]⚠[/yellow] Data '{target_data}' not found in tree")

    except Exception as e:
        console.print(f"[red]Error generating proof:[/red] {e}")
        sys.exit(1)


@cli.command()
@click.argument('proof_file', type=click.Path(exists=True))
@click.argument('target_data')
@click.option('--hash-func', default='sha256', type=click.Choice(['sha256', 'sha3_256']),
              help='Hash function to use')
def verify(proof_file, target_data, hash_func):
    """Verify a Merkle proof from a JSON file."""
    try:
        with open(proof_file, 'r') as f:
            proof_data = json.load(f)

        tree = MerkleTree(hash_func=hash_func)
        is_valid = tree.verify_proof(proof_data, target_data)

        if is_valid:
            console.print(f"[green]✓[/green] Proof is [bold]VALID[/bold] for '{target_data}'")
            console.print(f"Root hash: {proof_data.get('root', 'N/A')}")
        else:
            console.print(f"[red]✗[/red] Proof is [bold]INVALID[/bold] for '{target_data}'")
            sys.exit(1)

    except Exception as e:
        console.print(f"[red]Error verifying proof:[/red] {e}")
        sys.exit(1)


@cli.command()
def theory():
    """Learn about Merkle trees theory."""
    console.print("\n[bold blue]🔍 Merkle Trees Theory[/bold blue]\n")

    console.print("[yellow]What is a Merkle Tree?[/yellow]")
    console.print("A Merkle tree is a hash-based data structure that allows efficient")
    console.print("verification of large datasets. It provides cryptographic proofs")
    console.print("that a piece of data is part of a larger set without revealing the")
    console.print("entire dataset.\n")

    console.print("[yellow]How it works:[/yellow]")
    console.print("1. [green]Leaves[/green]: Bottom level contains hashes of individual data items")
    console.print("2. [green]Internal nodes[/green]: Each parent is hash of its two children")
    console.print("3. [green]Root[/green]: Top hash represents the entire dataset")
    console.print("4. [green]Proofs[/green]: Path from leaf to root showing inclusion\n")

    console.print("[yellow]Key Properties:[/yellow]")
    console.print("• [cyan]O(log n)[/cyan] verification time")
    console.print("• [cyan]O(n)[/cyan] space for full tree")
    console.print("• [cyan]Tamper-proof[/cyan]: Any change affects the root")
    console.print("• [cyan]Efficient proofs[/cyan]: Only ~log₂(n) hashes needed\n")

    console.print("[yellow]Applications:[/yellow]")
    console.print("• [purple]Blockchain[/purple]: Verify transactions without full chain")
    console.print("• [purple]File systems[/purple]: Check integrity of large files")
    console.print("• [purple]CDNs[/purple]: Verify content authenticity")
    console.print("• [purple]Databases[/purple]: Prove data inclusion efficiently\n")


def main():
    """Main entry point."""
    cli()


if __name__ == "__main__":
    main()
