import json
ENS = ["5-1-4", "4-3-3", "3-5-2", "6-4-0"]
out = []
P = out.append
data = {r: json.load(open(f"shape_{r}.json")) for r in ("none", "rearmost", "front")}
for i in range(6):
    hdr = None
    for rule in ("none", "rearmost", "front"):
        x = data[rule][i]
        sh = x["shapes"]
        mn = {k: min(v.values()) for k, v in sh.items()}
        rank = sorted(mn.items(), key=lambda kv: -kv[1])
        mm = [(k, v) for k, v in rank if int(k.split("-")[2]) > 0]
        nomm = [(k, v) for k, v in rank if int(k.split("-")[2]) == 0]
        best_k, best_v = rank[0]
        if hdr is None:
            P(f"=== {x['set']} | {x['scope']}")
            hdr = 1
        r640 = [k for k, _ in rank].index("60-40-0") + 1
        P(f"  [{rule:8s}] robust best {best_k} {best_v:.3f}; 6-4-0 {mn['60-40-0']:.3f} (rank {r640}/44); 5-1-4 {mn['50-10-40']:.3f}; "
          f"best with Marksmen>0: {mm[0][0]} {mm[0][1]:.3f}; best no-MM: {nomm[0][0]} {nomm[0][1]:.3f}")
        P(f"             6-4-0 vs best-MM: {mn['60-40-0']-mm[0][1]:+.3f} ({100*(mn['60-40-0']/mm[0][1]-1):+.1f}%) ; 6-4-0 vs 5-1-4: {mn['60-40-0']-mn['50-10-40']:+.3f} ({100*(mn['60-40-0']/mn['50-10-40']-1):+.1f}%) ; best-MM vs 5-1-4: {mm[0][1]-mn['50-10-40']:+.3f} ({100*(mm[0][1]/mn['50-10-40']-1):+.1f}%)")
        # per enemy shape winners
        pe = []
        for es in ENS:
            bk = max(sh.items(), key=lambda kv: kv[1][es])
            bm = max(((k, v) for k, v in sh.items() if int(k.split("-")[2]) > 0), key=lambda kv: kv[1][es])
            pe.append(f"{es}: best {bk[0]} {bk[1][es]:.3f} / best-MM {bm[0]} {bm[1][es]:.3f} / 6-4-0 {sh['60-40-0'][es]:.3f} / 5-1-4 {sh['50-10-40'][es]:.3f}")
        for l in pe:
            P("             vs " + l)
open("shape_summary.txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(out))
