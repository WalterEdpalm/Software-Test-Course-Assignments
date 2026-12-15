
import json
from pathlib import Path

from project.utils.hash_utils import compare_hashes


def main():
    results = []

    for file in Path("results").rglob("result.json"):
        with file.open(encoding="utf-8") as result_file:
            results.append(json.load(result_file))

    expected_systems = {"Windows", "Linux", "Darwin"}
    actual_systems = {
        result["operating_system"] for result in results
    }

    if len(results) != 3 or actual_systems != expected_systems:
        raise RuntimeError("Missing or unexpected OS results.")

    for result in results:
        print(
            f"{result['operating_system']}: "
            f"{result['sha256']}"
        )

    hashes = [result["sha256"] for result in results]

    if not compare_hashes(hashes):
        raise AssertionError(
            "TC02 FAILED: Hash values are different."
        )

    print("TC02 PASSED: All hash values are identical.")


if __name__ == "__main__":
    main()
