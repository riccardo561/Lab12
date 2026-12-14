import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def handle_grafo(self, e):
        """Callback per il pulsante 'Crea Grafo'."""
        if getattr(self._model, "G", None) is None:
            return

        try:
            anno = int(self._view.txt_anno.value)
        except ValueError:
            self._view.show_alert("Inserisci un numero valido per l'anno.")
            return
        if anno < 1950 or anno > 2024:
            self._view.show_alert("Anno fuori intervallo (1950-2024).")
            return

        self._model.build_weighted_graph(anno)
        self._view.lista_visualizzazione_1.controls.clear()
        self._view.lista_visualizzazione_1.controls.append(
            ft.Text(f"Grafo calcolato: {self._model.G.number_of_nodes()} nodi, {self._model.G.number_of_edges()} archi")
        )
        min_p, max_p = self._model.get_edges_weight_min_max()
        if min_p is None:
            self._view.lista_visualizzazione_1.controls.append(ft.Text("Nessuna rotta fino all'anno indicato."))
        else:
            self._view.lista_visualizzazione_1.controls.append(ft.Text(f"Peso min: {min_p:.2f}, Peso max: {max_p:.2f}"))
        self._view.page.update()

    def handle_conta_archi(self, e):
        """Callback per il pulsante 'Conta Archi'."""
        if getattr(self._model, "G", None) is None:
            return

        try:
            soglia = float(self._view.txt_soglia.value)
        except ValueError:
            self._view.show_alert("Inserisci un numero valido per la soglia.")
            return

        min_p, max_p = self._model.get_edges_weight_min_max()
        if min_p is None:
            self._view.show_alert("Crea prima il grafo.")
            return
        if soglia < min_p or soglia > max_p:
            self._view.show_alert(f"Soglia fuori range ({min_p:.2f}-{max_p:.2f})")
            return

        minori, maggiori = self._model.count_edges_by_threshold(soglia)
        self._view.lista_visualizzazione_2.controls.clear()
        self._view.lista_visualizzazione_2.controls.append(ft.Text(f"Archi < {soglia}: {minori}, Archi > {soglia}: {maggiori}"))
        self._view.page.update()

    """Implementare la parte di ricerca del cammino minimo"""
    def handle_calcola_cammino_min(self,e):
        self._view.lista_visualizzazione_3.controls.clear()
        soglia = float(self._view.txt_soglia.value)
        self._model._percorso_minimo,self._model._peso_minimo=self._model.calcola_percorso_minimo(soglia)
        if not self._model._percorso_minimo:
            self._view.lista_visualizzazione_3.controls.append(
                ft.Text("Nessun cammino valido trovato (almeno 3 nodi e archi > soglia).")
            )
            self._view.page.update()
            return
        else:
            self._view.lista_visualizzazione_3.controls.append(ft.Text('Gli archi disponibili sono: '))
            for i in range(len(self._model._percorso_minimo)-1):
                nodo_1=self._model._percorso_minimo[i]
                nodo_2=self._model._percorso_minimo[i+1]
                self._view.lista_visualizzazione_3.controls.append(ft.Text(f'{nodo_1} --> {nodo_2} [peso: {self._model.G[nodo_1][nodo_2]['weight']:.2f}]'))
            self._view.page.update()
    def handle_calcola_cammino_min_nx(self,e):
        self._view.lista_visualizzazione_3.controls.clear()
        soglia = float(self._view.txt_soglia.value)
        percorso_minimo,peso_minimo=self._model.calcola_percorso_minimo_nx(soglia)
        if not percorso_minimo:
            self._view.lista_visualizzazione_3.controls.append(
                ft.Text("Nessun cammino valido trovato (almeno 3 nodi e archi > soglia).")
            )
            self._view.page.update()
            return
        else:
            self._view.lista_visualizzazione_3.controls.append(ft.Text('Gli archi disponibili sono: '))
            for i in range(len(percorso_minimo)-1):
                nodo_1=percorso_minimo[i]
                nodo_2=percorso_minimo[i+1]
                self._view.lista_visualizzazione_3.controls.append(ft.Text(f'{nodo_1} --> {nodo_2} [peso: {self._model.G[nodo_1][nodo_2]['weight']:.2f}]'))
            self._view.page.update()

