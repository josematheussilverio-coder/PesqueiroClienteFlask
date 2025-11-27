from flask import Flask, render_template, request, redirect
from flask_mysqldb import MySQL
from dao.ClienteDao import Clientedao
from model import Cliente

app = Flask(__name__)

app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = '221@s3nhaforte'
app.config['MYSQL_DB'] = 'clientepesqueiro'
app.config['MYSQL_PORT'] = 3306
db = MySQL(app)

dao = Clientedao(db)

@app.route('/inicio')
def listar_clientes():
    clientes = dao.listar()
    print(len(clientes))
    return render_template('lista.html', titulo = 'Clientes', lista=clientes)



@app.route('/novo')
def novo_cliente():
    return render_template('novo.html', titulo='Novo Cliente')

@app.route('/criar', methods=['POST'])
def criar():


app.run(debug=True)

