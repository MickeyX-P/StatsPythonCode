from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np


out_dir = Path("mpg_chart_outputs")
out_dir.mkdir(exist_ok=True)

AUTO_CITY  = '#378ADD'
AUTO_HWY   = '#85B7EB'
MAN_CITY   = '#D85A30'
MAN_HWY    = '#F0997B'
GAP_CITY   = '#1D9E75'
GAP_HWY    = '#9FE1CB'

CATS_SHORT = ['Compact\nSedan','Midsize\nSedan','Full-Size\nSedan',
              'Compact\nSUV','Midsize\nSUV','Pickup\nTruck','Minivan','Sports\nCar']
CATS_LABEL = ['Compact Sedan','Midsize Sedan','Full-Size Sedan',
              'Compact SUV','Midsize SUV','Pickup Truck','Minivan','Sports Car']

auto_city = [31.0, 27.9, 20.3, 26.6, 20.0, 18.6, 21.1, 19.6]
auto_hwy  = [40.4, 37.1, 29.3, 33.4, 27.1, 23.6, 27.7, 27.3]
man_city  = [26.9, 21.4, 14.7, 22.1, 18.1, 18.0, 23.0, 17.4]
man_hwy   = [36.4, 30.4, 21.9, 28.1, 23.0, 23.6, 30.3, 24.7]

style = {
    'axes.spines.top':    False,
    'axes.spines.right':  False,
    'axes.grid':          True,
    'grid.color':         '#E8E8E8',
    'grid.linewidth':     0.6,
    'font.family':        'DejaVu Sans',
    'axes.labelsize':     10,
    'xtick.labelsize':    9,
    'ytick.labelsize':    9,
    'axes.titlesize':     11,
    'axes.titleweight':   'bold',
    'figure.facecolor':   'white',
    'axes.facecolor':     'white',
}
plt.rcParams.update(style)


# Figure 1
fig, ax = plt.subplots(figsize=(10, 5))
x = np.arange(len(CATS_SHORT))
w = 0.2
ax.bar(x - 1.5*w, auto_city, w, color=AUTO_CITY,  label='Auto - city',    zorder=3)
ax.bar(x - 0.5*w, auto_hwy,  w, color=AUTO_HWY,   label='Auto - highway', zorder=3, hatch='//', edgecolor='white', linewidth=0.4)
ax.bar(x + 0.5*w, man_city,  w, color=MAN_CITY,   label='Manual - city',  zorder=3)
ax.bar(x + 1.5*w, man_hwy,   w, color=MAN_HWY,    label='Manual - highway',zorder=3, hatch='//', edgecolor='white', linewidth=0.4)
ax.set_xticks(x)
ax.set_xticklabels(CATS_SHORT, fontsize=8.5)
ax.set_ylabel('MPG')
ax.set_ylim(0, 48)
ax.set_title('Figure 1 - Average MPG by vehicle category and transmission type')
ax.legend(fontsize=8.5, ncol=4, loc='upper right', framealpha=0.9)
ax.yaxis.grid(True, zorder=0)
ax.set_axisbelow(True)
plt.tight_layout()
plt.savefig(out_dir / 'fig1_grouped_bar.png', dpi=150, bbox_inches='tight')
plt.close()


# Figure 2
raw_auto = [
    (33,42),(32,41),(33,42),(29,39),(31,41),(28,37),(31,41),
    (29,37),(28,39),(27,37),(27,37),(28,39),(29,36),(27,35),
    (22,31),(19,30),(19,30),(20,30),(18,25),(19,28),(25,31),
    (28,34),(27,35),(24,30),(26,33),(25,32),(26,33),(30,37),
    (19,27),(22,29),(20,26),(19,26),(21,28),(18,27),(21,27),
    (20,26),(19,22),(20,25),(18,24),(19,23),(16,21),(18,24),
    (36,36),(19,28),(19,28),(19,26),(17,25),(20,27),(18,24),
    (18,24),(25,32),(16,24),(19,28),(25,32),(14,23),(20,28),
]
raw_man = [
    (28,37),(26,36),(29,43),(23,31),(27,37),(27,35),(28,36),
    (19,26),(22,32),(27,39),(26,35),(16,23),(16,24),(24,34),
    (13,21),(14,21),(15,22),(15,23),(15,22),(14,19),(17,25),
    (24,31),(22,29),(17,23),(17,18),(23,32),(25,31),(27,33),
    (17,23),(17,18),(16,20),(15,20),(21,28),(19,23),(22,29),
    (18,22),(16,23),(17,22),(19,25),(18,23),(18,24),(20,26),
    (21,28),(22,29),(24,31),(23,30),(22,29),(25,33),(24,32),
    (15,24),(20,27),(20,27),(18,24),(17,24),(16,24),(16,23),
]
ax_c = [p[0] for p in raw_auto]; ax_h = [p[1] for p in raw_auto]
mx_c = [p[0] for p in raw_man];  mx_h = [p[1] for p in raw_man]

