# Movimento sob arrasto quadrático

Uma situação um pouco mais geral envolve o arrasto quadrático, regime onde a força de resistência do ar é proporcional à velocidade relativa do objeto ao ar:

$$\vec{F}_{Ar} = -kv^2\hat{v}$$  

**Diagrama de  Corpo Livre**  

![Diagrama de Corpo LIvre](dcl.jpg)  

A partir da 2° lei de Newton:

$$m\ddot{y} = mg - k\dot{y}^2$$  

Que também possuí solução analítica, todavia uma solução númerica é consideravelmente interessante. Visto as semelhanças dela com o problema trabalhado em [Queda Livre](../Queda_Livre/). Onde os mesmos 3 regimes podem ser observados, com a diferença sutil de que os regimes de *queda livre parcial* e *transitório* duram consideravelmente menos.

A solução do arrasto quadrático também atinge um regime linear, onde a velocidade terminal é:

$$ v_T = \sqrt{\frac{mg}{k}}$$

Considerando m = 1kg e k =  1 kg/m, a relação entre a força de arrasto e o peso ao longo do movimento é

**Gráfico 1:** Força de Arrasto X Velocidade  

![Gráfico comparativo peso e arrasto](peso_arrasto.png)  


