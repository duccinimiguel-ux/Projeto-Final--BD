from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "chaves/chapolin"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/cadastro")
def pagina_cadastro():
    return render_template("cadastro.html")

@app.route("/lista")
def listar_cadastros():
    conexao = conectar_db()
    cursor = conexao.cursor(dictionary=True) # dictionary=True facilita para pegar os dados como dicionários no HTML
    
    cursor.execute("SELECT id_cad, nome, idade, cidade FROM tb_cadastro")
    registros = cursor.fetchall()
    
    cursor.close()
    conexao.close()
    
    # Passa a lista 'registros' para a página lista.html
    return render_template("lista.html", cadastros=registros)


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

    flash("Cadastro realizado com sucesso")
    
    return redirect(url_for("pagina_cadastro"))
