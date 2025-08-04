import tkinter as tk
from tkinter import messagebox
import mysql.connector

class Mesas:
    def __init__(self, idcom=None, idusu=None, conteudo="", data="", idpost=""):
        self.idcom = idcom
        self.idusu = idusu
        self.conteudo = conteudo
        self.data = data
        self.idpost = idpost