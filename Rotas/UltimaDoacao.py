import io

from flask import Blueprint, session, redirect, render_template,g,request,send_file,send_from_directory
import sqlite3


bp = Blueprint('UltimaDoacao',__name__)

def ligar_banco():
    banco = g._database = sqlite3.connect('Hemovida.db')
    cursor=banco.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")
    return banco

@bp.route('/cadastroUltimaDoacao',methods=['POST','GET'])
def cadastro():
    if request.method == 'POST':
        banco = ligar_banco()
        cursor = banco.cursor()
        data_ultima_doacao = request.form['data']
        cursor.execute('INSERT INTO ultimadoacao'
                       '(data_ultima_doacao) '
                       'VALUES (?);',
                       (data_ultima_doacao,))
        banco.commit()
        return redirect('/ultimadoacao')

    return render_template('cadastroUltimaDoacao.html',Titulo='Cadastro Ultima Doacao')

@bp.route("/UltimaDoacao/exibir")
def listar_ultimadoacao():
    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute("SELECT * FROM ultimadoacao")
    ultimadoacao = cursor.fetchall()
    cursor.close()
    return render_template("ultimadoacao.html", ListaUltimaDoacao=ultimadoacao)

@bp.route("/UltimaDoacao/excluir/<int:id>", methods=["DELETE","POST"])
def ultimadoacao_excluir(id):
    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute("DELETE FROM ultimadoacao WHERE id = ?", (id,))
    banco.commit()
    banco.close()
    return redirect("/UltimaDoacao/exibir")