import io

from flask import Blueprint, session, redirect, render_template,g,request,send_file,send_from_directory
import sqlite3


bp = Blueprint('FeedBack',__name__)

def ligar_banco():
    banco = g._database = sqlite3.connect('Hemovida.db')
    cursor=banco.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")
    return banco



@bp.route('/cadastroFeedBack', methods=['POST', 'GET'])
def cadastrofeedback():
    if request.method == 'POST':
        banco = ligar_banco()
        cursor = banco.cursor()

        nome = request.form['nome']
        mensagem = request.form['mensagem']
        # foto = request.files['foto']
        #
        # foto_blob = foto.read()

        cursor.execute('''
            INSERT INTO feedback (nome, mensagem)
            VALUES (?, ?);
        ''', (nome, mensagem))

        banco.commit()
        cursor.close()
        banco.close()

        return redirect('/feedback/exibir')

    return render_template('cadastrofeedback.html', Titulo='Cadastro de FeedBack')


@bp.route("/feedback/exibir")
def feedback():
    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute("SELECT * FROM feedback")
    feedback = cursor.fetchall()
    print(feedback)
    cursor.close()
    return render_template("index.html", ListaFeedback=feedback)




@bp.route("/feedback/excluir/<int:id>", methods=["DELETE","POST"])
def feedback_excluir(id):
    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute("DELETE FROM feedback WHERE id = ?", (id,))
    banco.commit()
    banco.close()
    return redirect("/feedback/exibir")

