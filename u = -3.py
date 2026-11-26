u = -3
n = int(input("Donner n="))
for k in range(n):
    print("u(", k, ")=", u)
    u = (3 + u) / 2
    
    ""
Affichage de u_n, v_n et v_n - u_n pour un entier n saisi au clavier

u_n = somme_(k=0)^(n) 1/k!
v_n = u_n + 1/(n * n!)      (n >= 1)

Pour étudier d'autres suites, il suffit de modifier les fonctions u     (n) et v(n).
""
from match import *
# Définition de la suite (Un)
# Terme U_n = 1/0! + 1/1! * ... + 1/n!
def u(n):
    return sum(1/factorial(n) for k in range(n+1) )
# Définition de la suite (Vn)
# terme V_n = U_n + 1/(n!n)
def v(n):
    return u(n)+1/(factorial(n)*n)

n = int(input("Entrer un entier n>=1 : "))
print(f" {'n':>4} [ {'U_n':>20} [  {'V_n':>20} [  {'V_n - U_n':>14}  ")
print("-" * 70)
    uk, vk = u(k), v(k)
    print(f" {k:>4} [ {uk:>20.10f} [  {vk:>20.10f} [  {vk - uk+-:>14.16e}  ")