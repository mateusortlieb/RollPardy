
import tkinter as tk
from tkinter import filedialog
from tkinter import ttk, messagebox
import shutil
import os
import datetime as date, datetime
from usuarioDAO import UsuarioDAO

class ChatMesa:
    def __init__(self, root, id_usuario):
        self.root = root
        self.root.title("Chat de Mesa com Imagens")
        self.dao = UsuarioDAO()
        self.id_usuario = id_usuario
        self.imagem_post_path = None
        self.imagem_comentario_path = None
        self.label_imagem_post = tk.Label(root)
        self.label_imagem_post.pack()
        self.img_tk_ref = None 

        self.label_mesa = tk.Label(root, text="Escolha a mesa:")
        self.label_mesa.pack()
        self.combo_mesas = ttk.Combobox(root, state="readonly")
        self.combo_mesas.pack()
        self.combo_mesas.bind("<<ComboboxSelected>>", self.carregar_posts)

        self.label_posts = tk.Label(root, text="Postagens da mesa:")
        self.label_posts.pack()
        self.lista_posts = tk.Listbox(root)
        self.lista_posts.pack(fill="both", expand=True)
        self.lista_posts.bind("<<ListboxSelect>>", self.mostrar_comentarios)

        self.entry_post = tk.Entry(root, width=50)
        self.entry_post.pack()
        tk.Button(root, text="Selecionar Imagem para Post", command=self.selecionar_imagem_post).pack()
        tk.Button(root, text="Postar", command=self.postar).pack()

        self.label_comentarios = tk.Label(root, text="Comentários:")
        self.label_comentarios.pack()
        self.text_comentarios = tk.Text(root, height=10)
        self.text_comentarios.pack()

        self.entry_comentario = tk.Entry(root, width=50)
        self.entry_comentario.pack()
        tk.Button(root, text="Selecionar Imagem para Comentário", command=self.selecionar_imagem_comentario).pack()
        tk.Button(root, text="Comentar", command=self.comentar).pack()

        self.carregar_mesas()

    def selecionar_imagem_post(self):
        caminho = filedialog.askopenfilename(filetypes=[("Imagens", "*.png;*.jpg;*.jpeg;*.gif")])
        if caminho:
            os.makedirs("imagens", exist_ok=True)
            filename = f"imagens/post_{self.id_usuario}_{datetime.datetime.now().timestamp():.0f}.jpg"
            shutil.copy(caminho, filename)
            self.imagem_post_path = filename

    def selecionar_imagem_comentario(self):
        caminho = filedialog.askopenfilename(filetypes=[("Imagens", "*.png;*.jpg;*.jpeg;*.gif")])
        if caminho:
            os.makedirs("imagens", exist_ok=True)
            filename = f"imagens/coment_{self.id_usuario}_{datetime.datetime.now().timestamp():.0f}.jpg"
            shutil.copy(caminho, filename)
            self.imagem_comentario_path = filename

    def carregar_mesas(self):
        mesas = self.dao.listar_mesas_usuario(self.id_usuario)
        self.mesas_dict = {f"{m[0]} - {m[2]}": m[0] for m in mesas}
        self.combo_mesas["values"] = list(self.mesas_dict.keys())

    def carregar_posts(self, event=None):
        self.lista_posts.delete(0, tk.END)
        self.text_comentarios.delete("1.0", tk.END)
        self.entry_comentario.delete(0, tk.END)

        mesa_nome = self.combo_mesas.get()
        if not mesa_nome:
            return
        idmesa = self.mesas_dict[mesa_nome]

        posts = self.dao.listar_posts_mesa(idmesa)
        self.posts = posts
        for post in posts:
            self.lista_posts.insert(tk.END, f"{post[0]} - {post[3]}")

    def mostrar_comentarios(self, event=None):
        self.text_comentarios.delete("1.0", tk.END)
        self.label_imagem_post.config(image="")  # limpa imagem anterior
        selection = self.lista_posts.curselection()
        if not selection:
            return
        index = selection[0]
        post = self.posts[index]
        idpost = post[0]

        # Mostrar comentários
        comentarios = self.dao.listar_comentarios_post(idpost)
        for c in comentarios:
            texto = f"{c[2]} - {c[3]}"
            self.text_comentarios.insert(tk.END, texto + "\\n")

        # Mostrar imagem do post, se houver
        imagem_path = post[5]  # certifique-se de que post[5] = imagem_path
        if imagem_path and os.path.exists(imagem_path):
            from PIL import Image, ImageTk
            img = Image.open(imagem_path)
            img = img.resize((200, 200))  # redimensiona para caber no frame
            self.img_tk_ref = ImageTk.PhotoImage(img)
            self.label_imagem_post.config(image=self.img_tk_ref)

    def postar(self):
        conteudo = self.entry_post.get()
        if not conteudo:
            return
        mesa_nome = self.combo_mesas.get()
        if not mesa_nome:
            return
        idmesa = self.mesas_dict[mesa_nome]
        self.dao.criar_post(self.id_usuario, idmesa, conteudo, datetime.date.today(), self.imagem_post_path)
        self.entry_post.delete(0, tk.END)
        self.imagem_post_path = None
        self.carregar_posts()

    def comentar(self):
        conteudo = self.entry_comentario.get()
        if not conteudo:
            return
        selection = self.lista_posts.curselection()
        if not selection:
            return
        index = selection[0]
        post = self.posts[index]
        idpost = post[0]
        self.dao.comentar_post(self.id_usuario, idpost, conteudo, datetime.date.today(), self.imagem_comentario_path)
        self.entry_comentario.delete(0, tk.END)
        self.imagem_comentario_path = None
        self.mostrar_comentarios()

