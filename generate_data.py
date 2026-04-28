import os
import csv
import random

os.makedirs("dataset/user_01", exist_ok=True)
os.makedirs("model", exist_ok=True)

for i in range(5):
    path = f"dataset/user_01/session_{i}.csv"
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        t = 0
        x, y = 400, 300
        for _ in range(300):
            t += random.randint(10, 30)
            x += random.randint(-8, 8)
            y += random.randint(-8, 8)
            writer.writerow([t, x, y])

print("Synthetic dataset created in dataset/user_01/")
