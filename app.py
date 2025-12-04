from flask import Flask,render_template,request,redirect,g,session,flash,url_for
import sqlite3
from Rotas import Usuario, FeedBack, Campanhas, UltimaDoacao

app = Flask(__name__)


app = Flask(__name__)
app.secret_key="Senai"
#

app.register_blueprint(Usuario.bp)
app.register_blueprint(FeedBack.bp)
app.register_blueprint(Campanhas.bp)
app.register_blueprint(UltimaDoacao.bp)


def ligar_banco():
    banco = g._database = sqlite3.connect('Hemovida.db')
    cursor=banco.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")
    return banco

@app.teardown_appcontext
def fechar_banco(exception):
    banco = ligar_banco()
    banco.close()

@app.get('/')
def index():
    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute("SELECT * FROM feedback")
    feedback = cursor.fetchall()
    cursor.close()
    return render_template('index.html',ListaFeedback=feedback)
@app.get('/ondedoar')
def ondedoar():
    return render_template('ondedoar.html')

@app.get('/comodoar')
def comodoar():
    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute("SELECT * FROM usuario")
    usuario = cursor.fetchall()
    cursor.close()
    return render_template('comodoar.html', ListaUsuario=usuario)



@app.get('/quempodedoar')
def quempodedoar():
    return render_template('quempode.html')

@app.get('/hemocentros')
def hemocentros():
    return render_template('hemocentros.html')

@app.get('/campanhas')
def campanhas():
    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute("SELECT * FROM campanhas")
    campanhas = cursor.fetchall()
    cursor.close()
    return render_template('campanhas.html',ListaCampanhas=campanhas)

@app.get('/campanhasADM')
def campanhasADM():
    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute("SELECT * FROM campanhas")
    campanhas = cursor.fetchall()
    cursor.close()
    return render_template('campanhasADM.html',ListaCampanhas=campanhas)


@app.get('/ultimadoacao')
def ulimadoacao():
    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute("SELECT * FROM ultimadoacao")
    ultimadoacao = cursor.fetchall()
    cursor.close()
    return render_template('ultimadoacao.html', ListaUltimaDoacao=ultimadoacao)






if __name__ == '__main__':
    app.run()
