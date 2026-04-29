import json
from pathlib import Path

json_path = Path(__file__).parent.parent / "tree" / "reflection-tree.json"

with open(json_path, "r", encoding="utf-8") as f:
    data = json.load(f)

nodes = {node["id"]: node for node in data["nodes"]}

current = "A1Q1"
signals = []

print("\n=== DAILY REFLECTION ENGINE ===")

while current:
    node = nodes[current]

    if node["type"] == "question":
        print(f"\n{node['text']}")

        for i, option in enumerate(node["options"], 1):
            print(f"{i}. {option['label']}")

        while True:
            try:
                choice = int(input("\nChoose option number: "))
                if 1 <= choice <= len(node["options"]):
                    selected = node["options"][choice - 1]
                    signals.append(selected["signal"])
                    current = selected["next"]
                    break
                else:
                    print("Choose valid number.")
            except ValueError:
                print("Enter a number.")

    elif node["type"] == "reflection":
        print(f"\n💡 {node['text']}")
        current = node["next"]

    elif node["type"] == "summary":
        print("\n⭐ FINAL SUMMARY")
        print(node["text"])
        print("\nSignals captured:")
        print(", ".join(signals))
        current = None

print("\nReflection complete.")