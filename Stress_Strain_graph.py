import numpy as np
import matplotlib.pyplot as plt

# Elastic region
strain_elastic = np.linspace(0, 0.02, 50)
stress_elastic = 200 * strain_elastic

# Plastic region
strain_plastic = np.linspace(0.02, 0.15, 120)
stress_plastic = 4 + 2*np.sqrt(strain_plastic - 0.02) 
+0.3*np.sin(20*strain_plastic)

# Necking / fracture region
strain_ultimate = np.linspace(0.15, 0.22, 60)
stress_ultimate = 6 - 20*(strain_ultimate - 0.15)**2

# Combine
strain = np.concatenate([strain_elastic, strain_plastic,
                          strain_ultimate])
stress = np.concatenate([stress_elastic, stress_plastic,
                          stress_ultimate])

# Key points
yield_x, yield_y = 0.02, 200 * 0.02
ultimate_x = 0.15
ultimate_y = max(stress)
fracture_x = 0.22
fracture_y = stress[-1]

# Plot
plt.figure(figsize=(9,5))
plt.plot(strain, stress, linewidth=2)

plt.scatter(yield_x, yield_y)
plt.scatter(ultimate_x, ultimate_y)
plt.scatter(fracture_x, fracture_y)

plt.text(0.008, 1.0, "Elastic Region")
plt.text(0.05, 4.2, "Plastic Region")
plt.text(0.16, 5.3, "Necking")

plt.title("Stress–Strain Curve (Recreated)")
plt.xlabel("Strain")
plt.ylabel("Stress")
plt.grid(True)

plt.show()