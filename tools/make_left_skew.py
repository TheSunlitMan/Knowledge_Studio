import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Куда сохранить картинку
out_dir = Path.home() / "Projects" / "Knowledge_Studio" / "docs" / "assets" / "eda"
out_dir.mkdir(parents=True, exist_ok=True)
out_file = out_dir / "left_skew.png"

# Данные с левосторонней (negative) асимметрией:
# большая часть значений справа, длинный хвост слева
rng = np.random.default_rng(42)
x = rng.beta(5, 2, 5000)

mean_val = x.mean()
median_val = np.median(x)

# Оформление под стиль Knowledge Studio
plt.figure(figsize=(8, 4.8), facecolor="#171717")
ax = plt.gca()
ax.set_facecolor("#212121")

n, bins, patches = ax.hist(
    x,
    bins=28,
    edgecolor="#414141",
    linewidth=1.0
)

# мягкий цвет столбиков
for p in patches:
    p.set_facecolor("#2dd4bf")
    p.set_alpha(0.85)

# Линии среднего и медианы
ax.axvline(mean_val, linestyle="--", linewidth=2, label=f"Mean = {mean_val:.3f}")
ax.axvline(median_val, linestyle="-", linewidth=2, label=f"Median = {median_val:.3f}")

# Подписи и стили
ax.set_title("Left / Negative Skew", fontsize=16, color="#e5e5e5", pad=14)
ax.set_xlabel("Value", color="#bdbdbd", fontsize=12)
ax.set_ylabel("Frequency", color="#bdbdbd", fontsize=12)

ax.tick_params(colors="#bdbdbd")
for spine in ax.spines.values():
    spine.set_color("#414141")

ax.grid(axis="y", alpha=0.18)
legend = ax.legend(facecolor="#212121", edgecolor="#414141", fontsize=10)
for text in legend.get_texts():
    text.set_color("#e5e5e5")

# Подсказка в самой фигуре
ax.text(
    0.98, 0.92,
    "Mean < Median",
    transform=ax.transAxes,
    ha="right",
    va="top",
    color="#f59e0b",
    fontsize=12,
    fontweight="bold"
)

plt.tight_layout()
plt.savefig(out_file, dpi=160, facecolor="#171717", bbox_inches="tight")
print(f"Saved to: {out_file}")
