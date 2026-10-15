import mpmath as mp
import json
import sys

mp.dps = 45
print("Computing 5000 zeros...")
sys.stdout.flush()

zeros = []
with open("zeros_5000.json", "w") as f:
    pass

for i in range(1, 5001):
    z = mp.zetazero(i)
    zeros.append(str(mp.im(z)))
    if i % 100 == 0:
        print(f"Computed {i} zeros")
        sys.stdout.flush()
        with open("zeros_5000.json", "w") as f:
            json.dump(zeros, f)

with open("zeros_5000.json", "w") as f:
    json.dump(zeros, f)
print("Saved zeros to zeros_5000.json")
sys.stdout.flush()
