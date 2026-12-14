import copy
from idlelib.debugobj_r import remote_object_tree_item

import networkx as nx

from database.dao import DAO
from model.rotte import Rotte


class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        self.G=nx.Graph()
        self._lista_magazzini=[]
        self._dizionario_magazzini={}
        self._lista_rotte=[]
        self._peso_minimo=float('inf')
        self._percorso_minimo=[]
        self.soglia=0

        self._dizionario_rotte={}
        self._fattore_strada={
            'autostrada':1.0,
            'statale':1.5,
            'sterrata':2.0
        }


    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        self.G.clear()
        self._dizionario_magazzini.clear()
        self._dizionario_rotte.clear()
        self._lista_magazzini=[]
        self._lista_rotte=[]
        if len(self.G)==0:
            self._lista_magazzini=DAO.get_magazzini_by_soglia(year)
            for magazzini in self._lista_magazzini:
                self._dizionario_magazzini[magazzini.id] = magazzini
            self.G.add_nodes_from(self._lista_magazzini)
            self._lista_rotte=DAO.get_rotte(year)
            for rotte in self._lista_rotte:
                self._dizionario_rotte[rotte.id] = rotte
                if rotte.tipo_strada=='statale':
                    peso=round(float(rotte.distanza)*self._fattore_strada['statale'],2)
                    self.G.add_edge(self._dizionario_magazzini[rotte.id_magazzino1], self._dizionario_magazzini[rotte.id_magazzino2], weight=peso)
                elif rotte.tipo_strada=='sterrata':
                    peso=round(float(rotte.distanza)*self._fattore_strada['sterrata'],2)
                    self.G.add_edge(self._dizionario_magazzini[rotte.id_magazzino1], self._dizionario_magazzini[rotte.id_magazzino2], weight=peso)
                else:
                    peso=round(float(rotte.distanza)*self._fattore_strada['autostrada'],2)
                    self.G.add_edge(self._dizionario_magazzini[rotte.id_magazzino1], self._dizionario_magazzini[rotte.id_magazzino2], weight=peso)

    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        lista_pesi=[]
        if self.G is None or self.G.number_of_edges()==0:
            return None,None
        else:
            for u,v,peso in self.G.edges(data=True):
                lista_pesi.append(peso['weight'])
            return min(lista_pesi), max(lista_pesi)




    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        if self.G is None or self.G.number_of_edges()==0:
            return None,None
        else:
            minori=0
            maggiori=0
            for u,v,peso in self.G.edges(data=True):
                if peso['weight']<soglia:
                    minori+=1
                elif peso['weight']>soglia:
                    maggiori+=1
            return minori, maggiori

    """Implementare la parte di ricerca del cammino minimo"""
    def calcola_percorso_minimo(self,soglia):
        self._percorso_minimo=[]
        self._peso_minimo=float('inf')
        parziale=[]
        peso_attuale=0
        for magazzino in self.G.nodes():
            if magazzino not in parziale:
                parziale.append(magazzino)
                self.ricorsione(parziale,soglia,peso_attuale)
                parziale.pop()
        return self._percorso_minimo,self._peso_minimo
    def ricorsione(self,parziale,soglia,peso_attuale):
        if peso_attuale>=self._peso_minimo:
            return
        if len(parziale)>=3:
           self._peso_minimo=peso_attuale
           self._percorso_minimo=list(parziale)
        for vicini in self.G.neighbors(parziale[-1]):
            if vicini not in parziale:
                peso = self.G[parziale[-1]][vicini]['weight']
                parziale.append(vicini)
                if self.verifica_vincoli(soglia,parziale):
                    self.ricorsione(parziale,soglia,peso_attuale + peso)
                parziale.pop()
    def calcola_peso(self,parziale):
        peso=0
        for i in range(len(parziale)-1):
            a=parziale[i]
            b=parziale[i+1]
            peso+=self.G[a][b]['weight']
        return peso
    def verifica_vincoli(self,soglia,parziale):
        a = parziale[-2]
        b = parziale[-1]
        peso = self.G[a][b]['weight']
        if peso>soglia:
            pass
        else:
            return False
        return True
    def calcola_percorso_minimo_nx(self,soglia):
        self.soglia=0
        self.soglia=soglia
        self.percorso_minimo=[]
        self.peso_minimo=float('inf')
        percorsi=dict(nx.shortest_path(self.G,weight=self.calcola_peso_nx))
        for sorgente,dizionario_destinazione in percorsi.items():
            for destinazione,nodi in dizionario_destinazione.items():
                if len(nodi)>=3:
                    peso_attuale=nx.path_weight(self.G,nodi,weight='weight')
                    if peso_attuale<self.peso_minimo:
                        self.peso_minimo=peso_attuale
                        self.percorso_minimo=list(nodi)
        return self.percorso_minimo,self.peso_minimo
    def calcola_peso_nx(self,u,v,peso):
        if peso['weight']<=self.soglia:
            return None
        return peso['weight']



