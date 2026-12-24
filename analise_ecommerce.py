import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

# --- Leitura dos dados ---
df = pd.read_csv("dados_ecommerce.csv")
df["crescimento"] = df["faturamento"].pct_change() * 100

# --- Estatísticas descritivas ---
taxas = df["crescimento"].dropna()
print(df.head(10))
print(f"\nMédia geral de crescimento: {taxas.mean():.2f}%")
print(f"Desvio-padrão:              {taxas.std():.2f}%")

acumulado = (df.loc[df["ano"] == 2025, "faturamento"].values[0] /
             df.loc[df["ano"] == 2021, "faturamento"].values[0] - 1) * 100
cagr = ((df.loc[df["ano"] == 2025, "faturamento"].values[0] /
         df.loc[df["ano"] == 2021, "faturamento"].values[0]) ** (1 / 4) - 1) * 100
print(f"\nAcumulado 2021-2025: {acumulado:.2f}%")
print(f"CAGR 2021-2025: {cagr:.2f}% ao ano")

# --- Gráficos lado a lado ---
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
fig.suptitle("E-commerce Brasileiro — FecomercioSP 2026", fontsize=13, fontweight="bold")

# Gráfico 1 — Faturamento em R$ bilhões
ax1.plot(df["ano"], df["faturamento"], marker="o", color="#2563EB", linewidth=2)
ax1.fill_between(df["ano"], df["faturamento"], alpha=0.1, color="#2563EB")
ax1.set_title("Faturamento anual (R$ bilhões)")
ax1.set_xlabel("Ano")
ax1.set_ylabel("Faturamento (R$ bilhões)")
ax1.yaxis.set_major_formatter(mticker.FormatStrFormatter("%.0f"))
ax1.set_xticks(df["ano"])
ax1.tick_params(axis="x", rotation=45)
ax1.grid(axis="y", linestyle="--", alpha=0.5)

# Gráfico 2 — Taxa de crescimento (%)
df_taxa = df.dropna(subset=["crescimento"])
ax2.plot(df_taxa["ano"], df_taxa["crescimento"], marker="o", color="#16A34A", linewidth=2)
ax2.axhline(0, color="gray", linewidth=0.8, linestyle="--")
ax2.set_title("Crescimento anual vs. ano anterior (%)")
ax2.set_xlabel("Ano")
ax2.set_ylabel("Crescimento (%)")
ax2.yaxis.set_major_formatter(mticker.FormatStrFormatter("%.0f%%"))
ax2.set_xticks(df_taxa["ano"])
ax2.tick_params(axis="x", rotation=45)
ax2.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("grafico_ecommerce.png", dpi=150, bbox_inches="tight")
plt.close()
print("\nGráfico salvo em grafico_ecommerce.png")
