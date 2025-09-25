import tkinter as tk
from tkinter import font
from configuracion import constantes as cons
import util.util_ventana as util_ventana

class FormularioCalculadora(tk.Tk):

    def __init__(self):
        super().__init__()
        self.configuracion_window()
        self.construir_widget()
        self.construir_widget_toggle()

    def construir_widget_toggle(self):
        # Iniciar con el tema oscuro
        self.dark_theme = True
        font_awesome = font.Font(family='FontAwesome', size=12)

        self.theme_button = tk.Button(
            self,
            text="Modo Oscuro \uf186",
            width=15,
            font=font_awesome,
            bd=0,
            borderwidth=0,
            highlightthickness=0,
            relief=tk.FLAT,
            command=self.toggle_theme,
            bg="#007ACC",
            fg="white",
            activebackground="#005A9E",
            cursor="hand2"
        )
        self.theme_button.grid(row=0, column=0, columnspan=2, pady=5, padx=5, sticky="nw")

    def toggle_theme(self):
        if self.dark_theme:
            self.configure(bg="#f4f4f4")
            self.entry.config(fg="black", bg="white")
            self.operation_label.config(fg="black", bg="#f4f4f4")
            self.theme_button.configure(
                text="\uf185  Modo Claro",
                bg="#007ACC",
                fg="white"
            )
        else:
            self.configure(bg="#1e1e1e")
            self.entry.config(fg="white", bg="#2c2c2c")
            self.operation_label.config(fg="white", bg="#1e1e1e")
            self.theme_button.configure(
                text="Modo Oscuro \uf186",
                bg="#007ACC",
                fg="white"
            )

        self.dark_theme = not self.dark_theme

    def configuracion_window(self):
        self.title('Calculadora Pro')
        self.configure(bg="#1e1e1e")
        self.attributes('-alpha', 0.97)
        w, h = 370, 570
        util_ventana.centrar_ventana(self, w, h)

        # Hacer que todas las columnas tengan mismo peso
        for i in range(4):
            self.grid_columnconfigure(i, weight=1)

    def construir_widget(self):
        # Etiqueta de operación
        self.operation_label = tk.Label(
            self,
            text="",
            font=('Segoe UI', 14),
            fg="white",
            bg="#1e1e1e",
            justify='right'
        )
        self.operation_label.grid(row=0, column=3, padx=10, pady=10)

        # Pantalla de operación
        self.entry = tk.Entry(
            self,
            width=12,
            font=('Segoe UI', 32, "bold"),
            bd=0,
            fg="white",
            bg="#2c2c2c",
            justify='right',
            insertbackground="white"
        )
        self.entry.grid(row=1, column=0, columnspan=4, padx=10, pady=15, sticky="nsew")

        # Lista de botones
        buttons = [
            'C', '%', '<', '/',
            '7', '8', '9', '*',
            '4', '5', '6', '-',
            '1', '2', '3', '+',
            '0', '.', '='
        ]

        row_val = 2
        col_val = 0
        button_font = font.Font(family="Segoe UI", size=14, weight="bold")

        for button in buttons:
            if button == '=':
                color_fondo = "#27ae60"   # Verde
                color_texto = "white"
                colspan = 2
            elif button in ['*', '/', '-', '+', 'C', '<', '%']:
                color_fondo = "#007ACC"   # Azul
                color_texto = "white"
                colspan = 1
            else:
                color_fondo = "#2c2c2c"   # Gris
                color_texto = "white"
                colspan = 1

            tk.Button(
                self,
                text=button,
                width=6,
                height=2,
                command=lambda b=button: self.on_button_click(b),
                bg=color_fondo,
                fg=color_texto,
                relief="ridge",
                bd=3,
                font=button_font,
                activebackground="#34495e",
                activeforeground="white",
                cursor="hand2"
            ).grid(row=row_val, column=col_val, columnspan=colspan, pady=4, padx=4, sticky="nsew")

            col_val += colspan
            if col_val > 3:
                col_val = 0
                row_val += 1

    def on_button_click(self, value):
        if value == '=':
            try:
                expression = self.entry.get().replace('%', '/100')
                result = eval(expression)
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, str(result))
                self.operation_label.config(text=expression + " =")
            except Exception:
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, "Error")
                self.operation_label.config(text="")
        elif value == 'C':
            self.entry.delete(0, tk.END)
            self.operation_label.config(text="")
        elif value == '<':
            current_text = self.entry.get()
            if current_text:
                new_text = current_text[:-1]
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, new_text)
                self.operation_label.config(text=new_text + " ")
        else:
            current_text = self.entry.get()
            self.entry.delete(0, tk.END)
            self.entry.insert(tk.END, current_text + value)

    
