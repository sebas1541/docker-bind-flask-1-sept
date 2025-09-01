import json
import random
from datetime import datetime, timedelta

# Sample data for generating students
nombres = ["Juan", "Maria", "Carlos", "Ana", "Luis", "Elena", "Miguel", "Sofia", "David", "Laura", 
          "Pedro", "Carmen", "Jose", "Isabel", "Antonio", "Patricia", "Francisco", "Monica", "Daniel", "Rosa",
          "Manuel", "Teresa", "Rafael", "Angela", "Fernando", "Beatriz", "Alejandro", "Cristina", "Roberto", "Lucia",
          "Jorge", "Pilar", "Eduardo", "Mercedes", "Sergio", "Dolores", "Alberto", "Esperanza", "Victor", "Gloria",
          "Raul", "Amparo", "Enrique", "Consuelo", "Jaime", "Remedios", "Arturo", "Soledad", "Ignacio", "Nuria"]

apellidos = ["Perez", "Gomez", "Rodriguez", "Fernandez", "Lopez", "Martinez", "Sanchez", "Garcia", "Gonzalez", "Ruiz",
            "Diaz", "Moreno", "Jimenez", "Alvarez", "Romero", "Navarro", "Torres", "Dominguez", "Ramos", "Vazquez",
            "Castro", "Ortega", "Delgado", "Reyes", "Morales", "Iglesias", "Campos", "Vega", "Fuentes", "Carrasco",
            "Mendez", "Cruz", "Herrera", "Flores", "Espinosa", "Montero", "Lozano", "Guerrero", "Cano", "Prieto",
            "Nieto", "Cortes", "Leon", "Gallego", "Marin", "Santos", "Vargas", "Castillo", "Rubio", "Pascual"]

carreras = [
    "Ingeniería de Sistemas", "Ingeniería Electrónica", "Ingeniería Civil", "Ingeniería Industrial",
    "Matemáticas", "Física", "Química", "Biología", "Medicina", "Derecho", "Administración",
    "Contaduría", "Economía", "Psicología", "Arquitectura", "Diseño Gráfico"
]

facultades = {
    "Ingeniería de Sistemas": "Ingeniería",
    "Ingeniería Electrónica": "Ingeniería", 
    "Ingeniería Civil": "Ingeniería",
    "Ingeniería Industrial": "Ingeniería",
    "Matemáticas": "Ciencias",
    "Física": "Ciencias",
    "Química": "Ciencias",
    "Biología": "Ciencias",
    "Medicina": "Medicina",
    "Derecho": "Derecho",
    "Administración": "Ciencias Económicas",
    "Contaduría": "Ciencias Económicas",
    "Economía": "Ciencias Económicas",
    "Psicología": "Ciencias Sociales",
    "Arquitectura": "Arquitectura",
    "Diseño Gráfico": "Artes"
}

# Subject pools by career
materias_por_carrera = {
    "Ingeniería de Sistemas": [
        {"identifier": "MAT101", "name": "Matemáticas Discretas"},
        {"identifier": "PRO201", "name": "Programación"},
        {"identifier": "ALG301", "name": "Algoritmos"},
        {"identifier": "BD401", "name": "Bases de Datos"},
        {"identifier": "SIS501", "name": "Sistemas Distribuidos"}
    ],
    "Ingeniería Electrónica": [
        {"identifier": "ELE101", "name": "Electrónica Básica"},
        {"identifier": "CIR201", "name": "Circuitos"},
        {"identifier": "SEN301", "name": "Sensores"},
        {"identifier": "CON401", "name": "Control Automático"}
    ],
    "Matemáticas": [
        {"identifier": "CAL101", "name": "Cálculo I"},
        {"identifier": "ALG201", "name": "Álgebra Lineal"},
        {"identifier": "EST301", "name": "Estadística"},
        {"identifier": "ANA401", "name": "Análisis Matemático"}
    ],
    "Medicina": [
        {"identifier": "ANA101", "name": "Anatomía"},
        {"identifier": "FIS201", "name": "Fisiología"},
        {"identifier": "PAT301", "name": "Patología"},
        {"identifier": "FAR401", "name": "Farmacología"}
    ],
    "Derecho": [
        {"identifier": "CON101", "name": "Derecho Constitucional"},
        {"identifier": "CIV201", "name": "Derecho Civil"},
        {"identifier": "PEN301", "name": "Derecho Penal"},
        {"identifier": "LAB401", "name": "Derecho Laboral"}
    ]
}

def generate_random_date():
    start_date = datetime(1999, 1, 1)
    end_date = datetime(2005, 12, 31)
    random_date = start_date + timedelta(days=random.randint(0, (end_date - start_date).days))
    return random_date.strftime("%Y-%m-%d")

def generate_schedule():
    start_hour = random.randint(7, 16)
    end_hour = start_hour + random.randint(1, 3)
    return {
        "startTime": f"{start_hour:02d}:00",
        "endTime": f"{end_hour:02d}:00"
    }

def generate_subjects(carrera):
    # Get subjects for the career, fallback to engineering if not found
    materias = materias_por_carrera.get(carrera, materias_por_carrera["Ingeniería de Sistemas"])
    
    # Select 2-4 random subjects
    num_subjects = random.randint(2, min(4, len(materias)))
    selected_subjects = random.sample(materias, num_subjects)
    
    subjects = []
    for materia in selected_subjects:
        subjects.append({
            "identifier": materia["identifier"],
            "group": f"G-{random.randint(1, 3)}",
            "name": materia["name"],
            "schedule": generate_schedule()
        })
    
    return subjects

def generate_students():
    students = []
    used_names = set()
    
    for i in range(50):
        # Ensure unique name combinations
        while True:
            nombre = random.choice(nombres)
            apellido = random.choice(apellidos)
            name_combo = f"{nombre}_{apellido}"
            if name_combo not in used_names:
                used_names.add(name_combo)
                break
        
        carrera = random.choice(carreras)
        
        student = {
            "id": f"2025{str(i+1).zfill(3)}",
            "name": nombre,
            "surname": apellido,
            "major": carrera,
            "DOB": generate_random_date(),
            "faculty": facultades[carrera],
            "subjects": generate_subjects(carrera)
        }
        
        students.append(student)
    
    return students

if __name__ == "__main__":
    students = generate_students()
    with open('students.json', 'w', encoding='utf-8') as f:
        json.dump(students, f, ensure_ascii=False, indent=2)
    
    print(f"Generated {len(students)} students in students.json")
    print("First student preview:")
    print(json.dumps(students[0], ensure_ascii=False, indent=2))
