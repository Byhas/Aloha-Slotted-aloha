"""Compare ALOHA throughput under Poisson traffic."""

import argparse
from collections import Counter
import math
import random


def simulate(load, slots, seed):
    """Return successful transmissions per packet time for both protocols."""
    rng = random.Random(seed)
    arrivals = []
    time = -1.0
    while True:
        time += rng.expovariate(load)
        if time >= slots + 1:
            break
        arrivals.append(time)

    pure_successes = 0
    slot_counts = Counter()
    for index, time in enumerate(arrivals):
        if not 0 <= time < slots:
            continue
        slot_counts[int(time)] += 1
        previous_clear = index == 0 or time - arrivals[index - 1] >= 1
        next_clear = index == len(arrivals) - 1 or arrivals[index + 1] - time >= 1
        pure_successes += previous_clear and next_clear

    slotted_successes = sum(count == 1 for count in slot_counts.values())
    return pure_successes / slots, slotted_successes / slots


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--load", type=float, default=0.5, help="mean arrivals per packet time")
    parser.add_argument("--slots", type=int, default=100_000, help="packet times to observe")
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    if not math.isfinite(args.load) or args.load <= 0 or args.slots <= 0:
        parser.error("load must be finite and positive, and slots must be positive")

    pure, slotted = simulate(args.load, args.slots, args.seed)
    print("Protocol,Simulated throughput,Theoretical throughput")
    print(f"Pure ALOHA,{pure:.6f},{args.load * math.exp(-2 * args.load):.6f}")
    print(f"Slotted ALOHA,{slotted:.6f},{args.load * math.exp(-args.load):.6f}")


if __name__ == "__main__":
    main()
