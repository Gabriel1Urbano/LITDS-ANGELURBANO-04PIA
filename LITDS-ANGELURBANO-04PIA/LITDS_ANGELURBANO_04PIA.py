import tkinter as tk
from tkinter import messagebox

class Formulario(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Formulario")
        self.geometry("400x350")

        # Labels y Entradas
        tk.Label(self, text="Nombre:").place(x=20, y=20)
        self.txt_nombre = tk.Entry(self, width=30)
        self.txt_nombre.place(x=100, y=20)

        tk.Label(self, text="Apellidos:").place(x=20, y=60)
        self.txt_apellidos = tk.Entry(self, width=30)
        self.txt_apellidos.place(x=100, y=60)

        tk.Label(self, text="Teléfono:").place(x=20, y=100)
        self.txt_telefono = tk.Entry(self, width=30)
        self.txt_telefono.place(x=100, y=100)

        tk.Label(self, text="Estatura:").place(x=20, y=140)
        self.txt_estatura = tk.Entry(self, width=30)
        self.txt_estatura.place(x=100, y=140)

        tk.Label(self, text="Edad:").place(x=20, y=180)
        self.txt_edad = tk.Entry(self, width=30)
        self.txt_edad.place(x=100, y=180)

        # Grupo de Género
        frame_genero = tk.LabelFrame(self, text="Género", padx=10, pady=5)
        frame_genero.place(x=20, y=220, width=150, height=80)

        self.genero = tk.StringVar(value="")

        tk.Radiobutton(frame_genero, text="Masculino", variable=self.genero, value="Masculino").pack(anchor="w")
        tk.Radiobutton(frame_genero, text="Femenino", variable=self.genero, value="Femenino").pack(anchor="w")

        # Botones
        btn_guardar = tk.Button(self, text="Guardar", command=self.guardar)
        btn_guardar.place(x=200, y=230, width=80)

        btn_limpiar = tk.Button(self, text="Limpiar", command=self.limpiar)
        btn_limpiar.place(x=200, y=270, width=80)

    def guardar(self):
        datos = (
            f"Nombre: {self.txt_nombre.get()}\n"
            f"Apellidos: {self.txt_apellidos.get()}\n"
            f"Teléfono: {self.txt_telefono.get()}\n"
            f"Estatura: {self.txt_estatura.get()}\n"
            f"Edad: {self.txt_edad.get()}\n"
            f"Género: {self.genero.get()}"
        )
        messagebox.showinfo("Datos Guardados", datos)

    def limpiar(self):
        self.txt_nombre.delete(0, tk.END)
        self.txt_apellidos.delete(0, tk.END)
        self.txt_telefono.delete(0, tk.END)
        self.txt_estatura.delete(0, tk.END)
        self.txt_edad.delete(0, tk.END)
        self.genero.set("")

if __name__ == "__main__":
    app = Formulario()
    app.mainloop()

