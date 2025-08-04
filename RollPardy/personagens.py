import tkinter as tk
from tkinter import messagebox
import mysql.connector

class Personagens:
    def __init__(self, idper=None, idusu=None ,idmesa=None, nome="", descricao="", historia="", ficha=""):
        self.idper = idper
        self.idusu = idusu
        self.idmesa = idmesa
        self.nome = nome
        self.descricao = descricao
        self.historia = historia
        self.ficha = ficha