from tkinter import *
from tkinter import messagebox
from tkinter import ttk
import os
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

bg_principal = "#1e1e1e"
bg_panel = "#252526"
bg_boton = "#3c3c3c"
bg_boton_con = "#d4d4d4"
bg_boton_hover = "#4f4f4f"
texto = "#ffffff"
bg_frame = "#252526"

frame_resultados = None

df_planeta = pd.read_csv("planetas.csv")

def limpiar():
    global frame_resultados
    if frame_resultados is not None:
        for widget in frame_resultados.winfo_children():
            widget.destroy()
        
def consulta1():
    limpiar()

    datos = df_planeta.set_index("nombre")["lunas"].sort_values(ascending=False)

    fig, ax = plt.subplots()
    datos.plot(kind="bar", ax=ax)

    ax.set_title("Lunas por planeta")
    ax.set_xlabel("Planeta")
    ax.set_ylabel("Cantidad de lunas")

    canvas = FigureCanvasTkAgg(fig, master=frame_resultados)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True)
    
    plt.close(fig)
    
def consulta2():
    limpiar()

    datos = df_planeta.set_index("nombre")["temperatura"]

    fig, ax = plt.subplots()
    datos.plot(kind="line", ax=ax)

    ax.set_title("Temperatura de cada planeta")
    ax.set_xlabel("Planeta")
    ax.set_ylabel("Temperatura (°C)")
    
    ax.set_ylim(-200, datos.max())

    canvas = FigureCanvasTkAgg(fig, master=frame_resultados)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True)
    
    plt.close(fig)
    
def consulta3():
    limpiar()
    
    if df_planeta["masa"].dtype == "object":
        df_planeta["masa"] = df_planeta["masa"].str.replace("x10^", "e").astype(float)

    datos = df_planeta.set_index("nombre")["masa"].sort_values()

    fig, ax = plt.subplots()
    datos.plot(kind="bar", ax=ax)

    ax.set_title("Masa de cada planeta")
    ax.set_xlabel("Planeta")
    ax.set_ylabel("Masa")

    canvas = FigureCanvasTkAgg(fig, master=frame_resultados)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True)
    
    plt.close(fig)
    
def consulta4():
    limpiar()

    datos = df_planeta.set_index("nombre")["duracion_dia"].sort_values()

    fig, ax = plt.subplots()
    datos.plot(kind="bar", ax=ax)

    ax.set_title("Duracion de día en cada planeta")
    ax.set_xlabel("Planeta")
    ax.set_ylabel("Duracion (Horas)")

    canvas = FigureCanvasTkAgg(fig, master=frame_resultados)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True)
    
    plt.close(fig)
    
def consulta5():
    limpiar()

    datos = df_planeta.set_index("nombre")["distancia"].sort_values()

    fig, ax = plt.subplots()
    datos.plot(kind="bar", ax=ax)

    ax.set_title("Distancia del sol con cada planeta")
    ax.set_xlabel("Planeta")
    ax.set_ylabel("Distancia (Unidades astronomicas)")

    canvas = FigureCanvasTkAgg(fig, master=frame_resultados)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True)
    
    plt.close(fig)
    
def consulta6():
    limpiar()

    datos = df_planeta["tipo"].value_counts()

    fig, ax = plt.subplots()
    datos.plot(kind="pie", autopct="%1.1f%%", ax=ax)

    ax.set_title("Tipos de planeta")
    ax.set_ylabel("")

    canvas = FigureCanvasTkAgg(fig, master=frame_resultados)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True)

    plt.close(fig)
    
def consulta7():
    limpiar()

    datos = df_planeta.set_index("nombre")["radio"].sort_values()

    fig, ax = plt.subplots()
    datos.plot(kind="bar", ax=ax)

    ax.set_title("Radio de cada planeta")
    ax.set_xlabel("Planeta")
    ax.set_ylabel("Radio (km)")

    canvas = FigureCanvasTkAgg(fig, master=frame_resultados)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True)
    
    plt.close(fig)
    
def consulta8():
    limpiar()

    datos = df_planeta.set_index("nombre")["duracion_traslacion"]

    fig, ax = plt.subplots()
    datos.plot(kind="bar", ax=ax)

    ax.set_title("Duración de traslación de cada planeta")
    ax.set_xlabel("Planeta")
    ax.set_ylabel("Duración (Días)")

    canvas = FigureCanvasTkAgg(fig, master=frame_resultados)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True)
    
    plt.close(fig)
    
