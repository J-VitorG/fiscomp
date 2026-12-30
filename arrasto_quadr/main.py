import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

m, g, k = 1, 9.81, 1
vt = np.sqrt(m*g/k)
T = vt/g
print(vt)
def derivs(t,y):
    x, v = y

    dxdt = v
    dvdt = g -k/m*v*abs(v)

    return dxdt, dvdt

def velocidade_terminal(t, y):
    x, v = y
    return y[1] - vt

sol = solve_ivp(derivs, (0, 10*T), (0,0), maxstep=T/10, events=velocidade_terminal)

print(sol.y[1])