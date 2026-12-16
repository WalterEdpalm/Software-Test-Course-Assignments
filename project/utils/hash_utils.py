"""Shared utilities for pickle hashing and hash comparison."""

import hashlib
import pickle


def generate_hash(data, protocol=4):
    """Serialize an object and return its SHA-256 hash."""
    serialized_data = pickle.dumps(data, protocol=protocol)
    return hashlib.sha256(serialized_data).hexdigest()


def compare_hashes(hashes):
    """Check if at least two hashes exist and are identical."""
    return len(hashes) >= 2 and len(set(hashes)) == 1

