import math
import cmath

def Ox_fuel_ratio(oxidizer, fuel):
    mr_ratio = oxidizer/fuel
    return mr_ratio

def oxidizer_gain(MR,cstar,dcstar_dMR, a):
    flow_share = MR / (MR+1)
    mixture_effect = (MR/cstar) *dcstar_dMR
    X_bar = a *(flow_share + mixture_effect)
    return X_bar

def fuel_gain(MR,cstar,dcstar_dMR, b):
    flow_share = 1/(MR+1)
    mixture_effect = (MR/cstar) *dcstar_dMR
    F_bar = b *(flow_share - mixture_effect)
    return F_bar

def delay(freq,tau):
    omega = 2*cmath.pi*freq
    s = 1j*omega
    delay = cmath.exp(-s*tau)
    return delay

def chamber(freq,theta):
    omega = 2*cmath.pi*freq
    s = 1j*omega
    chamber = 1/(theta*s+1)
    return chamber

def open_loop(freq, X_bar, F_bar, dpo_ratio, dpf_ratio, tau_o, tau_f, theta):
    ox_term = X_bar/(dpo_ratio)*delay(freq, tau_o)
    fuel_term = F_bar/(dpf_ratio)*delay(freq, tau_f)
    return chamber(freq, theta)*(ox_term + fuel_term)

def find_crossing(X_bar, F_bar, dpo_ratio, dpf_ratio, tau_o, tau_f, theta):
    for f in range(1, 1000):
        L1 = open_loop(f, X_bar, F_bar, dpo_ratio, dpf_ratio, tau_o, tau_f, theta)
        L2 = open_loop(f+1,X_bar, F_bar, dpo_ratio, dpf_ratio, tau_o, tau_f, theta)
        if L1.imag < 0 and L2.imag >= 0:
            return f, L1.real

def neutral_point(freq, X_bar, F_bar, tau_o, tau_f, theta):
    omega = 2 * math.pi * freq
    ox_ratio = X_bar * math.sin(omega*(tau_o - tau_f)) / (math.sin(omega*tau_f) + theta*omega*math.cos(omega*tau_f))
    fuel_ratio = F_bar * math.sin(omega*(tau_f - tau_o)) / (math.sin(omega*tau_o) + theta*omega*math.cos(omega*tau_o))
    return ox_ratio, fuel_ratio

def residence_time(D, Dt, L, L_conv, p, T, M, mdot):
    R = 8.314
    V_cyl = math.pi/4 * D**2 * L
    V_cone = cmath.pi/12 *L_conv * (D**2 + D*Dt + Dt**2)
    rho = p*M/(R*T)
    return rho * (V_cyl + V_cone) /mdot
