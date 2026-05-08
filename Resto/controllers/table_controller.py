from Models.table_resto import TableResto

class TableController:
    def __init__(self, db):
        self.db = db
    
    def add_table(self, numero, capacite):
        try:
            table = TableResto(numero, capacite, False, self.db)
            table.save()
            return True
        except Exception as e:
            print(f"Erreur ajout table: {e}")
            return False
    
    def get_all_tables(self):
        return TableResto.get_all(self.db)
    
    def get_table(self, numero):
        return TableResto.get_by_numero(self.db, numero)
    
    def occuper_table(self, numero):
        try:
            table = TableResto.get_by_numero(self.db, numero)
            if table and not table.occupee:
                table.placer_clients()
                return True
            return False
        except Exception as e:
            print(f"Erreur occupation table: {e}")
            return False
    
    def liberer_table(self, numero):
        try:
            table = TableResto.get_by_numero(self.db, numero)
            if table and table.occupee:
                table.liberer()
                return True
            return False
        except Exception as e:
            print(f"Erreur libération table: {e}")
            return False
    
    def delete_table(self, numero):
        try:
            table = TableResto.get_by_numero(self.db, numero)
            if table:
                table.delete()
                return True
            return False
        except Exception as e:
            print(f"Erreur suppression: {e}")
            return False
    
    def trouver_table_libre(self, nombre_personnes):
        tables = self.get_all_tables()
        for table in tables:
            if table.peut_accueillir(nombre_personnes):
                return table
        return None