from flask import Flask, render_template, request, url_for, redirect
import sqlite3 as sql

app = Flask(__name__)

def init_database():
    conn = sql.connect("inventario.db")
    cursor = conn.cursor()
    
    cursor.execute("""
					CREATE TABLE IF NOT EXISTS productos(
						id INTEGER PRIMARY KEY,
						nombre TEXT NOT NULL,
						categoria TEXT NOT NULL,
						precio REAL NOT NULL,
						stock INTEGER NOT NULL
					)
                """)
    conn.commit()
    conn.close()
init_database()
    
@app.route("/")
def inicio():
    conn = sql.connect("inventario.db")
    conn.row_factory = sql.Row
    
    cursor = conn.cursor()
    cursor.execute("""
					SELECT * FROM productos
                """)
    
    productos = cursor.fetchall()
    conn.close()
    return render_template("index.html", productos=productos)

@app.route("/crear")
def crear():
    return render_template("crear.html")

@app.route("/registrar", methods=["POST"])
def registrar_producto():
    nombre = request.form.get("nombre")
    categoria = request.form.get("categoria")
    precio = request.form.get("precio")
    stock = request.form.get("stock", 0)
    
    conn = sql.connect("inventario.db")
    cursor = conn.cursor()
    
    cursor.execute("""
                    INSERT INTO productos (nombre, categoria, precio, stock)
                    VALUES (?, ?, ?, ?)
                    """, (nombre, categoria, precio, stock))
    conn.commit()
    conn.close()
    return redirect("/")

@app.route("/editar/<int:id>")
def editar_producto(id):
    conn = sql.connect("inventario.db")
    conn.row_factory = sql.Row
    cursor = conn.cursor()
    
    cursor.execute("""
                    SELECT * FROM productos WHERE id = ?
                """, (id,))
    producto = cursor.fetchone()
    conn.close()
    return render_template("edit.html", producto=producto)

@app.route("/update",methods=["POST"])
def actualizar_productos():
    id = request.form.get("id")
    nombre = request.form.get("nombre")
    categoria = request.form.get("categoria")
    precio = request.form.get("precio")
    stock = request.form.get("stock")
    
    conn = sql.connect("inventario.db")
    cursor = conn.cursor()
    
    cursor.execute(
        """UPDATE productos SET nombre = ?, categoria = ?, precio = ?, stock = ? WHERE id = ?""",
        (nombre, categoria, precio, stock, id),
    )
    conn.commit()
    conn.close()
    return redirect("/")

@app.route("/delete/<int:id>")
def eliminar_producto(id):
    conn = sql.connect("inventario.db")
    cursor = conn.cursor()
    
    cursor.execute("""
                    DELETE FROM productos WHERE id = ?
                """,(id,))
    
    conn.commit()
    conn.close()
    return redirect("/")



if __name__ == "__main__":
    app.run(debug=True, port=2300)
    