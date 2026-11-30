import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        testo = self._view.importo_medio_minimo.value #leggo il valore
        if testo is None or testo.strip() == "": #controllo
            self._view.show_alert("Inserire un importo")
            return
        try:
            soglia=float(testo) #provo a convertire il testo in numero
        except ValueError: #se non è un numero mostro l'alert e mi fermo
            self._view.show_alert("Inserire un valore numerico valido")
            return
        self._model.costruisci_grafo(soglia) #costruisco il grafo
        self._view.lista_visualizzazione.controls.clear() #svuoto la lista
        self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero di Filiali: {self._model.get_num_nodes()}")) #ogni ft.Text è una riga della ListView
        self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero di Collegamenti: {self._model.get_num_edges()}"))
        for i, (u,v,dati) in enumerate(self._model.get_all_edges(),start=1): #enumerate numera le righe da 1, (u,v,dati) spacchetta la tripla dell'arco
            self._view.lista_visualizzazione.controls.append(ft.Text(f"{i}) [{u} -> {v}] -- Importo medio per bonifico: € {dati['weight']:.2f}")) #:.2f stampa il peso con 2 decimali
        self._view.update() #senza update la lista cambia in memoria ma a schermo non si vede nulla
        # TODO
