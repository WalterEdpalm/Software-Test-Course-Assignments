
import json
import platform

from project.utils.hash_utils import generate_hash


def main():
    data = [10, 20, 30]
    protocol = 4

    hash_value = generate_hash(data, protocol)

    result = {
        "operating_system": platform.system(),
        "os_version": platform.release(),
        "python_version": platform.python_version(),
        "architecture": platform.machine(),
        "pickle_protocol": protocol,
        "input": data,
        "sha256": hash_value
    }

    with open("result.json", "w", encoding="utf-8") as file:
        json.dump(result, file, indent=4)

    print(json.dumps(result, indent=4))


if __name__ == "__main__":
    main()
