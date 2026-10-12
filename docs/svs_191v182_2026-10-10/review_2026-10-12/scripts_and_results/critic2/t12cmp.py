import importlib.util, sys
ROOT = r"E:/WOS/Battle Simulator"; sys.path.insert(0, ROOT)
spec = importlib.util.spec_from_file_location("er", ROOT + "/docs/svs_191v182_2026-10-10/engine_replay.py")
er = importlib.util.module_from_spec(spec); spec.loader.exec_module(er)
for b in er.build():
    if b["id"] in ("B00009", "B00014", "B00022", "B00023", "B00024", "B00025", "B00026", "B00016", "B00012"):
        t = lambda s: "/".join(str(b[s]["quality"][c]["t12_stack"]) for c in er.CLASSES)
        tier = lambda s: "/".join(str(b[s]["quality"][c]["tier"]) for c in er.CLASSES)
        print(b["id"], "winner", b["winner"], "| att T12", t("att"), "tiers", tier("att"), "| def T12", t("def"), "tiers", tier("def"))
