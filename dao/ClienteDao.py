from model import Cliente

SQL_SELECT_CLIENTE = 'SELECT * FROM cliente'
SQL_CLIENTE_ID = 'SELECT * FROM cliente WHERE id_cliente = %s'

SQL_INSERT_CLIENTE = ('INSERT INTO cliente ' '(nome_cliente, cel_cliente, data_nasc_cliente) ' 'VALUES (%s, %s, %s)')
SQL_UPDATE_CLIENTE = ('UPDATE cliente SET nome_cliente=%s, cel_cliente=%s, data_nasc_cliente=%s ' 'WHERE id_cliente=%s')

SQL_DELETE_CLIENTE = 'DELETE FROM cliente WHERE id_cliente=%s'

class Clientedao:

    def __init__(self, db):
        self.__db = db
    
    def salvar (self, cliente):
        cursor = self.__db.connection.cursor()
        
        if cliente.id_cliente is None:
            cursor.execute(SQL_INSERT_CLIENTE, (cliente.nome, cliente.telefone, cliente.data_nascimento))
            cliente.id_cliente = cursor.lastrowid

        else:
            cursor.execute(SQL_UPDATE_CLIENTE, (cliente.nome, cliente.telefone, cliente.data_nascimento, cliente.id_cliente))

        self.__db.connection.commit()
        return cliente
    
    def listar(self):
        cursor = self.__db.connection.cursor()
        cursor.execute(SQL_SELECT_CLIENTE)
        clientes = []
        for (id_cliente, nome_cliente, tel_cliente, data_nasc_cliente) in cursor:
            clientes.append(Cliente(id_cliente, nome_cliente, tel_cliente, data_nasc_cliente))
        return clientes

    def buscar_por_id(self, id_cliente):
        cursor = self.__db.connection.cursor()
        cursor.execute(SQL_CLIENTE_ID, (id_cliente,))
        tupla = cursor.fetchone()
        if tupla:
            return Cliente(tupla[1], tupla[2], tupla[3], tupla[4])
        return None

    def deletar(self, id_cliente):
        cursor = self.__db.connection.cursor()
        cursor.execute(SQL_DELETE_CLIENTE, (id_cliente,))
        self.__db.connection.commit()