
import hashlib
import pickle
import platform


# Test input
data = [10, 20, 30]

# Serialize the input
serialized_data = pickle.dumps(data, protocol=4)

# Calculate SHA-256 hash
hash_value = hashlib.sha256(serialized_data).hexdigest()

# Display environment information
print("Operating system:", platform.system())
print("OS version:", platform.release())
print("Python version:", platform.python_version())
print("Architecture:", platform.machine())
print("Pickle protocol:", 4)

# Display results
print("Input:", data)
print("Serialized data:", serialized_data)
print("SHA-256:", hash_value)
