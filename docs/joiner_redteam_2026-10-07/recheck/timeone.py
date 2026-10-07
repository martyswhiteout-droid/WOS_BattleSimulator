import os, sys, time
os.environ["AMBUSH_NO_MM"] = sys.argv[1]
import rt06_model as M, rt07_shape as S7
t0 = time.time()
r = S7.task(("set1 rally Seigel/Ursar/Viveca", "stack", []))
print("time one set/scope (single process):", round(time.time() - t0, 1), "s")
sh = r["shapes"]
for es in S7.EN_SHAPES:
    print(es, "60-40-0", round(sh["60-40-0"][es], 3), "5-1-4", round(sh["50-10-40"][es], 3))
