import json
import sqlite3
from flask import Flask, render_template, request, redirect, url_for, session

aplicativo = Flask(__name__)

aplicativo.secret_key = "chave-pesquisa-cedisa"
USUARIO_RH = "rh"
SENHA_RH = "cedisa2026"


def conexao_BD():
    conexao=sqlite3.connect("desafio-cds-2026-main/empresa.db")
    return conexao



def carregar_perguntas():
    with open("desafio-cds-2026-main/questionario.json","r", encoding="utf-8") as arquivo:
        perguntas = json.load(arquivo)
    return perguntas


@aplicativo.route("/login-rh", methods=["GET", "POST"])
def login_rh():
    if request.method == "POST":
        usuario=request.form.get("usuario")
        senha=request.form.get("senha")

        if usuario == USUARIO_RH and senha==SENHA_RH:
            session["rh_logado"]=True
            return redirect(url_for("resultados"))
        
        msg = "Usuário ou senha incorretos"
        return render_template("login_rh.html", msg=msg)
    
    return render_template("login_rh.html")


@aplicativo.route("/sair_rh")
def sair_rh():
    session.pop("rh_logado",None)
    return redirect(url_for("verifica"))



@aplicativo.route("/verifica",methods=["GET", "POST"])



def verifica():
    if request.method == "POST":
        matricula = request.form.get("matricula")

        conexao = conexao_BD()
        cursor=conexao.cursor()
        cursor.execute("SELECT matricula FROM funcionarios WHERE matricula = ?", (matricula,))

        funcionario=cursor.fetchone()
        
        if funcionario is None:
            msg = "Matricula não encontrada. Digite novamente."
            return render_template("chave.html", msg=msg)
        
        else:
            cursor.execute("SELECT matricula FROM participacoes WHERE matricula = ?", (matricula,))
            participou = cursor.fetchone()

            if participou is None:
                session["matricula"]=matricula
                return redirect(url_for("inicio"))
            
            else:
                msg = "Você ja participou da pesquisa"
                return render_template("chave.html",msg=msg)
        conexao.close()

    return render_template("chave.html")


@aplicativo.route("/", methods=["GET", "POST"])
def inicio():
    if "matricula" not in session:
        return redirect(url_for("verifica"))
    
    perguntas = carregar_perguntas()
    conexao = conexao_BD()
    cursor=conexao.cursor()

    if request.method=='POST':
        respostas = request.form.to_dict()

        for pergunta in perguntas:
            if pergunta["tipo"]=="escala":
                chave = pergunta["id"]
                if chave in respostas:
                    respostas[chave]=int(respostas[chave])

        q1 = respostas.get("q1")
        q2 = respostas.get("q2")
        q3 = respostas.get("q3")
        q4 = respostas.get("q4")
        q5 = respostas.get("q5")
        q6 = respostas.get("q6")
        q7 = respostas.get("q7")
        q8 = respostas.get("q8")

        cursor.execute("""INSERT INTO respostas (q1,q2,q3,q4,q5,q6,q7,q8) VALUES (?,?,?,?,?,?,?,?)""",(q1,q2,q3,q4,q5,q6,q7,q8))
        matricula = session["matricula"]
        cursor.execute("INSERT INTO participacoes (matricula) VALUES (?)",(matricula,))
        
        conexao.commit()
        conexao.close()
        session.pop("matricula", None)
        return redirect(url_for("verifica"))

    return render_template("index.html", perguntas=perguntas)


