from sqlalchemy import create_engine, text

user = "root"
passw = "HwhwrwnQUSkzbiPCp3I3"
host = "localhost"
port = "3306"
db = "vehiculos"
table = "registro_vehiculos"


engine = create_engine(f"mysql+pymysql://{user}:{passw}@{host}:{port}/{db}")
obj_connection = engine.connect()

query = f"SELECT * FROM {table}"
data_obj = obj_connection.execute(text(query))
data_table = data_obj. fetchall()
print(data_table)


def save_car(modelo, serie, marca, color, valor):
    query = f"INSERT INTO {table} (modelo, serie, marca, color, valor) values ({modelo}, '{serie}', '{marca}', '{color}', {valor})"
    obj_connection.execute(text(query))
    obj_connection.commit()
    print("registro guardado")

def read_car(serie):
    query = f"SELECT * FROM {table} WHERE serie = '{serie}'"
    data_obj = obj_connection.execute(text(query))
    data_table = data_obj. fetchone()
    return data_table


