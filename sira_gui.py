import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

def calcular_porcentaje_asistencia(asistencias, clases_programadas):
    if clases_programadas == 0:
        return 0
    return (asistencias / clases_programadas) * 100


def calcular_promedio(n1, n2, n3):
    return (n1 + n2 + n3) / 3


def determinar_estado(promedio, asistencia):
    if asistencia < 80:
        return "REPROBADO POR ASISTENCIA"
    if promedio >= 51:
        return "APROBADO"
    return "REPROBADO POR NOTA"

estudiantes = []
COLOR_FONDO      = "#1e1e2e"
COLOR_PANEL      = "#2a2a3e"
COLOR_ACENTO     = "#7c6af7"
COLOR_TEXTO      = "#e0e0f0"
COLOR_ENTRADA    = "#3a3a50"
COLOR_APROBADO   = "#4caf93"
COLOR_REPROBADO  = "#e06c75"
COLOR_ADVERTENCIA= "#e5a84b"
COLOR_BOTON      = "#7c6af7"
COLOR_BOTON_TEXT = "#ffffff"
ventana = tk.Tk()
ventana.title("SIRA - Sistema Integral de Registro Académico")
ventana.geometry("900x650")
ventana.configure(bg=COLOR_FONDO)
ventana.resizable(False, False)
fuente_titulo  = ("Segoe UI", 18, "bold")
fuente_label   = ("Segoe UI", 10)
fuente_entrada = ("Segoe UI", 10)
fuente_boton   = ("Segoe UI", 10, "bold")
fuente_tabla   = ("Consolas", 9)

frame_header = tk.Frame(ventana, bg=COLOR_ACENTO, pady=12)
frame_header.pack(fill="x")

tk.Label(
    frame_header,
    text="📚  SIRA — Sistema Integral de Registro Académico",
    font=fuente_titulo,
    bg=COLOR_ACENTO,
    fg=COLOR_BOTON_TEXT
).pack()

frame_main = tk.Frame(ventana, bg=COLOR_FONDO)
frame_main.pack(fill="both", expand=True, padx=16, pady=12)
frame_izq = tk.Frame(frame_main, bg=COLOR_PANEL, bd=0, relief="flat", padx=20, pady=16)
frame_izq.pack(side="left", fill="y")

tk.Label(frame_izq, text="Registro de Estudiante", font=("Segoe UI", 12, "bold"),
         bg=COLOR_PANEL, fg=COLOR_ACENTO).grid(row=0, column=0, columnspan=2, pady=(0, 12))


def campo(fila, etiqueta, fila_extra=0):
    tk.Label(frame_izq, text=etiqueta, font=fuente_label, bg=COLOR_PANEL, fg=COLOR_TEXTO,
             anchor="w").grid(row=fila + fila_extra, column=0, sticky="w", pady=4)
    entrada = tk.Entry(frame_izq, font=fuente_entrada, bg=COLOR_ENTRADA, fg=COLOR_TEXTO,
                       insertbackground=COLOR_TEXTO, relief="flat", width=20, bd=4)
    entrada.grid(row=fila + fila_extra, column=1, padx=(8, 0), pady=4)
    return entrada


ent_nombre     = campo(1,  "Nombre:")
ent_clases     = campo(2,  "Clases programadas:")
ent_asistencias= campo(3,  "Asistencias:")
ent_nota1      = campo(4,  "Nota 1  (0-100):")
ent_nota2      = campo(5,  "Nota 2  (0-100):")
ent_nota3      = campo(6,  "Nota 3  (0-100):")
frame_resultado = tk.Frame(frame_izq, bg=COLOR_ENTRADA, padx=10, pady=8, relief="flat")
frame_resultado.grid(row=7, column=0, columnspan=2, sticky="ew", pady=(14, 6))

lbl_resultado = tk.Label(frame_resultado, text="Resultado: —", font=("Segoe UI", 10, "bold"),
                         bg=COLOR_ENTRADA, fg=COLOR_TEXTO, anchor="w", justify="left")
lbl_resultado.pack(fill="x")


