from pygments.lexers import data

from model.model import Model

model=Model()

model.build_weighted_graph(2000)
percorso=dict(model.calcola_percorso_minimo_nx(40))
print(percorso)
for el1,el2 in percorso.items():
    for el in el2:
        print(el)