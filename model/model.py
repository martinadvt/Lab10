from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None #diz id -> Filiale
        self._edges = None #lista dei Collegamenti sopra la soglia
        self.G = nx.Graph() #grafo semplice non orientato
        self._dao = DAO() #creo l'oggetto DAO una volta sola e lo riuso in tutti i metodi

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        #nodi
        self.G.clear() #svuoto il grafo, altrimenti restano gli archi delle analisi precedenti
        self._nodes = self._dao.dati_filiali()
        self.G.add_nodes_from(self._nodes.values()) #tutte le filiali diventano nodi, anche quelle senza archi

        #archi
        self._edges = self._dao.get_collegamenti(threshold)
        for coll in self._edges:
            #uso il diz per passare dagli id agli oggetti Filiale, il peso è l'importo medio
            self.G.add_edge(self._nodes[coll.id_A], self._nodes[coll.id_B], weight=coll.val_medio)
        #la soglia è gia applicata dalla query con HAVING, quindi non serve aggiungere altro
        # TODO

    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        num_collegamenti=self.G.number_of_edges()
        return num_collegamenti
        # TODO

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        num_filiali=self.G.number_of_nodes()
        return num_filiali
        # TODO

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        collegamenti_pesati=self.G.edges(data=True) #con data=True ogni arco è (u, v, {'weight': ...})
        return collegamenti_pesati
        # TODO
