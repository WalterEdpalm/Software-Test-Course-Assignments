"""Generate pickle hashes and record test environment information."""

import json
import platform

from project.stability.inputs import TEST_DATA
from project.utils.hash_utils import generate_hash


def main():
    protocol = 4
    test_results = {}

    # Generate a hash for each test input
    for test_id, data in TEST_DATA.items():
        hash_value = generate_hash(data, protocol)

        test_results[test_id] = {
            "data_type": type(data).__name__,
            "input": repr(data),
            "sha256": hash_value,
        }

        print(f"{test_id}: {hash_value}")

    # Collect environment information and test results
    result = {
        "operating_system": platform.system(),
        "os_version": platform.platform(),
        "python_version": platform.python_version(),
        "python_implementation": platform.python_implementation(),
        "architecture": platform.machine(),
        "pickle_protocol": protocol,
        "test_count": len(test_results),
        "test_results": test_results,
    }

    # Save the results to a JSON file
    with open("result.json", "w", encoding="utf-8") as file:
        json.dump(result, file, indent=4)

    print(f"\nGenerated {len(test_results)} hash values.")


if __name__ == "__main__":
    main()
