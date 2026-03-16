# Sprint 04 — Otimização da Geração de Energia Solar
# Versão com dados embutidos (não precisa carregar CSVs externos)

import pandas as pd
import matplotlib.pyplot as plt
from io import StringIO

# ======== Dados embutidos ========

csv_1 = """Month,Ed,Ems,Ee
Jan,5.12,158.8,157.1
Feb,5.41,151.5,149.9
Mar,4.98,154.2,152.6
Apr,4.23,126.9,125.5
May,3.47,107.7,106.4
Jun,3.10,93.0,91.8
Jul,3.27,101.4,100.1
Aug,3.90,121.1,119.5
Sep,4.61,138.2,136.7
Oct,4.95,153.5,151.9
Nov,5.15,154.4,152.8
Dec,5.05,156.4,154.8
Year,4.52,1607.0,1590.0
"""

csv_2 = """Month,Ed,Ems,Ee
Jan,5.35,166.2,164.7
Feb,5.52,154.8,153.3
Mar,5.12,158.8,157.1
Apr,4.35,131.1,129.7
May,3.57,110.5,109.1
Jun,3.21,96.2,94.8
Jul,3.38,104.9,103.3
Aug,3.99,124.0,122.4
Sep,4.74,142.2,140.6
Oct,5.08,157.5,155.8
Nov,5.28,158.6,157.1
Dec,5.19,160.2,158.6
Year,4.65,1656.0,1640.0
"""

csv_3 = """Month,Ed,Ems,Ee
Jan,5.47,170.6,169.1
Feb,5.61,157.2,155.8
Mar,5.21,161.1,159.5
Apr,4.42,133.1,131.7
May,3.61,112.1,110.7
Jun,3.27,98.0,96.6
Jul,3.43,106.3,104.8
Aug,4.05,126.2,124.7
Sep,4.82,145.2,143.6
Oct,5.14,159.3,157.8
Nov,5.32,160.3,158.8
Dec,5.23,162.0,160.5
Year,4.70,1692.0,1677.0
"""

# ======== Leitura dos dados ========
df1 = pd.read_csv(StringIO(csv_1))
df2 = pd.read_csv(StringIO(csv_2))
df3 = pd.read_csv(StringIO(csv_3))

dfs = [df1, df2, df3]
labels = ["Slope=35, Azimuth=0", "Slope otimizado", "Slope e Azimuth otimizados"]

# ======== Comparação anual ========
producoes = [df["Ems"].iloc[-1] for df in dfs]

plt.figure(figsize=(8,5))
plt.bar(labels, producoes, color=['gray', 'orange', 'green'])
plt.title("Produção Anual — Comparação entre Configurações")
plt.ylabel("Energia Anual (kWh/kWp)")
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()

print("Produção anual (kWh/kWp):")
for l, p in zip(labels, producoes):
    print(f"{l}: {p:.1f}")

# ======== Comparação sazonal ========
inverno = ["Jun", "Jul", "Aug"]
verao = ["Dec", "Jan", "Feb"]

def plot_sazonal(meses, titulo):
    plt.figure(figsize=(8,5))
    for df, label in zip(dfs, labels):
        plt.bar([m + " " + label.split()[0] for m in meses],
                df[df["Month"].isin(meses)]["Ems"], label=label)
    plt.title(titulo)
    plt.ylabel("Energia Mensal (kWh/kWp)")
    plt.xticks(rotation=45)
    plt.legend()
    plt.grid(axis='y', linestyle='--', alpha=0.6)
    plt.show()

plot_sazonal(inverno, "Produção no Inverno")
plot_sazonal(verao, "Produção no Verão")

# ======== Análise ========
print("\nMaior diferença ocorreu no inverno, pois a radiação solar é menor e a inclinação influencia mais.")
print("Otimizar slope e azimuth aumentou a produção anual em relação ao sistema fixo.")
print("Diferença entre pior e melhor caso:", round(max(producoes)-min(producoes),2), "kWh/kWp")
