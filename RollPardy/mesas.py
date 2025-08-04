import tkinter as tk
from tkinter import messagebox
import mysql.connector

class Mesas:
    def __init__(self, idmesa=None, idusu=None, nome="",sistema="", resumo=""):
        self.idmesa = idmesa
        self.idusu = idusu
        self.nome = nome
        self.sistema = sistema
        self.resumo = resumo