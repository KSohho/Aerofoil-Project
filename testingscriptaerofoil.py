import numpy as np
import matplotlib.pyplot as plt
import neuralfoil as nf

def NF(filepath, alpha_deg, Re):
    return nf.get_aero_from_dat_file(
        filename=filepath,
        alpha=alpha_deg,
        Re=Re,
        model_size="xlarge"
    )

foil = r"C:\Users\yheng\Documents\Aerofoils\NASA0412.dat"
foil_name = "NASA SC(2)-0412"

alpha_deg = np.linspace(0, 20, 21)
Re = 4.0e7

af = NF(foil, alpha_deg, Re)

CL = af["CL"]
CD = af["CD"]
CM = af["CM"]

plt.figure()
plt.plot(alpha_deg, CL, label=foil_name)
plt.xlabel("Angle of attack (deg)")
plt.ylabel("CL")
plt.title(f"Lift curve ({foil_name})")
plt.legend()
plt.grid(True)
plt.show()

plt.figure()
plt.plot(CD, CL, label=foil_name)
plt.xlabel("CD")
plt.ylabel("CL")
plt.title(f"Drag polar ({foil_name})")
plt.legend()
plt.grid(True)
plt.show()

plt.figure()
plt.plot(alpha_deg, CL / CD, label=foil_name)
plt.xlabel("Angle of attack (deg)")
plt.ylabel("L/D")
plt.title(f"Lift-to-drag ratio ({foil_name})")
plt.legend()
plt.grid(True)
plt.show()