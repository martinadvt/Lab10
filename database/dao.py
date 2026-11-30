#from mysql.connector import cursor, non necessario
from database.DB_connect import DBConnect
from model.filiale import Filiale
from model.collegamento import Collegamento

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """

    def dati_filiali(self): #metodo per prendere i nodi
        conn = DBConnect.get_connection() #prendo una connessione dal pool
        if conn is None: #se la connessione fallisce esco subito
            print("Errore di connessione")
            return None

        cursor = conn.cursor(dictionary=True)  #senza dictionary=True il cursore restituisce tuple e non dizionari
        try:
            #prendo tutte le colonne perchè la dataclass Filiale vuole tutti i 7 campi
            query = """SELECT *
                    FROM filiale
                """
            cursor.execute(query)
            filiali_per_id = {} #uso un diz perchè nel model dovrò passare dall'id all'oggetto Filiale
            for riga in cursor:
                filiale = Filiale(**riga) #i nomi delle colonne coincidono con i campi della dataclass
                filiali_per_id[riga["id"]] = filiale #salvo la filiale usando il suo id come chiave
            return filiali_per_id

        finally: #chiudo sempre cursore e connessione, anche in caso di errore
            cursor.close()
            conn.close()


    def get_collegamenti(self,soglia): #metodo per prendere gli archi
        conn = DBConnect.get_connection() #prendo una connessione dal pool
        if conn is None: #se la connessione fallisce esco subito
            print("Errore di connessione")
            return None
        cursor = conn.cursor(dictionary=True) #così posso leggere le righe per nome (riga["id_A"])
        try:
            #LEAST e GREATEST trasformano A->B e B->A nella stessa coppia, così la GROUP BY le unisce
            #il WHERE esclude i bonifici da una filiale a se stessa (il grafo deve essere semplice)
            #l'HAVING tiene solo i collegamenti con importo medio >= soglia
            query= """SELECT LEAST(id_filiale_origine, id_filiale_destinazione) AS id_A,
                        GREATEST(id_filiale_origine, id_filiale_destinazione) AS id_B,
                        AVG(importo) AS val_medio
                        FROM bonifico
                        WHERE id_filiale_origine <> id_filiale_destinazione
                        GROUP BY id_A, id_B
                        HAVING val_medio >= %s
            """
            cursor.execute(query, (soglia,)) #la soglia prende il posto di %s
            risultato = []  #creo una lista e non un diz perchè con questi dati non dovrò mai cercare nulla, devo solo scorrerli
            for riga in cursor:
                risultato.append(Collegamento(riga["id_A"], riga["id_B"], riga["val_medio"])) #un Collegamento per ogni coppia di filiali
            return risultato

        finally: #chiudo sempre cursore e connessione, anche in caso di errore
            cursor.close()
            conn.close()

    # TODO