from database.DB_connect import DBConnect
from model.magazzino import Magazzino
from model.rotte import Rotte


class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """
    @staticmethod
    def get_magazzini_by_soglia(soglia):
        conn = DBConnect.get_connection()
        cursore = conn.cursor(dictionary=True)
        query = ''' SELECT DISTINCT m.*
                    FROM magazzino m ,rotta r 
                    WHERE ( m.id=r.id_magazzino1 OR m.id=r.id_magazzino2) AND r.anno<=%s
                    order by m.id'''
        result = []
        cursore.execute(query, (soglia,))
        for row in cursore:
            result.append(Magazzino(**row))
        cursore.close()
        conn.close()
        return result

    @staticmethod
    def get_rotte(soglia):
        conn = DBConnect.get_connection()
        cursore = conn.cursor(dictionary=True)
        query = ''' SELECT DISTINCT r.*
                    FROM magazzino m ,rotta r 
                    WHERE ( m.id=r.id_magazzino1 OR m.id=r.id_magazzino2) AND r.anno<=%s'''
        result = []
        cursore.execute(query,(soglia,))
        for row in cursore:
            result.append(Rotte(**row))
        cursore.close()
        conn.close()
        return result

