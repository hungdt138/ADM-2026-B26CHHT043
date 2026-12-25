import json
import matplotlib
matplotlib.use("Agg")                                # máy chủ không có màn hình
import matplotlib.pyplot as plt
from common import ROOT

res = [json.loads((ROOT / f"reports/lab1_e1_local{c}.json").read_text()) for c in (1, 2)]
bars = plt.bar([r["master"] for r in res], [r["median_s"] for r in res])
plt.bar_label(bars, fmt="%.2f")
plt.ylabel("Median thời gian (giây)")
plt.title("E1: local[1] so với local[2]")
plt.savefig(ROOT / "reports/lab1_e1.png", dpi=150)
