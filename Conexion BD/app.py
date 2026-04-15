import sqlite3

conn = sqlite3.connect("instituto.db")

conn.execute(
    """
    CREATE TABLE IF NOT EXISTS cursos (
        id INTEGER PRIMARY KEY,
        descripcion TEXT NOT NULL,
        horas INTEGER NOT NULL
    )
    """
)

conn.execute(
    """
    CREATE TABLE IF NOT EXISTS estudiantes(
        id INTEGER PRIMARY KEY,
        nombre TEXT NOT NULL,
        apellidos TEXT NOT NULL,
        fecha_nacimiento DATE NOT NULL
    )   
    """  
)

conn.execute(
    """
     CREATE TABLE IF NOT EXISTS Inscripcionesbd(
         id INTEGER PRIMARY KEY,
         fecha TEXT NOT NULL,
         curso_id INTEGER NOT NULL,
         estudiante_id INTEGER NOT NULL,
         FOREIGN KEY (curso_id) REFERENCES cursos(id),
         FOREIGN KEY (estudiante_id) REFERENCES estudiantes(id)
    )
    """
)

# conn.execute(
#    """
#    INSERT INTO Inscripcionesbd (fecha, curso_id, estudiante_id)
#    VALUES
#    ('2024-10-31', 1, 1),
#    ('2025-02-11', 1, 2),
#    ('2026-03-30', 2, 2)
#    """  
# )
# conn.commit()


# conn.execute(
#    """
#    INSERT INTO cursos (descripcion,horas)
#    VALUES ('Python Avanzado', 30), 
#            ('C++ Basico', 25), 
#            ('HTML desde 0 hasta Experto', 70)
#    """   
# )

# conn.execute(
#    """
#    INSERT INTO estudiantes(nombre, apellidos, fecha_nacimiento)
#    VALUES ('Irene', 'Canobbio', '1991-03-29'),
#            ('Jesús', 'Jimenez', '1997-02-11'),
#            ('Claudia', 'Sheinbaum', '1962-06-24')
#    """
# )
# conn.commit()

#cursor = conn.execute("DELETE FROM cursos WHERE id IN (4, 5, 6)")

#cursor = conn.execute("DELETE FROM inscripciones WHERE id IS NULL")
#conn.commit()


print("\nCURSOS")
cursor = conn.execute("SELECT * FROM cursos")
for row in cursor:
    print(row)
    
print("\nESTUDIANTES")
cursor = conn.execute("SELECT * FROM estudiantes")
for fila in cursor:
    print(fila) 
    
print("\nINSCRIPCIONES")
cursor = conn.execute("SELECT * FROM Inscripcionesbd")
for fila in cursor:
    print(fila) 