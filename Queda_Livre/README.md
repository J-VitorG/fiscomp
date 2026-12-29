# Queda de Pequenas partículas na atmosfera
![EDO](edo.png)

A equação apresentada foi resolvida numericamente pela função solve_ivp do scipy, o intervalo de integração adotado foram os primeiros 10s de queda e o passo máximo de integração adotado foi um centésimo do período de integração. Como se trata de um problema de condições iniciais de 2° ordem, é necessário fornecer duas condições iniciais do sistema, sua posição e velocidade iniciais, considera-se que a partícula parte da origem do sistema de coordenadas com velocidade nula.

**Gráfico 1:** Solução numérica e analítica  

![Gráfico de queda livre](quedaLivre_small.png)

A solução dessa equação pode ser dividida em 3 regimes:

* Regime de queda livre parcial ($|v| < 1$): Nas primeiras frações de segundo do movimento, o módulo da velocidade é pequeno, isso implica que o módulo da força de arrasto do ar é desprezível em relação ao próprio peso do objeto. Nesse regime o movimento do objeto é quase indistinguível de uma queda livre.
* Regime transitório ($|v| < \frac{g}{γ}$): Estágio do movimento onde ambas as forças atuam de maneira significativa no movimento. É um regime marcado por uma aceleração cada vez menos intensa até que seja atingido uma velocidade limite.
* Regime terminal ($|v| = \frac{g}{γ}$): Quando a partícula atinge sua velocidade terminal implica que |Far| = |P|, a aceleração da partícula é nula e ela passa a cair com velocidade constante.

