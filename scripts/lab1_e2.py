"""E2: nhu cầu thuê trung bình theo giờ trong ngày làm việc, có kiểm chứng độc lập."""
import csv
from collections import defaultdict
from pyspark.sql import functions as F
from common import ROOT, spark_session

path = ROOT / "data/raw/hour.csv"
spark = spark_session("Lab1-E2")
try:
    df = spark.read.csv(str(path), header=True, inferSchema=True)
    result = (df.filter(F.col("workingday") == 1)
                .groupBy("hr")
                .agg(F.count("*").alias("n"), F.avg("cnt").alias("avg_cnt"))
                .orderBy(F.desc("avg_cnt")))
    result.show(24)
    rows = {r["hr"]: (r["n"], r["avg_cnt"]) for r in result.collect()}
finally:
    spark.stop()

# Tính lại bằng Python thuần, không dùng Spark
groups = defaultdict(list)
with open(path, newline="", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        if r["workingday"] == "1":
            groups[int(r["hr"])].append(int(r["cnt"]))
assert set(groups) == set(rows)
for hr, values in groups.items():
    mean = sum(values) / len(values)
    assert rows[hr][0] == len(values) and abs(rows[hr][1] - mean) < 1e-9
print("Kiểm chứng đạt cho", len(groups), "giờ")

# Biểu đồ (rows lấy từ kết quả Spark)
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

hours = sorted(rows)
plt.figure(figsize=(8, 3.6))
plt.bar(hours, [rows[h][1] for h in hours])
plt.xticks(hours)
plt.xlabel("Giờ trong ngày")
plt.ylabel("Trung bình cnt (lượt thuê/giờ)")
plt.title("Nhu cầu thuê trung bình theo giờ, ngày làm việc (synthetic)")
plt.tight_layout()
plt.savefig(ROOT / "reports/lab1_e2.png", dpi=150)
