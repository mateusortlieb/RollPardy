import tkinter as tk
from tkinter import messagebox
import mysql.connector

class PersonagensDAO:
    def __init__(self):
        self.conexao = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="rollpardy"  
        )
        self.cursor = self.conexao.cursor()