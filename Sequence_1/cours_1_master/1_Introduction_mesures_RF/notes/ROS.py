import numpy as np
import matplotlib.pyplot as plt

# Paramètres
f = np.linspace(1e9, 20e9, 500)
Z0_gen = 50.0  
Zc = 60.0       # Si Zc = 50, vous devriez voir des variations car Zc != Z_load
Z_load = 75.0   
L = 1.0         
v = 3e8         

# Calcul de la constante de phase beta
beta = 2 * np.pi * f / v

# L'erreur classique est de ne pas faire varier Z_in avec la fréquence.
# Voici la formule correcte avec la dépendance en fréquence :
# Z_in = Zc * (Z_load + j*Zc*tan(beta*L)) / (Zc + j*Z_load*tan(beta*L))

num = Z_load + 1j * Zc * np.tan(beta * L)
den = Zc + 1j * Z_load * np.tan(beta * L)
Z_in = Zc * (num / den)

# Calcul du S11
Gamma = (Z_in - Z0_gen) / (Z_in + Z0_gen)
s11_db = 20 * np.log10(np.abs(Gamma))

plt.plot(f/1e9, s11_db)
plt.title("S11 avec cordon 50 Ohms et Charge 75 Ohms")
plt.show()