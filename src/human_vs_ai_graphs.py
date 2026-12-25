
import matplotlib.pyplot as plt

heuristics = ["H1", "H2", "H3", "H4"]

human_wins = [2, 0, 0, 0]
ai_wins = [20, 14, 30, 12]
draws = [0, 0, 1, 0]

x = range(len(heuristics))
width = 0.25

plt.figure(figsize=(10, 6))

plt.bar([i - width for i in x], human_wins, width, label="Human Wins")
plt.bar(x, ai_wins, width, label="AI Wins")
plt.bar([i + width for i in x], draws, width, label="Draws")

plt.xlabel("Heuristic")
plt.ylabel("Number of Matches")
plt.title("Human vs AI Performance by Heuristic")
plt.xticks(list(x), heuristics)
plt.legend()
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

plt.savefig("human_vs_ai_results.png", dpi=300)
plt.show()

print("Human vs AI graph generated successfully!")
