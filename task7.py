"""Simulate dice rolls using the Monte Carlo method and compare probabilities."""

import random
from tabulate import tabulate

def roll_two_dice():
    return random.randint(1, 6) + random.randint(1, 6)

if __name__ == "__main__":
    simulations = [36, 10000]
    for s in simulations:
        results = [roll_two_dice() for _ in range(s)]

        stats = {}
        for i in range(2, 13):
            count = results.count(i)
            probability = count / s * 100
            stats[i] = f"{probability:.2f}% ({count}/{s})"

        print(f"\nDice roll results after {s} simulations:\n")
        
        print(tabulate(
            stats.items(), 
            headers=["Sum of Two Dices", "Probability"], 
            tablefmt="grid",
            colalign=("center", "center")
        ))