# import tkinter as tk
# from tkinter import ttk, messagebox
# from datetime import date
# from usuarioDAO import UsuarioDAO

# class ChatMesa:
#     def __init__(self, root, id_usuario):
#         self.root = root
#         self.root.title("Chat de Mesa")
#         self.dao = UsuarioDAO()
#         self.id_usuario = id_usuario

#         # Mesa selecionada
#         self.label_mesa = tk.Label(root, text="Escolha a mesa:")
#         self.label_mesa.pack()
#         self.combo_mesas = ttk.Combobox(root, state="readonly")
#         self.combo_mesas.pack()
#         self.combo_mesas.bind("<<ComboboxSelected>>", self.carregar_posts)

#         # Área de posts
#         self.label_posts = tk.Label(root, text="Postagens da mesa:")
#         self.label_posts.pack()
#         self.lista_posts = tk.Listbox(root)
#         self.lista_posts.pack(fill="both", expand=True)
#         self.lista_posts.bind("<<ListboxSelect>>", self.mostrar_comentarios)

#         # Campo de novo post
#         self.entry_post = tk.Entry(root, width=50)
#         self.entry_post.pack()
#         tk.Button(root, text="Postar", command=self.postar).pack()

#         # Comentários
#         self.label_comentarios = tk.Label(root, text="Comentários:")
#         self.label_comentarios.pack()
#         self.text_comentarios = tk.Text(root, height=10)
#         self.text_comentarios.pack()

#         self.entry_comentario = tk.Entry(root, width=50)
#         self.entry_comentario.pack()
#         tk.Button(root, text="Comentar", command=self.comentar).pack()

#         self.carregar_mesas()

#     def carregar_mesas(self):
#         mesas = self.dao.listar_mesas_usuario(self.id_usuario)
#         self.mesas_dict = {f"{m[0]} - {m[2]}": m[0] for m in mesas}
#         self.combo_mesas["values"] = list(self.mesas_dict.keys())

#     def carregar_posts(self, event=None):
#         self.lista_posts.delete(0, tk.END)
#         self.text_comentarios.delete("1.0", tk.END)
#         self.entry_comentario.delete(0, tk.END)

#         mesa_nome = self.combo_mesas.get()
#         if not mesa_nome:
#             return
#         idmesa = self.mesas_dict[mesa_nome]

#         posts = self.dao.listar_posts_mesa(idmesa)
#         self.posts = posts
#         for post in posts:
#             self.lista_posts.insert(tk.END, f"{post[0]} - {post[3]}")

#     def mostrar_comentarios(self, event=None):
#         self.text_comentarios.delete("1.0", tk.END)
#         selection = self.lista_posts.curselection()
#         if not selection:
#             return
#         index = selection[0]
#         post = self.posts[index]
#         idpost = post[0]

#         comentarios = self.dao.listar_comentarios_post(idpost)
#         for c in comentarios:
#             self.text_comentarios.insert(tk.END, f"{c[2]} - {c[3]}\n")

#     def postar(self):
#         conteudo = self.entry_post.get()
#         if not conteudo:
#             return
#         mesa_nome = self.combo_mesas.get()
#         if not mesa_nome:
#             return
#         idmesa = self.mesas_dict[mesa_nome]
#         self.dao.criar_post(self.id_usuario, idmesa, conteudo, date.today())
#         self.entry_post.delete(0, tk.END)
#         self.carregar_posts()

#     def comentar(self):
#         conteudo = self.entry_comentario.get()
#         if not conteudo:
#             return
#         selection = self.lista_posts.curselection()
#         if not selection:
#             return
#         index = selection[0]
#         post = self.posts[index]
#         idpost = post[0]
#         self.dao.comentar_post(self.id_usuario, idpost, conteudo, date.today())
#         self.entry_comentario.delete(0, tk.END)
#         self.mostrar_comentarios()
