import tkinter as tk
from tkinter import messagebox
import mysql.connector

class Mesas:
    def __init__(self, idpost=None, idusu=None, idmesa=None, conteudo="", data=""):
        self.idpost = idpost
        self.idusu = idusu
        self.idmesa = idmesa
        self.conteudo = conteudo
        self.data = data