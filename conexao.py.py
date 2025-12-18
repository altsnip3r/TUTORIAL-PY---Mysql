import mysql.connector  

conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password="admin",     
    database="teste1"       
)
cursor = conexao.cursor()
cursor.execute("SELECT * FROM produtos")

resultado = cursor.fetchall()
for produto in resultado:
    print(produto)    

cursor.close()
conexao.close()