def registrar():
    nombre = ent_nombre.get().strip()
    if not nombre:
        messagebox.showwarning("Campo vacío", "Por favor ingresa el nombre del estudiante.")
        return

    try:
        clases      = int(ent_clases.get())
        asistencias = int(ent_asistencias.get())
        nota1       = float(ent_nota1.get())
        nota2       = float(ent_nota2.get())
        nota3       = float(ent_nota3.get())
    except ValueError:
        messagebox.showerror("Error de datos", "Verifica que los valores numéricos sean correctos.")
        return

    if clases <= 0:
        messagebox.showwarning("Error", "Las clases programadas deben ser mayor a 0.")
        return
    if asistencias < 0 or asistencias > clases:
        messagebox.showwarning("Error", "Las asistencias no pueden ser negativas ni superar las clases programadas.")
        return
    for nota in [nota1, nota2, nota3]:
        if nota < 0 or nota > 100:
            messagebox.showwarning("Error", "Las notas deben estar entre 0 y 100.")
            return
    porcentaje = calcular_porcentaje_asistencia(asistencias, clases)
    promedio   = calcular_promedio(nota1, nota2, nota3)
    estado     = determinar_estado(promedio, porcentaje)
    estudiantes.append({
        "nombre":    nombre,
        "promedio":  round(promedio, 2),
        "asistencia":round(porcentaje, 2),
        "estado":    estado
    })
    colores_estado = {
        "APROBADO":                   COLOR_APROBADO,
        "REPROBADO POR NOTA":         COLOR_REPROBADO,
        "REPROBADO POR ASISTENCIA":   COLOR_ADVERTENCIA,
    }
    color = colores_estado.get(estado, COLOR_TEXTO)

    lbl_resultado.config(
        text=(f"  {nombre}\n"
              f"  Promedio: {round(promedio, 2)}   |   Asistencia: {round(porcentaje, 2)}%\n"
              f"  Estado: {estado}"),
        fg=color
    )
    for e in [ent_nombre, ent_clases, ent_asistencias, ent_nota1, ent_nota2, ent_nota3]:
        e.delete(0, tk.END)

    actualizar_tabla()
    actualizar_grafica()


def limpiar_todo():
    if not estudiantes:
        return
    if messagebox.askyesno("Confirmar", "¿Deseas borrar todos los registros?"):
        estudiantes.clear()
        lbl_resultado.config(text="Resultado: —", fg=COLOR_TEXTO)
        actualizar_tabla()
        actualizar_grafica()


tk.Button(
    frame_izq, text="✔  Registrar Estudiante", command=registrar,
    font=fuente_boton, bg=COLOR_BOTON, fg=COLOR_BOTON_TEXT,
    relief="flat", padx=10, pady=6, cursor="hand2", activebackground="#5a4ad1",
    activeforeground="white"
).grid(row=8, column=0, columnspan=2, sticky="ew", pady=(10, 4))

tk.Button(
    frame_izq, text="🗑  Limpiar Todo", command=limpiar_todo,
    font=fuente_boton, bg="#3a3a50", fg=COLOR_TEXTO,
    relief="flat", padx=10, pady=6, cursor="hand2", activebackground="#555570",
    activeforeground="white"
).grid(row=9, column=0, columnspan=2, sticky="ew", pady=(0, 4))

frame_der = tk.Frame(frame_main, bg=COLOR_FONDO)
frame_der.pack(side="left", fill="both", expand=True, padx=(14, 0))
tk.Label(frame_der, text="Lista de Estudiantes", font=("Segoe UI", 11, "bold"),
         bg=COLOR_FONDO, fg=COLOR_ACENTO).pack(anchor="w")

frame_tabla = tk.Frame(frame_der, bg=COLOR_PANEL, padx=6, pady=6)
frame_tabla.pack(fill="x")

ENCABEZADO = f"{'Nombre':<20} {'Promedio':>8} {'Asistencia':>10} {'Estado':<28}"
tk.Label(frame_tabla, text=ENCABEZADO, font=("Consolas", 9, "bold"),
         bg=COLOR_PANEL, fg=COLOR_ACENTO, anchor="w").pack(fill="x")
