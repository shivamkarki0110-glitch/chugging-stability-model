import math
from wenzel_szuch import *
import matplotlib.pyplot as plt

def disc_residence_time(R, h, rho, mdot):
    V = math.pi*(R**2)*h
    return rho*V/mdot

def jet_velocity(mdot, rho, N, d):
    A_hole = (math.pi*d**2)/4
    mdot_hole = mdot/N
    return mdot_hole/(rho*A_hole)

def half_vapor_length(eps, r, v, pc):
    T, T_cr = 90, 154.6       # LOX temperature, critical temperature (K)
    M = 32                    # molecular weight (g/mol)
    H = 2.14e5                # heat of vaporization (J/kg)

    liquid = (1 - T/T_cr)**0.4 * (M/100)**0.35 * (H/3.26e5)**0.8
    drop = (r / 7.62e-5) ** 1.45              # radius factor
    speed = (v/30.5)**0.75             # velocity factor
    pressure = (pc/2.07e6)**0.66       # pressure factor
    return 0.0699 * eps**0.44 * liquid * drop * speed / pressure

def evaporation_delay(eps, r, v, pc):
    return half_vapor_length(eps, r, v, pc)/v

def cstar_slope(c_low, c_high, dMR):
    return (c_high - c_low)/dMR

theta1 = disc_residence_time(0.1015, 0.0127, 0.433, 0.1814 + 0.08146)
print("theta =", theta1)

theta2 = disc_residence_time(0.1015, 0.0127, 0.843, 0.3628 + 0.0544)
print("theta =", theta2)

v_chug = jet_velocity(0.1814, 1142, 48, 0.0007112)
v_stable = jet_velocity(0.3628, 1142, 48, 0.0007112)
print("v_chug =", v_chug)
print("v_stable =", v_stable)

print("check =", half_vapor_length(1, 7.62e-5, 30.5, 2.07e6))

r_any = 5e-5          # placeholder, cancels in the ratio
eps_any = 10          # placeholder, cancels in the ratio

sv_chug = evaporation_delay(eps_any, r_any, v_chug, 1.203e6)
sv_stable = evaporation_delay(eps_any, r_any, v_stable, 1.532e6)
ratio = sv_chug / sv_stable

print("ratio =", ratio)
print("estimated chugging sigma_v =", 0.819 * ratio, "ms")

slope_chug = cstar_slope(2526.0, 2531.5, 0.2)
slope_stable = cstar_slope(2255.3, 2237.6, 0.2)
print("slopes =", slope_chug, slope_stable)

# chugging point
MR = Ox_fuel_ratio(0.1814, 0.08146)
X_bar = oxidizer_gain(MR, 2529.1, slope_chug, 0.5)
F_bar = fuel_gain(MR, 2529.1, slope_chug, 1.0)
for tau_o in [0.0017, 0.00122]:
    f, L_cross = find_crossing(X_bar, F_bar, 0.09, 2.72, tau_o, 0.000081, theta1)
    if L_cross < -1:
        verdict = "chugging"
    else:
        verdict = "stable"
    print(tau_o, f, L_cross, verdict)

# stable point
MR_s = Ox_fuel_ratio(0.3628, 0.0544)
X_s = oxidizer_gain(MR_s, 2245.2, slope_stable, 0.5)
F_s = fuel_gain(MR_s, 2245.2, slope_stable, 1.0)
f_s, L_s = find_crossing(X_s, F_s, 0.29, 0.55, 0.0009, 0.000081, theta2)
if L_s < -1:
    verdict = "chugging"
else:
    verdict = "stable"
print("stable point:", f_s, L_s, verdict)

# sweep LOX injector stiffness at the chugging point
stiffness = [i/100 for i in range(5, 51)]      # 0.05 to 0.50

for tau_o in [0.0017, 0.00122]:
    L_values = []
    for dpo in stiffness:
        f, L_cross = find_crossing(X_bar, F_bar, dpo, 2.72, tau_o, 0.000081, theta1)       # which input is now dpo?
        L_values.append(L_cross)                   # what do we want to plot?
    plt.plot(stiffness, L_values, label=f"tau_o = {tau_o*1000:.2f} ms")

plt.axhline(-1, color="black", linestyle="--", label="stability limit")
plt.axvline(0.25, color="gray", linestyle=":", label="Heidmann, about 0.25")
plt.xlabel("LOX injector stiffness, dp/pc")
plt.ylabel("L at crossing")
plt.legend()
plt.savefig("heidmann_stability.png", dpi=200)
plt.show()