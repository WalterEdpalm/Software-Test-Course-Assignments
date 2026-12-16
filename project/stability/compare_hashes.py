"""Compare pickle hashes across different operating systems."""

import json
from pathlib import Path

from project.stability.inputs import TEST_DATA
from project.utils.hash_utils import compare_hashes


def main():
    results = []

    # Load results from all operating systems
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

    # Verify that the controlled variables are identical
    python_versions = {
        result["python_version"] for result in results
    }

    protocols = {
        result["pickle_protocol"] for result in results
    }

    implementations = {
        result["python_implementation"] for result in results
    }

    architectures = {
        result["architecture"].lower().replace("amd64", "x86_64")
        for result in results
    }

    if len(python_versions) != 1:
        raise RuntimeError("Python versions are different.")

    if protocols != {4}:
        raise RuntimeError("Unexpected pickle protocol.")

    if implementations != {"CPython"}:
        raise RuntimeError("Unexpected Python implementation.")

    if architectures != {"x86_64"}:
        raise RuntimeError("Unexpected processor architecture.")

    # Verify that every environment contains all test cases
    expected_test_ids = set(TEST_DATA)

    for result in results:
        actual_test_ids = set(result["test_results"])

        if actual_test_ids != expected_test_ids:
            raise RuntimeError(
                f"Missing or unexpected test cases in "
                f"{result['operating_system']}."
            )

    # Display environment information
    print("\nTEST ENVIRONMENTS")
    print("-" * 60)

    for result in results:
        print(
            f"{result['operating_system']} | "
            f"{result['os_version']} | "
            f"Python {result['python_version']} | "
            f"{result['architecture']}"
        )

    passed = 0
    failed = 0
    comparison_results = {}

    print("\nTC02 - CROSS-PLATFORM STABILITY")
    print("-" * 60)

    # Compare each test case across all operating systems
    for test_id in TEST_DATA:
        hashes = {
            result["operating_system"]:
            result["test_results"][test_id]["sha256"]
            for result in results
        }

        if compare_hashes(list(hashes.values())):
            status = "PASS"
            passed += 1
        else:
            status = "FAIL"
            failed += 1

        comparison_results[test_id] = {
            "status": status,
            "hashes": hashes,
        }

        print(f"{test_id}: {status}")

        if status == "FAIL":
            for system, hash_value in hashes.items():
                print(f"  {system}: {hash_value}")

    # Display the final test summary
    print("\nTEST SUMMARY")
    print("-" * 60)
    print(f"Total:  {len(TEST_DATA)}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")

    # Save the comparison report
    summary = {
        "test_case": "TC02",
        "total": len(TEST_DATA),
        "passed": passed,
        "failed": failed,
        "results": comparison_results,
    }

    with open("summary.json", "w", encoding="utf-8") as file:
        json.dump(summary, file, indent=4)

    if failed > 0:
        raise AssertionError(
            f"TC02 FAILED: {failed} test cases failed."
        )

    print("\nTC02 PASSED: All hash values are identical.")


if __name__ == "__main__":
    main()
