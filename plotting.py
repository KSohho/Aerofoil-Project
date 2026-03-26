
import numpy as np
import matplotlib.pyplot as plt


def load_dat_airfoil(filepath):
    coords = np.loadtxt(filepath, skiprows=1)
    return coords[:, 0], coords[:, 1]


foil1 = r"C:\Users\yheng\Documents\Aerofoil1.dat"
foil2 = r"C:\Users\yheng\Documents\Aerofoil2.dat"
foil3 = r"C:\Users\yheng\Documents\Aerofoils\NASA0412.dat"
foil4 = r"C:\Users\yheng\Documents\Aerofoils\NASA0714.dat"


x1, y1 = load_dat_airfoil(foil1)
x2, y2 = load_dat_airfoil(foil2)
x3, y3 = load_dat_airfoil(foil3)
x4, y4 = load_dat_airfoil(foil4)


all_x = np.concatenate([x1, x2, x3, x4])
all_y = np.concatenate([y1, y2, y3, y4])

x_min, x_max = np.min(all_x), np.max(all_x)
y_min, y_max = np.min(all_y), np.max(all_y)


x_margin = 0.02 * (x_max - x_min)
y_margin = 0.10 * (y_max - y_min)

x_limits = (x_min - x_margin, x_max + x_margin)
y_limits = (y_min - y_margin, y_max + y_margin)


fig, axes = plt.subplots(3, 3, figsize=(15, 12))
axes = axes.flatten()


axes[0].plot(x1, y1)
axes[0].set_title("Aerofoil1")
axes[0].set_xlabel("x/c")
axes[0].set_ylabel("y/c")
axes[0].grid(True)
axes[0].set_aspect("equal", adjustable="box")
axes[0].set_xlim(x_limits)
axes[0].set_ylim(y_limits)


axes[1].plot(x2, y2)
axes[1].set_title("Aerofoil2")
axes[1].set_xlabel("x/c")
axes[1].set_ylabel("y/c")
axes[1].grid(True)
axes[1].set_aspect("equal", adjustable="box")
axes[1].set_xlim(x_limits)
axes[1].set_ylim(y_limits)


axes[2].plot(x3, y3)
axes[2].set_title("NASA SC(2)-0412")
axes[2].set_xlabel("x/c")
axes[2].set_ylabel("y/c")
axes[2].grid(True)
axes[2].set_aspect("equal", adjustable="box")
axes[2].set_xlim(x_limits)
axes[2].set_ylim(y_limits)


axes[3].plot(x4, y4)
axes[3].set_title("NASA SC(2)-0714")
axes[3].set_xlabel("x/c")
axes[3].set_ylabel("y/c")
axes[3].grid(True)
axes[3].set_aspect("equal", adjustable="box")
axes[3].set_xlim(x_limits)
axes[3].set_ylim(y_limits)


axes[4].plot(x1, y1, label="Aerofoil1")
axes[4].plot(x2, y2, label="Aerofoil2")
axes[4].set_title("Custom Airfoils Overlap")
axes[4].set_xlabel("x/c")
axes[4].set_ylabel("y/c")
axes[4].grid(True)
axes[4].set_aspect("equal", adjustable="box")
axes[4].set_xlim(x_limits)
axes[4].set_ylim(y_limits)


axes[5].plot(x3, y3, label="SC(2)-0412")
axes[5].plot(x4, y4, label="SC(2)-0714")
axes[5].set_title("NASA Airfoils Overlap")
axes[5].set_xlabel("x/c")
axes[5].set_ylabel("y/c")
axes[5].grid(True)
axes[5].set_aspect("equal", adjustable="box")
axes[5].set_xlim(x_limits)
axes[5].set_ylim(y_limits)


axes[6].plot(x1, y1, label="Aerofoil1")
axes[6].plot(x2, y2, label="Aerofoil2")
axes[6].plot(x3, y3, label="SC(2)-0412")
axes[6].plot(x4, y4, label="SC(2)-0714")
axes[6].set_title("All 4 Airfoils Overlap")
axes[6].set_xlabel("x/c")
axes[6].set_ylabel("y/c")
axes[6].grid(True)
axes[6].set_aspect("equal", adjustable="box")
axes[6].set_xlim(x_limits)
axes[6].set_ylim(y_limits)


axes[7].axis("off")
axes[8].axis("off")

plt.tight_layout()
plt.show()