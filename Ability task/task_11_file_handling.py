import json
import os

folder = os.path.join(os.path.dirname(__file__), "sample_data")
os.makedirs(folder, exist_ok=True)

txt_path = os.path.join(folder, "students.txt")
json_path = os.path.join(folder, "students.json")

students = [
    {"id": "S001", "name": "Vivek", "course": "AIML", "score": 89},
    {"id": "S002", "name": "Neha", "course": "Data Science", "score": 92}
]

with open(txt_path, "w", encoding="utf-8") as f:
    for s in students:
        f.write(f"{s['id']},{s['name']},{s['course']},{s['score']}\n")

with open(txt_path, "a", encoding="utf-8") as f:
    f.write("S003,Vikram,Backend Dev,78\n")

loaded = []
with open(txt_path, "r", encoding="utf-8") as f:
    print("From TXT file:")
    for line in f:
        line = line.strip()
        if line:
            sid, name, course, score = line.split(",")
            print(sid, name, course, score)
            loaded.append({"id": sid, "name": name, "course": course, "score": int(score)})

with open(json_path, "w", encoding="utf-8") as f:
    json.dump(loaded, f, indent=2)

with open(json_path, "r", encoding="utf-8") as f:
    data = json.load(f)

print("\nFrom JSON file:")
for s in data:
    print(s["id"], s["name"], s["course"], s["score"])
