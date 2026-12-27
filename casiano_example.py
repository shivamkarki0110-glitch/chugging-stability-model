import matplotlib.pyplot as plt
from wenzel_szuch import *

MR = Ox_fuel_ratio(7.5, 8.9)
X_bar = oxidizer_gain(MR, 6717, 1980, 0.5)
F_bar = fuel_gain(MR, 6717, 1980, 1.0)
print(X_bar / 0.5 + F_bar / 1.0)

dpo_ratio = 242/1246     # oxidizer injector drop / chamber pressure
dpf_ratio = 559/1246     # fuel injector drop / chamber pressure
tau_o = 0.002            # s
tau_f = 0.0003           # s
theta = residence_time(0.0889, 0.0478, 0.3785, 0.0681, 8.591e6, 866.7, 0.003715, 7.439)
print("theta =", theta)

for f in [0, 100, 200, 300]:
    L = open_loop(f, X_bar, F_bar, dpo_ratio, dpf_ratio, tau_o, tau_f, theta)
    print(f, L, abs(L))

f_cross, L_cross = find_crossing(X_bar, F_bar, dpo_ratio, dpf_ratio, tau_o, tau_f, theta)
print(f_cross, L_cross)

for ratio in [0.20, 0.18, 0.16, 0.14, 0.12, 0.10]:
    f_cross, L_cross = find_crossing(X_bar, F_bar, ratio, dpf_ratio, tau_o, tau_f, theta)
    print(ratio, f_cross, round(L_cross, 3))

print(neutral_point(188, X_bar, F_bar, tau_o, tau_f, theta))

ox_points = []
fuel_points = []

for f in range(1, 1000):
    ox, fuel = neutral_point(f, X_bar, F_bar, tau_o, tau_f, theta)
    if 0 < ox < 0.5 and 0 < fuel < 0.5:
        ox_points.append(ox)
        fuel_points.append(fuel)

plt.plot(ox_points, fuel_points, ".", label="Neutral stability")
plt.plot(dpo_ratio, dpf_ratio, "ro", label="Operating point")
plt.xlabel("Oxidizer pressure drop / chamber pressure")
plt.ylabel("Fuel pressure drop / chamber pressure")
plt.legend()
plt.savefig("stability_map.png")
plt.show()
