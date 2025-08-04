import tkinter as tk
from tkinter import messagebox
from usuarioDAO import UsuarioDAO
from usuario import Usuario
from personagens import Personagens
from personagensDAO import PersonagensDAO

class App:
    def __init__(self, root, id_usuario):
        self.dao = UsuarioDAO()
        self.id_usuario = id_usuario
        self.root = root
        self.root.title("CRUD COM MySQL")
        self.root.geometry("400x400")

        self.Pdao = PersonagensDAO()

        #campos
        self.label_id = tk.Label(root, text="ID")
        self.label_id.pack()
        self.entry_id = tk.Entry(root)
        self.entry_id.pack()

        self.label_mesa = tk.Label(root, text="ID Mesa (Deixe em branco, caso não tenha nenhuma mesa desejada)")
        self.label_mesa.pack()
        self.entry_mesa = tk.Entry(root)
        self.entry_mesa.pack()

        self.label_nome = tk.Label(root, text="Nome")
        self.label_nome.pack()
        self.entry_nome = tk.Entry(root)
        self.entry_nome.pack()

        self.label_descricao = tk.Label(root, text="descrição")
        self.label_descricao.pack()
        self.entry_descricao = tk.Entry(root)
        self.entry_descricao.pack()

        self.label_historia = tk.Label(root, text="historia")
        self.label_historia.pack()
        self.entry_historia = tk.Entry(root)
        self.entry_historia.pack()

        self.label_ficha = tk.Label(root, text="fichal")
        self.label_ficha.pack()
        self.entry_ficha = tk.Entry(root)
        self.entry_ficha.pack()

        # self.label_id = tk.Label(root, text="Id")
        # self.label_id.pack()
        # self.entry_id = tk.Entry(root)
        # self.entry_id.pack()

        #Botoes
        tk.Button(root, text="Criar", command=self.criarpersonagens).pack(pady=5)
        tk.Button(root, text="Listar", command=self.listarpersonagens).pack(pady=5)
        tk.Button(root, text="Atualizar", command=self.atualizar).pack(pady=5)
        tk.Button(root, text="Adicionar a mesa", command=self.addmesa).pack(pady=5)
        tk.Button(root, text="Entrar em mesa", command=self.chatmesa).pack(pady=5)

        self.text_resultado = tk.Text(root, height=10)
        self.text_resultado.pack()

    # def criar(self):
    #     nome = self.entry_nome.get()
    #     email = self.entry_email.get()
    #     if nome and email:
    #         usuario = Usuario(nome=nome, email=email)
    #         self.dao.criar(usuario)
    #         messagebox.showinfo("Cartao clonado", "Parabens!")
    #         self.limpar_campos()
    #     else:
    #         messagebox.showwarning("Droga", "Cartão não foi clonado :c")



    def criarpersonagens(self):
        idmesa = self.entry_mesa.get()
        nome = self.entry_nome.get()
        descricao = self.entry_descricao.get()
        historia = self.entry_historia.get()
        ficha = self.entry_ficha.get()
        idusu = self.id_usuario 
        if nome and descricao and historia and ficha and idmesa:
            personagem = Personagens( idusu=idusu, idmesa=idmesa, nome=nome, descricao=descricao, historia=historia, ficha=ficha)
            self.dao.criarpersonagem(personagem)
            messagebox.showinfo("DEU CERTO", "seu personagem foi criado! e adicionado na mesa desejada")
            self.limpar_campos()
        elif nome and descricao and historia and ficha:
            personagem = Personagens( idusu=idusu, nome=nome, descricao=descricao, historia=historia, ficha=ficha)
            self.dao.criarpersonagem(personagem)
            messagebox.showinfo("DEU CERTO", "seu personagem foi criado!")
            self.limpar_campos()
        else:
            messagebox.showwarning("Erro", "Aconteceu algum erro.")
            
        # nome = self.entry_nome.get()
        # descricao = self.label_descricao.get()
        # historia = self.label_historia.get()
        # ficha =  self.label_ficha.get()
        # idusu = self.id_usuario

        # if nome and descricao and historia and ficha:
        #     personagem = Personagens(nome=nome, descricao=descricao, historia=historia, ficha=ficha, idusu=idusu)
        #     self.dao.criarpersonagem(personagem)
        #     messagebox.showinfo("DEU CERTO, seu personagem foi criado!")
        #     self.limpar_campos()
        # else:
        #     messagebox.showwarning("Algum erro aconteceu :c")

    def listarpersonagens(self):
        idusu = self.id_usuario
        usuario = self.dao.listarpersonagens(idusu)
        self.text_resultado.delete("1.0", tk.END)
        for r in usuario:
            self.text_resultado.insert(tk.END, f"ID: {r[0]} | ID do criador: {r[1]} | ID da mesa atual: {r[2]} | nome: {r[3]} | descricao: {r[4]} | historia: {r[5]} | Ficha: {r[6]}\n\n\n\n\n\n\n\n\n\n")

    def atualizar(self):
        id = self.entry_id.get()
        nome = self.entry_nome.get()
        email = self.entry_email.get()
        if id and nome and email:
            usuario = Usuario(id=int(id), nome=nome, email=email)
            self.dao.atualizar(usuario)
            messagebox.showinfo("Atualizado", "Usuario atualizado!")
            self.limpar_campos()
        else:
            messagebox.showwarning("Erro", "Preencha todos os campos e informe o ID")

    def addmesa(self):
        idper = self.entry_id.get()
        idmesa = self.entry_mesa.get()
        if idper and idmesa:
            self.dao.adicionaramesa(idmesa, idper)
            messagebox.showinfo("DEU CERTO", "seu personagem foi adicionado a mesa desejada.")
            self.limpar_campos()
        else:
            messagebox.showwarning("Erro", "Preencha ID e ID da mesa corretamente.")

    def chatmesa(self):
        id_usuario = self.id_usuario
        self.root.destroy()
        from chat_mesa import ChatMesa
        root = tk.Tk()
        chat_mesa = ChatMesa(root, id_usuario)
        root.mainloop()

    def limpar_campos(self):
        self.entry_nome.delete(0, tk.END)
        self.entry_ficha.delete(0, tk.END)
        self.entry_historia.delete(0, tk.END)
        self.entry_mesa.delete(0, tk.END)
        self.entry_id.delete(0, tk.END)
        self.entry_descricao.delete(0, tk.END)