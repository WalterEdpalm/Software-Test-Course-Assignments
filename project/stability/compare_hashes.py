
"""Compare pickle hashes across different operating systems."""

import json
from pathlib import Path

from project.stability.inputs import TEST_DATA
from project.utils.hash_utils import compare_hashes


def load_results():
    """Load JSON results from the downloaded artifacts."""
    results = []
    for file in Path("results").rglob("result.json"):
        with file.open(encoding="utf-8") as result_file:
            results.append(json.load(result_file))
    return results


def validate_environments(results):
    """Verify that only the operating system varies."""
    expected_systems = {"Windows", "Linux", "Darwin"}
    actual_systems = {result["operating_system"] for result in results}

    if len(results) != 3 or actual_systems != expected_systems:
        raise RuntimeError("Missing or unexpected OS results.")

    python_versions = {result["python_version"] for result in results}
    protocols = {result["pickle_protocol"] for result in results}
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


def validate_test_cases(results):
    """Verify that all expected test cases are present."""
    expected_test_ids = set(TEST_DATA)
    for result in results:
        actual_test_ids = set(result["test_results"])
        if actual_test_ids != expected_test_ids:
            raise RuntimeError(
                f"Missing or unexpected test cases in "
                f"{result['operating_system']}."
            )


def print_environments(results):
    """Display information about each test environment."""
    print("\nTEST ENVIRONMENTS")
    print("-" * 60)
    for result in results:
        print(
            f"{result['operating_system']} | "
            f"{result['os_version']} | "
            f"Python {result['python_version']} | "
            f"{result['architecture']}"
        )


def compare_test_results(results):
    """Compare each test case and return the comparison report."""
    passed = 0
    failed = 0
    comparison_results = {}

    print("\nTC02 - CROSS-PLATFORM STABILITY")
    print("-" * 60)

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

    return {
        "test_case": "TC02",
        "total": len(TEST_DATA),
        "passed": passed,
        "failed": failed,
        "results": comparison_results,
    }


def save_summary(summary):
    """Display and save the comparison summary."""
    print("\nTEST SUMMARY")
    print("-" * 60)
    print(f"Total:  {summary['total']}")
    print(f"Passed: {summary['passed']}")
    print(f"Failed: {summary['failed']}")

    with open("summary.json", "w", encoding="utf-8") as file:
        json.dump(summary, file, indent=4)


def main():
    """Run the cross-platform stability comparison."""
    results = load_results()
    validate_environments(results)
    validate_test_cases(results)
    print_environments(results)

    summary = compare_test_results(results)
    save_summary(summary)

    if summary["failed"] > 0:
        raise AssertionError(
            f"TC02 FAILED: {summary['failed']} test cases failed."
        )

    print("\nTC02 PASSED: All hash values are identical.")


if __name__ == "__main__":
    main()
