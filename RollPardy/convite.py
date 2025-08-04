import tkinter as tk
from tkinter import messagebox
import mysql.connector

class Convite:
    def __init__(self, idconv=None, idusuremetente=None, idusudestinatario=None, idmesa=None, dataenvio=""):
        self.idconv = idconv
        self.idusurementente = idusuremetente
        self.idusudestinatario = idusudestinatario
        self.idmesa = idmesa
        self.dataenvio = dataenvio
        
