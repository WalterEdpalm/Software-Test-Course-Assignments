
import hashlib
import json
import pickle
import platform


def main():
    data = [10, 20, 30]
    protocol = 4

    # Serialize the input and calculate its hash
    serialized_data = pickle.dumps(data, protocol=protocol)
    hash_value = hashlib.sha256(serialized_data).hexdigest()

    # Collect test results and environment information
    result = {
        "operating_system": platform.system(),
        "os_version": platform.release(),
        "python_version": platform.python_version(),
        "architecture": platform.machine(),
        "pickle_protocol": protocol,
        "input": data,
        "sha256": hash_value
    }

    # Save the result to a JSON file
    with open("result.json", "w", encoding="utf-8") as file:
        json.dump(result, file, indent=4)

    print(json.dumps(result, indent=4))


if __name__ == "__main__":
    main()
