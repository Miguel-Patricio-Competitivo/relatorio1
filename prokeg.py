
import numpy as np
import matplotlib.pyplot as plt

# Constantes
e0 = 8.854e-12
S = 0.283 * 0.283


# MONTAGEM I - Distância constante


d = 0.10

V = np.array([0, 25, 50, 75, 100, 150, 200, 250])

E_exp = np.array([0, 0.28, 0.57, 0.85, 1.14,
                  1.70, 2.29, 2.87])

# Valores teóricos
E_teorico = (V / d) / 1000
C = e0 * S / d
W = (C * V**2) / 2

print("MONTAGEM I")
print("V(V) | E_teo(kV/m) | E_exp(kV/m) | C(pF) | W(nJ)")

for i in range(len(V)):
    print(f"{V[i]:3} | {E_teorico[i]:.3f} | "
          f"{E_exp[i]:.3f} | {C*1e12:.3f} | "
          f"{W[i]*1e9:.3f}")

# Curva teórica contínua
V_curva = np.linspace(0, 250, 500)
E_curva = (V_curva / d) / 1000

# Gráfico 1
plt.figure(figsize=(8, 5))

plt.plot(V_curva, E_curva, label="Teórico")
plt.scatter(V, E_exp, label="Experimental")

plt.xlabel("Diferença de potencial (V)")
plt.ylabel("Campo elétrico (kV/m)")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig("grafico_1.png", dpi=300)
plt.show()


# MONTAGEM II - Tensão constante


V = 200

d_cm = np.array([2, 4, 6, 8, 10, 12, 14,
                 16, 18, 20])

d = d_cm / 100

E_exp = np.array([10.81, 6.27, 3.96, 3.00,
                  2.29, 1.85, 1.60, 1.36,
                  1.04, 0.89])

# Valores teóricos
E_teorico = (V / d) / 1000
C = e0 * S / d
W = (C * V**2) / 2

print("\nMONTAGEM II")
print("d(cm) | E_teo(kV/m) | E_exp(kV/m) | C(pF) | W(nJ)")

for i in range(len(d_cm)):
    print(f"{d_cm[i]:3} | {E_teorico[i]:.3f} | "
          f"{E_exp[i]:.3f} | {C[i]*1e12:.3f} | "
          f"{W[i]*1e9:.3f}")

# Curva teórica contínua
d_curva = np.linspace(2, 20, 500)
E_curva = (V / (d_curva / 100)) / 1000

# Gráfico 2
plt.figure(figsize=(8, 5))

plt.plot(d_curva, E_curva, label="Teórico")
plt.scatter(d_cm, E_exp, label="Experimental")

plt.xlabel("Distância entre as placas (cm)")
plt.ylabel("Campo elétrico (kV/m)")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig("grafico_2.png", dpi=300)
plt.show()
