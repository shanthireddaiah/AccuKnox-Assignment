import requests
import matplotlib.pyplot as plt

url = "https://catalystprogrammers.in/dummy_api/get-students"

response = requests.get(url)

print("Status Code:", response.status_code)

data = response.json()

print("Student Data:")
print(data)

print("\nStudent Names and Scores:")

for student in data["data"]:
    print("Name:", student["name"])
    print("Score:", student["score"])
    print("-------------------")

    scores = [student["score"] for student in data["data"]]
average = sum(scores) / len(scores)

print("\nAverage Score:", round(average, 2))

names = [student["name"] for student in data["data"]]

plt.bar(names, scores)

plt.xlabel("Student Names")
plt.ylabel("Test Scores")
plt.title("Student Test Scores")

plt.xticks(rotation=45)
plt.tight_layout()
plt.show()