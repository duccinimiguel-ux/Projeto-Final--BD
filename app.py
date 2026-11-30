from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/cadastro")
def pagina_cadastro():
    return render_template("cadastro.html")

@app.route("/lista")
def pagina_lista():
    return render_template("lista.html")


from flask import request

import mysql.connector

def conectar_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="", # substitua pela senha do seu MySQL
        database="bd_cadastro"
    )



@app.route("/cadastrar", methods=["POST"])
def cadastrar():
    # Captura os dados enviados
    nome = request.form["nome"]
    idade = request.form["idade"]
    cidade = request.form["cidade"]


    # Conecta ao banco e insere os dados
    conexao = conectar_db()
    cursor = conexao.cursor()
    
    comando = "INSERT INTO tb_cadastro (nome, idade, cidade) VALUES (%s, %s, %s)"
    valores = (nome, idade, cidade)
    
    cursor.execute(comando, valores)
    conexao.commit() # Salva as alterações no banco de dados
    
    cursor.close()
    conexao.close()
    
    return redirect(url_for("pagina_cadastro"))
