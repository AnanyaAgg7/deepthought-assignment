import json

# Load tree
with open("../tree/reflection-tree.json", "r") as f:
    nodes = json.load(f)

# Convert list to dictionary for fast lookup
tree = {node["id"]: node for node in nodes}

current = "START"
answers = {}

while True:
    node = tree[current]

    print("\n" + node["text"])

    if node["type"] == "end":
        break

    if node["type"] == "question":
        for i, option in enumerate(node["options"]):
            print(f"{i+1}. {option}")

        choice = int(input("Choose option: ")) - 1
        selected = node["options"][choice]

        answers[current] = selected
        current = node["next_map"][selected]

    else:
        # reflection / summary / start
        current = node.get("next")

print("\nSession ended.")