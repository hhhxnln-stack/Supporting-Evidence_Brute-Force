import itertools
import random
import string
import time
import csv
import statistics

ALPHABET = string.ascii_letters  # a-z + A-Z = 52 characters
LENGTHS = [2, 3, 4, 5]           # reduced from planned 4-10 due to compute limits
TRIALS = 10
HARDWARE_ID = "my_laptop"        # short name of the laptop used
results = []

for L in LENGTHS:
    print(f"=== Length {L} ===")
    for trial in range(1, TRIALS + 1):
        # 1. Генерируем случайный target
        target = ''.join(random.choice(ALPHABET) for _ in range(L))

        # 2. Brute-force перебор в фиксированном порядке
        start = time.perf_counter()
        attempts = 0
        found = False
        for combo in itertools.product(ALPHABET, repeat=L):
            attempts += 1
            if ''.join(combo) == target:
                found = True
                break
        elapsed = time.perf_counter() - start

        results.append({
            "length": L,
            "trial": trial,
            "target_password": target,
            "alphabet_size": len(ALPHABET),
            "attempts": attempts,
            "time_seconds": round(elapsed, 6),
            "hardware_id": HARDWARE_ID,
        })
        print(f"  trial {trial}: target={target!r}, attempts={attempts}, time={elapsed:.4f}s")

with open("brute_force_results.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

print("\n=== SUMMARY (mean / SD) ===")
summary = {}
for L in LENGTHS:
    times = [r["time_seconds"] for r in results if r["length"] == L]
    atts  = [r["attempts"]     for r in results if r["length"] == L]
    summary[L] = {
        "mean_time": statistics.mean(times),
        "sd_time":   statistics.stdev(times),
        "mean_attempts": statistics.mean(atts),
        "sd_attempts":   statistics.stdev(atts),
    }
    print(f"L={L}: time mean={summary[L]['mean_time']:.4f}s, SD={summary[L]['sd_time']:.4f}; "
          f"attempts mean={summary[L]['mean_attempts']:.0f}, SD={summary[L]['sd_attempts']:.0f}")


with open("brute_force_summary.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["length", "mean_time_s", "sd_time_s", "mean_attempts", "sd_attempts"])
    for L in LENGTHS:
        s = summary[L]
        writer.writerow([L, round(s["mean_time"], 4), round(s["sd_time"], 4),
                         round(s["mean_attempts"]), round(s["sd_attempts"])])

print("\nSaved: brute_force_results.csv and brute_force_summary.csv")