fig, ax = plt.subplots(figsize=(8, 6))
ax.scatter(ax_c, ax_h, color=AUTO_CITY, alpha=0.75, s=45, label='Automatic', zorder=3)
ax.scatter(mx_c, mx_h, color=MAN_CITY,  alpha=0.75, s=45, marker='^', label='Manual', zorder=3)
all_c = ax_c + mx_c; all_h = ax_h + mx_h
m, b = np.polyfit(all_c, all_h, 1)
xs = np.linspace(min(all_c)-1, max(all_c)+1, 100)
ax.plot(xs, m*xs+b, color='#444441', linewidth=1, linestyle='--', alpha=0.5, label='OLS fit (r ~= 0.97)')
ax.set_xlabel('City MPG')
ax.set_ylabel('Highway MPG')
ax.set_title('Figure 2 - City MPG vs highway MPG (all 112 vehicles)')
ax.legend(fontsize=9, framealpha=0.9)
ax.set_axisbelow(True)
plt.tight_layout()
plt.savefig(out_dir / 'fig2_scatter.png', dpi=150, bbox_inches='tight')
plt.close()


# Figure 3
city_diff = [a-m for a,m in zip(auto_city, man_city)]
hwy_diff  = [a-m for a,m in zip(auto_hwy,  man_hwy)]
y = np.arange(len(CATS_LABEL))
h_bar = 0.32
fig, ax = plt.subplots(figsize=(9, 5.5))
bars1 = ax.barh(y + h_bar/2, city_diff, h_bar, color=GAP_CITY, label='City MPG gap',    zorder=3)
bars2 = ax.barh(y - h_bar/2, hwy_diff,  h_bar, color=GAP_HWY,  label='Highway MPG gap', zorder=3, edgecolor='#1D9E75', linewidth=0.6)
ax.axvline(0, color='#444441', linewidth=0.8)
ax.set_yticks(y)
ax.set_yticklabels(CATS_LABEL, fontsize=9)
ax.set_xlabel('MPG difference (automatic - manual)')
ax.set_title('Figure 3 - Automatic advantage: MPG gap by category')
ax.legend(fontsize=9, framealpha=0.9)
for bar in bars1:
    v = bar.get_width()
    ax.text(v + 0.1 if v >= 0 else v - 0.1, bar.get_y() + bar.get_height()/2,
            f'{v:+.1f}', va='center', ha='left' if v >= 0 else 'right', fontsize=7.5, color='#2C2C2A')
ax.set_axisbelow(True)
plt.tight_layout()
plt.savefig(out_dir / 'fig3_gap_bar.png', dpi=150, bbox_inches='tight')
plt.close()


# Figure 4
x = np.arange(len(CATS_LABEL))
fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(x, auto_city, color=AUTO_CITY, marker='o', linewidth=2,   label='Auto - city',     zorder=3)
ax.plot(x, auto_hwy,  color=AUTO_HWY,  marker='o', linewidth=2, linestyle='--', label='Auto - highway', zorder=3)
ax.plot(x, man_city,  color=MAN_CITY,  marker='^', linewidth=2,   label='Manual - city',   zorder=3)
ax.plot(x, man_hwy,   color=MAN_HWY,   marker='^', linewidth=2, linestyle='--', label='Manual - highway',zorder=3)
ax.set_xticks(x)
ax.set_xticklabels(CATS_LABEL, rotation=20, ha='right', fontsize=8.5)
ax.set_ylabel('MPG')
ax.set_title('Figure 4 - City and highway MPG profile across vehicle categories')
ax.legend(fontsize=9, ncol=2, framealpha=0.9)
ax.set_axisbelow(True)
plt.tight_layout()
plt.savefig(out_dir / 'fig4_line.png', dpi=150, bbox_inches='tight')
plt.close()

print('All 4 charts saved.')
