
import csv
import matplotlib.pyplot as plt

matchups = []
heuristic_wins = {
    "H1": 0,
    "H2": 0,
    "H3": 0,
    "H4": 0
}

with open("heuristic_comparison_results.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        a = row["Heuristic A"]
        b = row["Heuristic B"]

        a_wins = int(row["A Wins"])
        b_wins = int(row["B Wins"])
        draws = int(row["Draws"])

        matchups.append({
            "name": a + " vs " + b,
            "a_rate": float(row["A Win Rate"]),
            "b_rate": float(row["B Win Rate"]),
            "draw_rate": float(row["Draw Rate"])
        })

        heuristic_wins[a] += a_wins
        heuristic_wins[b] += b_wins

# Graph 1: Head-to-head comparison

labels = [m["name"] for m in matchups]
a_rates = [m["a_rate"] for m in matchups]
b_rates = [m["b_rate"] for m in matchups]
draw_rates = [m["draw_rate"] for m in matchups]

x = range(len(labels))
width = 0.25

plt.figure(figsize=(11, 6))

plt.bar(
    [i - width for i in x],
    a_rates,
    width,
    label="First Heuristic"
)

plt.bar(
    x,
    b_rates,
    width,
    label="Second Heuristic"
)

plt.bar(
    [i + width for i in x],
    draw_rates,
    width,
    label="Draw Rate"
)

plt.xlabel("Matchups")
plt.ylabel("Percentage (%)")
plt.title("Head-to-Head Heuristic Comparison")
plt.xticks(list(x), labels)
plt.ylim(0, 110)
plt.legend()
plt.tight_layout()
plt.savefig("head_to_head_comparison.png", dpi=300)
plt.show()

# Graph 2: Overall wins

heuristics = list(heuristic_wins.keys())
wins = list(heuristic_wins.values())

plt.figure(figsize=(8, 5))
plt.bar(heuristics, wins)

plt.xlabel("Heuristic Functions")
plt.ylabel("Total Wins")
plt.title("Overall Heuristic Performance")
plt.ylim(0, 250)

for i, value in enumerate(wins):
    plt.text(i, value + 5, str(value), ha="center")

plt.tight_layout()
plt.savefig("overall_heuristic_performance.png", dpi=300)
plt.show()

print("Graphs generated successfully!")
print("1. head_to_head_comparison.png")
print("2. overall_heuristic_performance.png")
