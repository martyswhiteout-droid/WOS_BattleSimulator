import json, io, sys
R = json.load(io.open("variants_main.json")) + (json.load(io.open("variants_extra.json")) if len(sys.argv) > 1 else [])
vs = sys.argv[1].split(",") if len(sys.argv) > 1 else ["A", "B", "C", "D", "Dr", "Dg", "BC", "BD", "CD", "BCD"]
W = {"B00009", "B00013", "B00014", "B00016", "B00022", "B00023", "B00024", "B00025", "B00026"}
ids = sorted(set(r["id"] for r in R))
print("| Battle | Real winner | " + " | ".join(vs) + " |")
print("|---|---|" + "---|" * len(vs))
for i in ids:
    row = {r["v"]: r for r in R if r["id"] == i}
    print(f"| {i} | {'rally' if i in W else 'garrison'} | " + " | ".join(f"{row[v]['real_frac']*100:.1f}" if v in row else "" for v in vs) + " |")
