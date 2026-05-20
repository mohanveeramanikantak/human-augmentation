# Smart Posture Detection System

import random
import time

print("🧍 Posture Monitoring System Started")

time.sleep(1)

# Simulated posture angles
neck_angle = random.randint(10, 60)
back_angle = random.randint(20, 90)

print("Neck Angle:", neck_angle)
print("Back Angle:", back_angle)

time.sleep(1)

# Posture analysis
if neck_angle < 30 and back_angle < 50:
    print("✅ Correct Posture Detected")

else:
    print("⚠️ Incorrect Posture Detected")
    print("💡 Suggestion: Sit straight and adjust monitor height")

# Health score
score = 100

if neck_angle > 30:
    score -= 20

if back_angle > 50:
    score -= 30

print("📊 Posture Health Score:", score)
