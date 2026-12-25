"""E1: so sánh local[1] và local[2]. Cách chạy: lab1_e1.py 1   hoặc   lab1_e1.py 2"""
import json, os, statistics, sys, time
from pyspark.sql import SparkSession, functions as F
from common import ROOT

cores = int(sys.argv[1])
os.environ.setdefault("SPARK_LOCAL_IP", "127.0.0.1")
spark = (SparkSession.builder.appName(f"Lab1-E1-local{cores}")
         .master(f"local[{cores}]")
         .config("spark.sql.shuffle.partitions", "4")
         .config("spark.driver.memory", "2g")
         .getOrCreate())
jvm = spark.sparkContext._gateway.proc.pid          # tiến trình Java của Spark
tick = os.sysconf("SC_CLK_TCK")

def cpu_seconds():
    f = open(f"/proc/{jvm}/stat").read().rsplit(")", 1)[1].split()
    return (int(f[11]) + int(f[12])) / tick

def workload():
    df = spark.range(0, 60_000_000, numPartitions=4)   # số partition cố định
    df = df.withColumn("g", F.col("id") % 100).withColumn("x", F.sqrt(F.col("id")) * F.sin("id"))
    df.groupBy("g").agg(F.sum("x"), F.avg("x")).collect()
    return df.rdd.getNumPartitions()

try:
    workload()                                       # làm nóng, không tính giờ
    runs, cpu = [], []
    for _ in range(5):
        c0, t0 = cpu_seconds(), time.perf_counter()
        parts = workload()
        dt = time.perf_counter() - t0
        runs.append(round(dt, 3)); cpu.append(round(100 * (cpu_seconds() - c0) / dt))
    ram = [l for l in open(f"/proc/{jvm}/status") if l.startswith("VmHWM")][0].split()[1]
    res = {"master": f"local[{cores}]", "partitions": parts, "runs_s": runs,
           "median_s": statistics.median(runs), "cpu_percent": cpu, "jvm_peak_ram_mb": int(ram) // 1024}
    (ROOT / "reports" / f"lab1_e1_local{cores}.json").write_text(json.dumps(res, indent=2))
    print(json.dumps(res, indent=2))
finally:
    spark.stop()
