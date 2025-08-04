import tkinter as tk
from tkinter import messagebox
import mysql.connector

class Usuario:
    def __init__(self, idusu=None, email="", nome="", senha=""):
        self.idusu = idusu
        self.nome = nome
        self.senha = senha
        self.email = email