@aplicativo.route("/resultados")
def resultados():
    if not session.get("rh_logado"):
        return redirect(url_for("login_rh"))

    setor_selecionado = request.args.get("setor")  
    conexao=conexao_BD()
    cursor=conexao.cursor()

    cursor.execute("SELECT COUNT(*) FROM respostas")
    total_respostas = cursor.fetchone()[0]
    
    cursor.execute("""SELECT q1, COUNT(*) FROM respostas GROUP BY q1""")
    resultados_setor = cursor.fetchall()
    setores=[setor[0] for setor in resultados_setor]
    filtro_q2 = []
    filtro_q3 = []
    filtro_q4 = []
    filtro_q5 = []
    filtro_q6 = []
    filtro_q7 = []
    if setor_selecionado:
        cursor.execute("SELECT COUNT(*) FROM respostas WHERE q1 = ?",(setor_selecionado,))
        total_respostas=cursor.fetchone()[0]
        
        cursor.execute("SELECT q2, COUNT(*) FROM respostas WHERE q1 = ? GROUP BY q2", (setor_selecionado,))
        filtro_q2 = cursor.fetchall()

        cursor.execute("""
            WITH notas(nota) AS (
                VALUES (1), (2), (3), (4), (5)
            )
            SELECT notas.nota, COUNT(respostas.q3)
            FROM notas
            LEFT JOIN respostas
                ON respostas.q3 = notas.nota
                AND respostas.q1 = ?
            GROUP BY notas.nota
            ORDER BY notas.nota
        """, (setor_selecionado,))
        filtro_q3 = cursor.fetchall()

        cursor.execute("""
            WITH notas(nota) AS (
                VALUES (1), (2), (3), (4), (5)
            )
            SELECT notas.nota, COUNT(respostas.q4)
            FROM notas
            LEFT JOIN respostas
                ON respostas.q4 = notas.nota
                AND respostas.q1 = ?
            GROUP BY notas.nota
            ORDER BY notas.nota
        """, (setor_selecionado,))
        filtro_q4 = cursor.fetchall()

        cursor.execute("""
            WITH notas(nota) AS (
                VALUES (1), (2), (3), (4), (5)
            )
            SELECT notas.nota, COUNT(respostas.q5)
            FROM notas
            LEFT JOIN respostas
                ON respostas.q5 = notas.nota
                AND respostas.q1 = ?
            GROUP BY notas.nota
            ORDER BY notas.nota
        """, (setor_selecionado,))
        filtro_q5 = cursor.fetchall()

        cursor.execute("""
            WITH notas(nota) AS (
                VALUES (1), (2), (3), (4), (5)
            )
            SELECT notas.nota, COUNT(respostas.q6)
            FROM notas
            LEFT JOIN respostas
                ON respostas.q6 = notas.nota
                AND respostas.q1 = ?
            GROUP BY notas.nota
            ORDER BY notas.nota
        """, (setor_selecionado,))
        filtro_q6 = cursor.fetchall()

        cursor.execute("SELECT q7, COUNT(*) FROM respostas WHERE q1 = ? GROUP BY q7", (setor_selecionado,))
        filtro_q7 = cursor.fetchall()


    cursor.execute("""SELECT q2, COUNT(*) FROM respostas GROUP BY q2""")
    resultados_q2= cursor.fetchall()
    cursor.execute("""SELECT q1, q2, COUNT(*) FROM respostas GROUP BY q1, q2 ORDER BY q1, q2""")
    q2_setor=cursor.fetchall()

    
    cursor.execute("""
        WITH notas(nota) AS (
            VALUES (1), (2), (3), (4), (5)
        )
        SELECT notas.nota, COUNT(respostas.q3)
        FROM notas
        LEFT JOIN respostas ON respostas.q3 = notas.nota
        GROUP BY notas.nota
        ORDER BY notas.nota
    """)
    resultados_q3=cursor.fetchall()

    cursor.execute("""
        WITH notas(nota) AS (
            VALUES (1), (2), (3), (4), (5)
        )
        SELECT notas.nota, COUNT(respostas.q4)
        FROM notas
        LEFT JOIN respostas ON respostas.q4 = notas.nota
        GROUP BY notas.nota
        ORDER BY notas.nota
    """)
    resultados_q4 = cursor.fetchall()

    cursor.execute("""
        WITH notas(nota) AS (
            VALUES (1), (2), (3), (4), (5)
        )
        SELECT notas.nota, COUNT(respostas.q5)
        FROM notas
        LEFT JOIN respostas ON respostas.q5 = notas.nota
        GROUP BY notas.nota
        ORDER BY notas.nota
    """)
    resultados_q5 = cursor.fetchall()

    cursor.execute("""
        WITH notas(nota) AS (
            VALUES (1), (2), (3), (4), (5)
        )
        SELECT notas.nota, COUNT(respostas.q6)
        FROM notas
        LEFT JOIN respostas ON respostas.q6 = notas.nota
        GROUP BY notas.nota
        ORDER BY notas.nota
    """)
    resultados_q6 = cursor.fetchall()
    
    cursor.execute("""SELECT q7, COUNT(*) FROM respostas GROUP BY q7""")
    resultados_q7= cursor.fetchall()

    
    cursor.execute("""SELECT q8 FROM respostas WHERE q8 != ''""")
    resultados_q8= cursor.fetchall()
    
    conexao.close()

    return render_template("resultados.html", 
                           resultados_setor=resultados_setor, 
                           total_respostas=total_respostas, 
                           resultados_q2=resultados_q2, 
                           resultados_q3=resultados_q3, 
                           resultados_q4=resultados_q4, 
                           resultados_q5=resultados_q5, 
                           resultados_q6=resultados_q6, 
                           resultados_q7=resultados_q7, 
                           resultados_q8=resultados_q8, 
                           setor_selecionado=setor_selecionado,
                           setores=setores,
                           filtro_q2=filtro_q2,
                           filtro_q3=filtro_q3,
                           filtro_q4=filtro_q4,
                           filtro_q5=filtro_q5,
                           filtro_q6=filtro_q6,
                           filtro_q7=filtro_q7)