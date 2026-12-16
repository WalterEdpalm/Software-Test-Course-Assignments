
"""Representative inputs for pickle stability testing."""

# Shared object for reference testing
shared_object = [1, 2, 3]


# Equivalence Partitioning test inputs
EP_TEST_DATA = {
    "EP01": 42,
    "EP02": -42,
    "EP03": 3.14,
    "EP04": True,
    "EP05": "Hello",
    "EP06": "Hej ÅÄÖ",
    "EP07": [10, 20, 30],
    "EP08": [],
    "EP09": (10, 20, 30),
    "EP10": {"a": 1, "b": 2},
    "EP11": None,
    "EP12": b"Hello",
    "EP13": "Hello 🌍",
    "EP14": "",
    "EP15": [[1, 2], [3, 4]],
    "EP16": [shared_object, shared_object],
}


# Boundary Value Analysis test inputs
BVA_TEST_DATA = {
    # Integer representation boundaries
    "BVA01": 255,
    "BVA02": 256,
    "BVA03": 65535,
    "BVA04": 65536,
    "BVA05": 2147483647,
    "BVA06": 2147483648,

    # String length boundary
    "BVA07": "a" * 255,
    "BVA08": "a" * 256,

    # Bytes length boundary
    "BVA09": b"a" * 255,
    "BVA10": b"a" * 256,
}


# Combined test data for TC02 and TC03
TEST_DATA = {
    **EP_TEST_DATA,
    **BVA_TEST_DATA,
}