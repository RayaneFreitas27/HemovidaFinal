import io

from flask import Blueprint, session, redirect, render_template,g,request,send_file,send_from_directory
import sqlite3


bp = Blueprint('Usuario',__name__)

def ligar_banco():
    banco = g._database = sqlite3.connect('Hemovida.db')
    cursor=banco.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")
    return banco

@bp.route('/cadastroUsuario',methods=['POST','GET'])
def cadastro():
    if request.method == 'POST':
        banco = ligar_banco()
        cursor = banco.cursor()
        nome = request.form['Nome']
        data = request.form['DataNascimento']
        sexo = request.form['Sexo']
        cpf = request.form['CPF']
        telefone = request.form['Telefone']
        endereco = request.form['Endereço']
        tipo_sanguineo = request.form['TipoSanguineo']
        historico_de_doacoes = request.form['Historico']
        cursor.execute('INSERT INTO usuario'
                       '(nome_usuario,data_nascimento,sexo,cpf,telefone,endereco,tipo_sanguineo,historico_de_doacoes) '
                       'VALUES (?,?,?,?,?,?,?,?);',
                       (nome, data, sexo, cpf, telefone, endereco, tipo_sanguineo, historico_de_doacoes))
        banco.commit()
        return redirect('/comodoar')
    return render_template('cadastroUsuario.html',Titulo='Cadastro de Usuarios')

@bp.route("/usuario/exibir")
def listar_usuario():
    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute("SELECT * FROM usuario")
    usuario = cursor.fetchall()
    cursor.close()
    return render_template("comodoar.html", ListaUsuario=usuario)

@bp.route("/usuario/excluir/<int:usuario_id>", methods=["DELETE","POST"])
def usuario_excluir(usuario_id):
    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute("DELETE FROM usuario WHERE usuario_id = ?", (usuario_id,))
    banco.commit()
    banco.close()
    return redirect("/usuario/exibir")

@bp.route("/usuario/editar/<int:usuario_id>", methods=["GET", "POST"])
def form_editar_usuario(usuario_id):
    if request.method == "GET":
        banco = ligar_banco()
        cursor = banco.cursor()
        cursor.execute(
            """
            SELECT usuario_id, nome_usuario, data_nascimento, sexo, cpf, telefone, endereco, tipo_sanguineo, historico_de_doacoes
            FROM usuario
            WHERE usuario_id = ?
            """,
            (usuario_id,)
        )
        usuario = cursor.fetchone()
        cursor.close()
        banco.close()

        return render_template("editar_usuario.html", usuario=usuario, Titulo='Editar Usuario')

    elif request.method == "POST":
        nome_usuario = request.form["nome"]
        data_nascimento = request.form["data"]
        sexo = request.form["sexo"]
        cpf = request.form["cpf"]
        telefone = request.form["telefone"]
        endereco = request.form["endereco"]
        tipo_sanguineo = request.form["tipo_sanguineo"]
        historico_de_doacoes = request.form["historico_de_doacoes"]

        banco = ligar_banco()
        cursor = banco.cursor()

        cursor.execute(
            """
            UPDATE usuario
            SET nome_usuario = ?, data_nascimento = ?, sexo = ?, cpf = ?, telefone = ?, endereco = ?, tipo_sanguineo = ?, historico_de_doacoes = ?
            WHERE usuario_id = ?
            """,
            (nome_usuario, data_nascimento, sexo, cpf, telefone, endereco, tipo_sanguineo, historico_de_doacoes, usuario_id)
        )

        banco.commit()
        cursor.close()
        banco.close()

        return redirect("/usuario/exibir")

