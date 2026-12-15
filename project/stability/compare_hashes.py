
import json
from pathlib import Path


def main():
    results = []

    # Read all JSON result files
    for file in Path("results").rglob("result.json"):
        with file.open(encoding="utf-8") as result_file:
            results.append(json.load(result_file))

    # Verify that all operating systems are included
    expected_systems = {"Windows", "Linux", "Darwin"}
    actual_systems = {
        result["operating_system"] for result in results
    }

    if len(results) != 3 or actual_systems != expected_systems:
        raise RuntimeError("Missing or unexpected OS results.")

    # Display the hash from each operating system
    for result in results:
        print(
            f"{result['operating_system']}: "
            f"{result['sha256']}"
        )

    # Compare the hash values
    hashes = {result["sha256"] for result in results}

    if len(hashes) != 1:
        raise AssertionError(
            "TC02 FAILED: Hash values are different."
        )

    print("TC02 PASSED: All hash values are identical.")


if __name__ == "__main__":
    main()
