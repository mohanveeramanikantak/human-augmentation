# Exoskeleton Sensor Analysis

import numpy as np

# Simulated movement sensor data
movement_data = np.random.randint(0, 100, 20)

# Statistics
average = np.mean(movement_data)
maximum = np.max(movement_data)
minimum = np.min(movement_data)

print("Movement Data:", movement_data)
print("Average:", average)
print("Maximum:", maximum)
print("Minimum:", minimum)
