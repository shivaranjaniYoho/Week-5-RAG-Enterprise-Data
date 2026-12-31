
import csv
import matplotlib.pyplot as plt

weights = []
hit_rates = []

with open("weight_results.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        weights.append(float(row["Weight"]))
        hit_rates.append(float(row["Hit rate"]))

plt.figure(figsize=(9, 5))
plt.plot(weights, hit_rates, marker="o")

plt.title("Hybrid Search Hit Rate vs BM25 Weight")
plt.xlabel("BM25 Weight")
plt.ylabel("Hit Rate (%)")
plt.xticks(weights)
plt.yticks(range(0, 101, 10))
plt.grid(True)

plt.savefig("weight_comparison.png", dpi=300, bbox_inches="tight")
plt.show()

print("Graph saved as weight_comparison.png")
