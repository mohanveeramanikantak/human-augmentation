# Wearable Health Monitoring System

import random

# Simulated health data
heart_rate = random.randint(60, 100)
oxygen_level = random.randint(90, 100)

print("Heart Rate:", heart_rate, "BPM")
print("Oxygen Level:", oxygen_level, "%")

# Health analysis
if heart_rate > 90:
    print("High heart rate detected")

if oxygen_level < 95:
    print("Low oxygen level detected")
else:
    print("Health status normal")
