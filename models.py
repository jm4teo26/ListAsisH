"""
Modelos de datos y helpers para acceder a los datos.
"""

from datetime import date
import uuid

# ── Datos mock en memoria (simulan la BD) ──────────────────────────────────────
PROFESORES = [
    {"id": 1, "nombre": "Carlos",  "apellidos": "Ramírez Leal",  "email": "carlos.ramirez@escuela.edu"},
    {"id": 2, "nombre": "María",   "apellidos": "López Herrera", "email": "maria.lopez@escuela.edu"},
]

ALUMNOS = [
    {"id": 1, "matricula": "A001", "nombre": "Luis",  "apellidos": "García Torres",   "email": "luis.garcia@alumnos.edu",    "codigo_qr": str(uuid.uuid4()), "activo": True},
    {"id": 2, "matricula": "A002", "nombre": "Ana",   "apellidos": "Martínez Ruiz",   "email": "ana.martinez@alumnos.edu",   "codigo_qr": str(uuid.uuid4()), "activo": True},
    {"id": 3, "matricula": "A003", "nombre": "Pedro", "apellidos": "Sánchez Mora",    "email": "pedro.sanchez@alumnos.edu",  "codigo_qr": str(uuid.uuid4()), "activo": True},
    {"id": 4, "matricula": "A004", "nombre": "Sofía", "apellidos": "Hernández Cruz",  "email": "sofia.hernandez@alumnos.edu","codigo_qr": str(uuid.uuid4()), "activo": True},
    {"id": 5, "matricula": "A005", "nombre": "Diego", "apellidos": "Reyes Ibarra",    "email": "diego.reyes@alumnos.edu",   "codigo_qr": str(uuid.uuid4()), "activo": True},
]

MATERIAS = [
    {"id": 1, "clave": "BD-101",  "nombre": "Bases de Datos",        "id_profesor": 1},
    {"id": 2, "clave": "PRG-202", "nombre": "Programación Web",       "id_profesor": 2},
    {"id": 3, "clave": "RDX-303", "nombre": "Redes de Computadoras",  "id_profesor": 1},
]

INSCRIPCIONES = [
    {"id": 1, "id_alumno": 1, "id_materia": 1}, {"id": 2,  "id_alumno": 2, "id_materia": 1},
    {"id": 3, "id_alumno": 3, "id_materia": 1}, {"id": 4,  "id_alumno": 4, "id_materia": 1},
    {"id": 5, "id_alumno": 5, "id_materia": 1}, {"id": 6,  "id_alumno": 1, "id_materia": 2},
    {"id": 7, "id_alumno": 2, "id_materia": 2}, {"id": 8,  "id_alumno": 3, "id_materia": 3},
    {"id": 9, "id_alumno": 4, "id_materia": 3},
]

SESIONES = [
    {"id": 1, "id_materia": 1, "fecha": date.today().isoformat(), "hora_inicio": "08:00"},
    {"id": 2, "id_materia": 2, "fecha": date.today().isoformat(), "hora_inicio": "10:00"},
]

ASISTENCIAS = [
    {"id": 1, "id_sesion": 1, "id_alumno": 1, "estado": "presente", "hora_registro": "08:03"},
    {"id": 2, "id_sesion": 1, "id_alumno": 2, "estado": "presente", "hora_registro": "08:05"},
    {"id": 3, "id_sesion": 1, "id_alumno": 3, "estado": "tarde",    "hora_registro": "08:22"},
    {"id": 4, "id_sesion": 1, "id_alumno": 4, "estado": "ausente",  "hora_registro": "—"},
]

# ── Helpers ────────────────────────────────────────────────────────────────────
def get_alumno(id_):
    return next((a for a in ALUMNOS if a["id"] == id_), None)

def get_materia(id_):
    return next((m for m in MATERIAS if m["id"] == id_), None)

def get_sesion(id_):
    return next((s for s in SESIONES if s["id"] == id_), None)

def get_profesor(id_):
    return next((p for p in PROFESORES if p["id"] == id_), None)

def alumnos_en_materia(id_materia):
    ids = [i["id_alumno"] for i in INSCRIPCIONES if i["id_materia"] == id_materia]
    return [a for a in ALUMNOS if a["id"] in ids]
