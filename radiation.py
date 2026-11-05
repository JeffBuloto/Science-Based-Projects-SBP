import matplotlib.pyplot as plt
import numpy as np
from dataclasses import dataclas
from abc import ABC, abstractmethod

#DADOS PARA O CALCULO O DECAIMENTO
A = int(input("Insira o numero de massa inicial:  ")) 
B = int(input("Insira o numero de massa final:   "))

#=========================================================#
#MEIA VIDA DO ATOMO

@dataclass(frozen=True)
class: Nuclideo
  ZAtom: int
  AMassa: int
  meia_vida_s: float | None = None

  @property
  def N(self): return self.A - self.Z
#=======================================================#
# FENOMENO DO DECAIMENTO

class Decaimento(ABC):
  @abstractmethod
  def aplicar(self, n: Nuclideo) -> Nuclieo: ...

class DecaimentoAlfa(Decaimento):
    def aplicar(self, n):
        return Nuclideo(n.Z - 2, n.A -4)
class Cadeia:
  def__init__(self, inicial: Nuclideo, final_A: int): ...
  def passsos(sellf): ...         #Listagem dos Nucideos
  def grafo(self): ...            #networkx.DiGraph  


#====================================================#
#CALCULO DO DECAIMENTO

(A - M) / 4

x = [294, 270, 250, 220, 200, 180 , 150, 130, 120, 110, 100]
y = [145, 135, 125, 115, 110, 105, 100,]

#====================================================#

#IMPRESSAO DO GRAFICO A SER GERADO

plt.title("Comportamento do decaimento de particulas alfa")
plt.xlabel("Eixo x")
plt.ylabel("Eixo y")
plt.grid(True)
plt.show
#=========================================================#