tk.Frame(frame_tabla, bg=COLOR_ACENTO, height=1).pack(fill="x", pady=2)

texto_tabla = tk.Text(frame_tabla, font=fuente_tabla, bg=COLOR_PANEL, fg=COLOR_TEXTO,
                      relief="flat", height=8, width=60,
                      state="disabled", cursor="arrow")
texto_tabla.pack(fill="x")

texto_tabla.tag_configure("aprobado",   foreground=COLOR_APROBADO)
texto_tabla.tag_configure("rep_nota",   foreground=COLOR_REPROBADO)
texto_tabla.tag_configure("rep_asis",   foreground=COLOR_ADVERTENCIA)


def actualizar_tabla():
    texto_tabla.config(state="normal")
    texto_tabla.delete("1.0", tk.END)
    for e in estudiantes:
        linea = f"{e['nombre']:<20} {e['promedio']:>8} {e['asistencia']:>9}% {e['estado']:<28}\n"
        if e["estado"] == "APROBADO":
            tag = "aprobado"
        elif e["estado"] == "REPROBADO POR NOTA":
            tag = "rep_nota"
        else:
            tag = "rep_asis"
        texto_tabla.insert(tk.END, linea, tag)
    texto_tabla.config(state="disabled")
tk.Label(frame_der, text="Resumen General", font=("Segoe UI", 11, "bold"),
         bg=COLOR_FONDO, fg=COLOR_ACENTO).pack(anchor="w", pady=(10, 0))

fig, ax = plt.subplots(figsize=(4.5, 2.8))
fig.patch.set_facecolor(COLOR_PANEL)
ax.set_facecolor(COLOR_PANEL)

canvas = FigureCanvasTkAgg(fig, master=frame_der)
canvas.get_tk_widget().pack(fill="both", expand=True)


def actualizar_grafica():
    ax.clear()
    ax.set_facecolor(COLOR_PANEL)

    aprobados  = sum(1 for e in estudiantes if e["estado"] == "APROBADO")
    rep_nota   = sum(1 for e in estudiantes if e["estado"] == "REPROBADO POR NOTA")
    rep_asis   = sum(1 for e in estudiantes if e["estado"] == "REPROBADO POR ASISTENCIA")
    total      = len(estudiantes)

    if total == 0:
        ax.text(0.5, 0.5, "Sin datos aún", ha="center", va="center",
                color=COLOR_TEXTO, fontsize=11, transform=ax.transAxes)
        canvas.draw()
        return

    categorias = ["Aprobados", "Rep. Nota", "Rep. Asistencia"]
    valores    = [aprobados, rep_nota, rep_asis]
    colores    = [COLOR_APROBADO, COLOR_REPROBADO, COLOR_ADVERTENCIA]

    barras = ax.bar(categorias, valores, color=colores, width=0.5, edgecolor="none")

    for barra, val in zip(barras, valores):
        if val > 0:
            ax.text(barra.get_x() + barra.get_width() / 2, barra.get_height() + 0.05,
                    str(val), ha="center", va="bottom", color=COLOR_TEXTO, fontsize=10, fontweight="bold")

    ax.set_ylabel("Cantidad", color=COLOR_TEXTO, fontsize=9)
    ax.set_title(f"Total registrados: {total}", color=COLOR_TEXTO, fontsize=10)
    ax.tick_params(colors=COLOR_TEXTO, labelsize=9)
    for spine in ax.spines.values():
        spine.set_edgecolor(COLOR_ENTRADA)
    ax.yaxis.set_major_locator(plt.MaxNLocator(integer=True))

    canvas.draw()
actualizar_grafica()
frame_footer = tk.Frame(ventana, bg=COLOR_PANEL, pady=6)
frame_footer.pack(fill="x", side="bottom")

tk.Label(frame_footer,
         text="SIRA v2.0  |  Programación I  |  Ingresa los datos y presiona 'Registrar Estudiante'",
         font=("Segoe UI", 9), bg=COLOR_PANEL, fg="#888899").pack()
ventana.mainloop()
