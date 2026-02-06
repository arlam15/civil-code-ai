import json

data_path = "nenet.json"

with open(data_path, "r", encoding="utf-8") as f:
    nenet = json.load(f)

query = input("Shkruaj fjalen/frasen qe kerkon: ").strip().lower()

results = []
for n in nenet:
    if query in n["text"].lower():
        results.append(n)

print("\nGjetur rezultate:", len(results))

# Shfaq 5 rezultatet e para
for r in results[:5]:
    print("\n" + "="*60)
    print(f"Neni {r['neni']}")
    print(r["text"][:800])
