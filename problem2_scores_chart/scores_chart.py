import requests
import matplotlib.pyplot as plt

# Assumption: API returns [{"name": "Asha", "score": 82}, ...]
url = "https://example.com/api/scores"

try:
    students = requests.get(url, timeout=10).json()
except Exception:
    # Fallback so the script still runs for testing
    students = [
        {"name": "Asha", "score": 82},
        {"name": "Ravi", "score": 67},
        {"name": "Meera", "score": 91},
        {"name": "John", "score": 74},
    ]

names = [s["name"] for s in students]
scores = [s["score"] for s in students]

average = sum(scores) / len(scores)
print(f"Average score: {average:.2f}")

plt.bar(names, scores)
plt.axhline(average, color="red", linestyle="--", label=f"Average = {average:.1f}")
plt.xlabel("Student")
plt.ylabel("Score")
plt.title("Student Test Scores")
plt.legend()
plt.savefig("scores.png")
plt.show()
