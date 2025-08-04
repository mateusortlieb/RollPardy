import tkinter as tk
from tkinter import messagebox
import mysql.connector

class UsuarioDAO:
    def __init__(self):
        self.conexao = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="rollpardy"  
        )
        self.cursor = self.conexao.cursor()

    def registrar(self, usuario):
        sql = "INSERT INTO usuario (email, nome, senha) VALUES (%s, %s, %s)"
        self.cursor.execute(sql, (usuario.email, usuario.nome, usuario.senha))
        self.conexao.commit()

    def deletar(self, id):
        sql = "DELETE FROM usuario WHERE id = %s"
        self.cursor.execute(sql, (id,))
        self.conexao.commit()

    def logar(self, email, senha):
        try:
            sql = "SELECT idusu FROM usuario WHERE email = %s AND senha = %s"
            self.cursor.execute(sql, (email, senha))
            resultado = self.cursor.fetchone()
            return resultado  # retorna None se não encontrou
        except mysql.connector.Error as erro:
            print("Erro ao consultar usuário:", erro)
            return None
        

    def criarpersonagem(self, personagens):   
        try:
            query = """
                INSERT INTO personagem (idusu, idmesa, nome, descricao, historia, ficha)
                VALUES (%s, %s ,%s, %s, %s, %s)
            """
            valores = (
                personagens.idusu,
                personagens.idmesa if personagens.idmesa else 1,
                personagens.nome,
                personagens.descricao,
                personagens.historia,
                personagens.ficha
            )
            self.cursor.execute(query, valores)
            self.conexao.commit()
        except mysql.connector.Error as err:
            print(f"Erro ao inserir personagem: {err}")
            messagebox.showerror("Erro", "Não foi possível criar o personagem.")   
        # sql = "INSERT INTO personagens (nome, descricao, historia, ficha) VALUES  (%s,%s,%s,%s)"
        # self.cursor.execute(sql, (personagens.nome, personagens.descricao, personagens.historia, personagens.ficha))
        # self.conexao.commit()

    def listarpersonagens(self, personagens):
        sql = "SELECT * FROM personagem WHERE idusu = %s;"
        self.cursor.execute(sql, (personagens,))
        return self.cursor.fetchall()

    def adicionaramesa(self, idmesa, idper):
        sql = "UPDATE personagem SET idmesa = %s WHERE idper = %s"
        self.cursor.execute(sql, (idmesa, idper))
        self.conexao.commit() 
    # -----------------------------------------------------------------------------

    def listar_mesas_usuario(self, idusu):
        sql = """
            SELECT DISTINCT m.*
            FROM mesas m
            WHERE m.idusu = %s
            UNION
            SELECT DISTINCT m.*
            FROM mesas m
            JOIN personagem p ON m.idmesa = p.idmesa
            WHERE p.idusu = %s
        """
        self.cursor.execute(sql, (idusu, idusu))
        return self.cursor.fetchall()

    def criar_post(self, idusu, idmesa, conteudo, data, imagem_path=None):
        sql = "INSERT INTO postagem (idusu, idmesa, conteudo, data, imagem_path) VALUES (%s, %s, %s, %s, %s)"
        self.cursor.execute(sql, (idusu, idmesa, conteudo, data, imagem_path))
        self.conexao.commit()

    def listar_posts_mesa(self, idmesa):
        sql = "SELECT * FROM postagem WHERE idmesa = %s ORDER BY data DESC"
        self.cursor.execute(sql, (idmesa,))
        return self.cursor.fetchall()

    def comentar_post(self, idusu, idpost, conteudo, data, imagem_path=None):
        sql = "INSERT INTO comentario (idusu, idpost, conteudo, data, imagem_path) VALUES (%s, %s, %s, %s, %s)"
        self.cursor.execute(sql, (idusu, idpost, conteudo, data, imagem_path))
        self.conexao.commit()

    def listar_comentarios_post(self, idpost):
        sql = "SELECT * FROM comentario WHERE idpost = %s ORDER BY data ASC"
        self.cursor.execute(sql, (idpost,))
        return self.cursor.fetchall()