def consulta9():
    limpiar()

    datos = df_planeta.set_index("nombre")["gravedad"]

    fig, ax = plt.subplots()
    datos.plot(kind="line", ax=ax)

    ax.set_title("Gravedad de cada planeta")
    ax.set_xlabel("Planeta")
    ax.set_ylabel("Gravedad")

    canvas = FigureCanvasTkAgg(fig, master=frame_resultados)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True)
    
    plt.close(fig)
    
def consulta10():
    limpiar()

    fig, ax = plt.subplots()

    df_planeta.plot(kind="scatter", x="distancia", y="temperatura", ax=ax)

    ax.set_title("Distancia vs Temperatura")
    ax.set_xlabel("Distancia (Unidades astronomicas)")
    ax.set_ylabel("Temperatura (°C)")

    canvas = FigureCanvasTkAgg(fig, master=frame_resultados)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True)

    plt.close(fig)
        
def mostrar_tabla(dataframe):
    limpiar()

    tabla = ttk.Treeview(frame_resultados)
    tabla.pack(fill="both", expand=True)

    tabla["columns"] = list(dataframe.columns)
    tabla["show"] = "headings"

    for col in dataframe.columns:
        tabla.heading(col, text=col)
        tabla.column(col, anchor="center")

    for i, row in dataframe.iterrows():
        tabla.insert("", "end", values=list(row))

def abrir():
    global frame_resultados

    window = Tk()
    window.title("Consultas con interfaz gráfica")
    window.geometry("1000x700")
    window.config(bg=bg_principal)

    Label(window, text="Consultas con interfaz gráfica", font=("Segoe UI",24,"bold"), fg=texto, bg=bg_principal).pack(pady=20)

    frame_principal = Frame(window, bg=bg_principal)
    frame_principal.pack(fill="both", expand=True, padx=20, pady=10)
    
    frame_botones = Frame(frame_principal, bg=bg_panel, bd=1, highlightbackground="#007acc", highlightthickness=1)
    frame_botones.pack(side="left", fill="y", padx=(0,10), pady=10)
    
    Label(frame_botones, text="Consultas", font=("Segoe UI",14,"bold"), fg=texto, bg=bg_panel).pack(pady=15)

    estilo_btn = { "bg": "#3c3c3c", "fg": "white", "activebackground": "#007acc", "activeforeground": "white", "bd": 0, "font": ("Segoe UI", 10)}

    Button(frame_botones, text="Lunas por planetas", command=consulta1, **estilo_btn).pack(fill="x", pady=5, padx=10)
    Button(frame_botones, text="Temperatura", command=consulta2, **estilo_btn).pack(fill="x", pady=5, padx=10)
    Button(frame_botones, text="Masa de los planetas", command=consulta3, **estilo_btn).pack(fill="x", pady=5, padx=10)
    Button(frame_botones, text="Duración del día", command=consulta4, **estilo_btn).pack(fill="x", pady=5, padx=10)
    Button(frame_botones, text="Distancia de órbita", command=consulta5, **estilo_btn).pack(fill="x", pady=5, padx=10)
    Button(frame_botones, text="Tipo de planeta", command=consulta6, **estilo_btn).pack(fill="x", pady=5, padx=10)
    Button(frame_botones, text="Radio de cada planeta", command=consulta7, **estilo_btn).pack(fill="x", pady=5, padx=10)
    Button(frame_botones, text="Duración de traslación", command=consulta8, **estilo_btn).pack(fill="x", pady=5, padx=10)
    Button(frame_botones, text="Gravedad", command=consulta9, **estilo_btn).pack(fill="x", pady=5, padx=10)
    Button(frame_botones, text="Scatter", command=consulta10, **estilo_btn).pack(fill="x", pady=5, padx=10)
    
    contenedor_resultados = Frame(frame_principal, bg=bg_principal)
    contenedor_resultados.pack(side="right", fill="both", expand=True, pady=10)

    Label(contenedor_resultados, text="Resultados", font=("Segoe UI",14,"bold"), fg=texto, bg=bg_principal).pack(anchor="w", padx=10)

    frame_resultados = Frame(contenedor_resultados, bg=bg_frame, bd=1, highlightbackground="#007acc", highlightthickness=1)
    frame_resultados.pack(fill="both", expand=True, padx=10, pady=5)

    window.mainloop()