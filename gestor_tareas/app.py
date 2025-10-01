from flask_migrate import Flask, request, redirect, render_template
import json
import os

app = Flask(__name__)

# Variables globales
tareas = []
siguiente_id = 1

# -------------------------
# Persistencia en JSON
# -------------------------
def guardar_datos():
    with open("tareas.json", "w", encoding="utf-8") as f:
        json.dump({"siguiente_id": siguiente_id, "tareas": tareas}, f, ensure_ascii=False, indent=4)

def cargar_datos():
    global siguiente_id, tareas
    if os.path.exists("tareas.json"):
        with open("tareas.json", "r", encoding="utf-8") as f:
            data = json.load(f)
            tareas = data.get("tareas", [])
            siguiente_id = data.get("siguiente_id", 1)

# -------------------------
# Funciones de negocio
# -------------------------
def agregar_tarea(texto):
    global siguiente_id
    tareas.append({"id": siguiente_id, "texto": texto, "hecho": False})
    siguiente_id += 1
    guardar_datos()

def completar_tarea(id):
    for tarea in tareas:
        if tarea["id"] == id:
            tarea["hecho"] = True
            break
    guardar_datos()

# -------------------------
# Rutas
# -------------------------
@app.route("/")
def index():
    tareas_ordenadas = sorted(tareas, key=lambda t: t["hecho"])
    return render_template("index.html", tareas=tareas_ordenadas)

@app.route("/agregar", methods=["POST"])
def agregar():
    texto_tarea = request.form.get("texto_tarea")
    if texto_tarea:
        agregar_tarea(texto_tarea)
    return redirect("/")

@app.route("/completar/<int:id>")
def completar(id):
    completar_tarea(id)
    return redirect("/")

# -------------------------
# Inicio
# -------------------------
if __name__ == "__main__":
    cargar_datos()
    app.run(debug=True)
