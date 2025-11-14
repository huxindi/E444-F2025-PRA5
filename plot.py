import glob
import os

import pandas as pd
import matplotlib.pyplot as plt

def load_all_latency_csv(pattern="latency_*.csv"):
    files = glob.glob(pattern)
    dfs = []
    for f in files:
        df = pd.read_csv(f)
        dfs.append(df)
    if not dfs:
        raise RuntimeError("No latency_*.csv files found.")
    return pd.concat(dfs, ignore_index=True)

def main():
    df = load_all_latency_csv()
    print("Loaded rows:", len(df))

    # Compute average latency per test case
    summary = df.groupby("case_name")["elapsed_ms"].agg(["count", "mean", "median", "min", "max"])
    print("\nLatency summary (ms):")
    print(summary)

    # Save summary to CSV for reference
    summary.to_csv("latency_summary.csv")

    # Boxplot by case_name
    plt.figure(figsize=(8, 6))
    df.boxplot(column="elapsed_ms", by="case_name")
    plt.title("API Latency per Test Case")
    plt.suptitle("")  # remove the automatic title
    plt.xlabel("Test Case")
    plt.ylabel("Latency (ms)")
    plt.tight_layout()
    plt.savefig("latency_boxplot.png", dpi=200)

    print("\nSaved:")
    print("  - latency_summary.csv")
    print("  - latency_boxplot.png")

if __name__ == "__main__":
    main()
