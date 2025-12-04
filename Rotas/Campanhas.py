import io

from flask import Blueprint, session, redirect, render_template,g,request,send_file,send_from_directory
import sqlite3


bp = Blueprint('Campanhas',__name__)

def ligar_banco():
    banco = g._database = sqlite3.connect('Hemovida.db')
    cursor=banco.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")
    return banco

def recuperar_fotocampanhas(id):
    banco=ligar_banco()
    cursor=banco.cursor()
    cursor.execute('SELECT foto FROM campanhas WHERE id=?', (id,))
    imagem_blob=cursor.fetchone()
    return imagem_blob[0]

@bp.route('/foto/<id>')
def foto(id):
    foto_blob=recuperar_fotocampanhas(id)
    if foto_blob:
     return send_file(io.BytesIO(foto_blob),
        mimetype='image/jpeg',
        download_name=f'{id}.jpg')
    else:
        return send_from_directory('static/img/','instrumentopadrao.png')


@bp.route('/cadastroCampanhas',methods=['POST','GET'])
def cadastro():
    if request.method == 'POST':
        banco = ligar_banco()
        cursor = banco.cursor()
        nome = request.form['Nome']
        data_inicio = request.form['DataInicio']
        data_termino = request.form['DataTermino']
        local = request.form['local']
        quantidade = request.form['quantidade']
        observacoes = request.form['observacoes']
        foto = request.files['foto']
        foto_blob = foto.read()
        cursor.execute('INSERT INTO campanhas'
                       '(nome,data_inicio,data_termino,local_evento,qtd_doadores_esperados,observacoes,foto) '
                       'VALUES (?,?,?,?,?,?,?);',
                       (nome, data_inicio, data_termino, local, quantidade, observacoes,foto_blob))
        banco.commit()
        # except:
        #     banco.rollback()
        return redirect('/campanhas')
    return render_template('cadastroCampanhas.html',Titulo='Cadastro de Campanhas')

@bp.route("/campanhas/exibir")
def listar_campanhas():
    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute("SELECT * FROM campanhas")
    campanhas = cursor.fetchall()
    cursor.close()
    return render_template("campanhas.html", campanhas=campanhas)

@bp.route("/campanhas/excluir/<int:id>", methods=["DELETE","POST"])
def campanha_excluir(id):
    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute("DELETE FROM campanhas WHERE id = ?", (id,))
    banco.commit()
    banco.close()
    return redirect("/campanhas")

@bp.route("/campanhas/editar/<int:id>", methods=["GET","POST"])
def form_editar_campanhas(id):
    if request.method == "GET":
        banco = ligar_banco()
        cursor = banco.cursor()
        cursor.execute(
            """
            SELECT id, nome, data_inicio, data_termino, local_evento, qtd_doadores_esperados, observacoes
            FROM campanhas
            WHERE id = ?
            """,
            (id,)
        )
        campanhas = cursor.fetchone()
        cursor.close()
        banco.close()

        return render_template("editar_campanhas.html", campanhas=campanhas)

    elif request.method == "POST":
        nome = request.form["nome"]
        data_inicio = request.form["data_inicio"]
        data_termino = request.form["data_termino"]
        local = request.form["local"]
        quantidade = request.form["quantidade"]
        observacoes = request.form["observacoes"]

        banco = ligar_banco()
        cursor = banco.cursor()
        cursor.execute(
            """
            UPDATE campanhas
            SET nome = ?, data_inicio = ?, data_termino = ?, local_evento = ?, qtd_doadores_esperados = ?, observacoes = ?
            WHERE id = ?
            """,
            (nome, data_inicio, data_termino, local, quantidade, observacoes, id)
        )
        banco.commit()
        cursor.close()
        banco.close()

        return redirect("/campanhas")

