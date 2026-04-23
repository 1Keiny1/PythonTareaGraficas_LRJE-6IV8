import tkinter as tk
import Consultas_LRJE

USUARIO_VALIDO = "keiny"
CONTRASENA_VALIDA = "1234"

bg_principal = "#1e1e1e"
bg_frame = "#252526"
bg_boton = "#3c3c3c"
color_borde = "#007acc"
texto = "white"

def login():
    user = entry_usuario.get()
    pwd = entry_pass.get()

    if user == "" or pwd == "":
        lbl_msg.config(text="No deje campos vacíos", fg="red")
        return

    if user == USUARIO_VALIDO and pwd == CONTRASENA_VALIDA:
        root.destroy()
        Consultas_LRJE.abrir()
    else:
        lbl_msg.config(text="Usuario o contraseña no válido", fg="red")

root = tk.Tk()
root.title("Inicio de sesión")
root.geometry("420x320")
root.config(bg=bg_principal)

frame = tk.Frame(root, bg=bg_frame, bd=2, relief="flat", highlightbackground=color_borde, highlightthickness=1)
frame.place(relx=0.5, rely=0.5, anchor="center", width=320, height=260)

tk.Label(frame, text="Iniciar Sesión", font=("Segoe UI", 20, "bold"), fg="white", bg=bg_frame).pack(pady=(15, 10))

tk.Label(frame, text="Usuario", fg="white", bg=bg_frame, font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=20)

entry_usuario = tk.Entry(frame, width=25, bd=0, bg="#3c3c3c", fg="white", insertbackground="white")
entry_usuario.pack(pady=5, ipady=5)

tk.Label(frame, text="Contraseña", fg="white", bg=bg_frame, font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=20)

entry_pass = tk.Entry(frame, show="*", width=25, bd=0, bg="#3c3c3c", fg="white", insertbackground="white")
entry_pass.pack(pady=5, ipady=5)

tk.Button(frame, text="Iniciar sesión", bg=bg_boton, fg="white", activebackground="#007acc", activeforeground="white", width=20, command=login, bd=0, font=("Segoe UI", 10, "bold")).pack(pady=15)

lbl_msg = tk.Label(frame, text="", fg="red", bg=bg_frame)
lbl_msg.pack()

root.mainloop()