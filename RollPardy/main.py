import tkinter as tk
from loginapp import Login

if __name__ == "__main__":
    root = tk.Tk()
    app = Login(root)
    root.mainloop()

# devido eu querer alta portabilidade, optei por armazenar as imagens no proprio banco, utilizando LONGBLOB, não é recomendado devido ao peso, mas é bem mais portavel
