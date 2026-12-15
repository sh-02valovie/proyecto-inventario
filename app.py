import sqlite3
from flask import Flask, render_template, request, redirect

app = Flask(__name__)
DB = "inventario.db"

def conectar():
    conn = sqlite3.connect(DB)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

def crear_tablas():
    conn = conectar()
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS tipo (tipoid INTEGER PRIMARY KEY AUTOINCREMENT, nombre TEXT)")
    cur.execute("CREATE TABLE IF NOT EXISTS cliente (clienteid INTEGER PRIMARY KEY AUTOINCREMENT, nombre TEXT)")
    cur.execute("""
        CREATE TABLE IF NOT EXISTS producto (
            codigo INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            tipoid INTEGER,
            clienteid INTEGER,
            FOREIGN KEY (tipoid) REFERENCES tipo(tipoid),
            FOREIGN KEY (clienteid) REFERENCES cliente(clienteid)
        )
    """)
    if cur.execute("SELECT COUNT(*) FROM tipo").fetchone()[0] == 0:
        cur.executemany("INSERT INTO tipo (nombre) VALUES (?)", [("Electrónica",), ("Alimentos",), ("Limpieza",)])
    if cur.execute("SELECT COUNT(*) FROM cliente").fetchone()[0] == 0:
        cur.executemany("INSERT INTO cliente (nombre) VALUES (?)", [("Bodega Central",), ("Tienda El Sol",)])
    if cur.execute("SELECT COUNT(*) FROM producto").fetchone()[0] == 0:
        cur.executemany(
            "INSERT INTO producto (nombre, tipoid, clienteid) VALUES (?, ?, ?)",
            [("Teclado USB", 1, 1), ("Arroz 5kg", 2, 2)]
        )
    conn.commit()
    conn.close()

@app.route("/", methods=["GET", "POST"])
def inicio():
    crear_tablas()
    conn = conectar()
    cur = conn.cursor()

    if request.method == "POST":
        accion = request.form["accion"]
        codigo = request.form["codigo"]
        nombre = request.form["nombre"]
        tipoid = request.form["tipoid"] or None
        clienteid = request.form["clienteid"] or None

        if accion == "agregar" and nombre:
            cur.execute("INSERT INTO producto (nombre, tipoid, clienteid) VALUES (?, ?, ?)", (nombre, tipoid, clienteid))
        elif accion == "modificar" and codigo and nombre:
            cur.execute("UPDATE producto SET nombre=?, tipoid=?, clienteid=? WHERE codigo=?", (nombre, tipoid, clienteid, codigo))
        elif accion == "borrar" and codigo:
            cur.execute("DELETE FROM producto WHERE codigo=?", (codigo,))
        conn.commit()
        conn.close()
        return redirect("/")

    productos = cur.execute("""
        SELECT p.codigo, p.nombre, t.nombre, c.nombre
        FROM producto p
        LEFT JOIN tipo t ON p.tipoid = t.tipoid
        LEFT JOIN cliente c ON p.clienteid = c.clienteid
    """).fetchall()
    tipos = cur.execute("SELECT tipoid, nombre FROM tipo").fetchall()
    clientes = cur.execute("SELECT clienteid, nombre FROM cliente").fetchall()
    conn.close()

    return render_template("index.html", productos=productos, tipos=tipos, clientes=clientes)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True) 
