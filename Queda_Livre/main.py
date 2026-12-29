from scipy.integrate import solve_ivp
import numpy as np
import matplotlib.pyplot as plt


def derivs(t, y):
    # Modelagem do sistema pela equação diferencial
    # y representa o vetor das varíaveis de estado que tem duas coordenadas
    x, v = y

    dxdt = v
    dvdt = -rho*v/m + g

    return dxdt, dvdt
# fornecendo os parâmetros relevantes para a solução númerica
m, g, rho = 1e-6, 9.81, 6*np.pi*1.81e-5*1e-3

# Solução Analítica, referência para a solução númerica
def solucao(t, gama, y0, v0):
    return y0 + (v0/gama - g/gama**2)*(1-np.exp(-gama*t)) + g*t/gama

# solução numérica, forncemos: equação, intervalo de integração, condicões iniciais 
# Opcionais: Passo máximo de integração, eventos (identifica certos eventos de interesse e armazena num vetor próprio)
# dense_output (permite que a solução seja calculada em instantes arbitrários)
sol = solve_ivp(derivs, (0, 10), (0,0), max_step=1/10, dense_output=True)

#Área de plotagem do gráfico
plt.title("Posição X Tempo")
plt.xlabel('Tempo (s)')
plt.ylabel('Posição (m)')
plt.plot(sol.t, solucao(sol.t, rho/m, 0, 0), label='Solução Analítica', color='orange')
plt.plot(sol.t, sol.y[0],'.', label='Solução Numérica')
plt.legend()
plt.show()