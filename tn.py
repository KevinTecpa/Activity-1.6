"""
 Ejemplos vistos en clase:
import matplotlib.pyplot as plt
import numpy as np
import scipy.stats as stats
x = np.linspace(-2, 2, 1000)
plt.plot(x,stats.norm.pdf(x),color="red")
plt.plot(x,stats.t.pdf(x,4),color="blue")
plt.plot(x,stats.t.pdf(x,30))
plt.grid()
"""
#Inciso a) con nu = 4
import scipy.stats as stats
nu = 4   # grados de libertad
P = 1 - stats.t.cdf(5, nu)
print(P)

#Inciso b) 
import scipy.stats as stats

nu = 4  # grados de libertad
P = stats.t.cdf(2, nu) - stats.t.cdf(1, nu)
print(P)

#Inciso c)
import scipy.stats as stats

stats.t.ppf(1 - 0.02, 5)

#Inciso d)
from scipy.stats import norm

x = norm.ppf(0.03)
#se cambio P(Z>y)=0.02 ---> P(Z<y)=0.98
y = norm.ppf(0.98)

2*y - x
