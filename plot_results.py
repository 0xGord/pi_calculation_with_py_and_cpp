import pandas as pd
import matplotlib.pyplot as plt
import os

# создать папку для графиков
os.makedirs("plots", exist_ok=True)

# загрузка данных
df = pd.read_csv("results.csv")

# создаем название реализации
df["impl"] = df["lang"] + "_" + df["type"]

# уникальные n
n_values = sorted(df["n"].unique())

for n in n_values:

    subset = df[df["n"] == n]

    plt.figure(figsize=(10,6))

    for impl in subset["impl"].unique():

        d = subset[subset["impl"] == impl].sort_values("p")

        plt.plot(
            d["p"],
            d["time"],
            marker='o',
            label=impl
        )

    plt.xlabel("Processors (p)")
    plt.ylabel("Time Tp (seconds)")
    plt.title(f"Execution Time Tp (n = {n})")
    plt.legend()
    plt.grid()

    plt.savefig(f"plots/time_n{n}.png")
    plt.close()


# SPEEDUP

for n in n_values:

    subset = df[df["n"] == n]

    plt.figure(figsize=(10,6))

    for impl in subset["impl"].unique():

        d = subset[subset["impl"] == impl].sort_values("p")

        T1 = d[d["p"] == 1]["time"].values[0]

        Sp = T1 / d["time"]

        plt.plot(
            d["p"],
            Sp,
            marker='o',
            label=impl
        )

    plt.xlabel("Processors (p)")
    plt.ylabel("Speedup Sp")
    plt.title(f"Speedup Sp (n = {n})")
    plt.legend()
    plt.grid()

    plt.savefig(f"plots/speedup_n{n}.png")
    plt.close()


# EFFICIENCY

for n in n_values:

    subset = df[df["n"] == n]

    plt.figure(figsize=(10,6))

    for impl in subset["impl"].unique():

        d = subset[subset["impl"] == impl].sort_values("p")

        T1 = d[d["p"] == 1]["time"].values[0]

        Sp = T1 / d["time"]
        Ep = Sp / d["p"]

        plt.plot(
            d["p"],
            Ep,
            marker='o',
            label=impl
        )

    plt.xlabel("Processors (p)")
    plt.ylabel("Efficiency Ep")
    plt.title(f"Efficiency Ep (n = {n})")
    plt.legend()
    plt.grid()

    plt.savefig(f"plots/efficiency_n{n}.png")
    plt.close()


print("Plots saved to ./plots/")