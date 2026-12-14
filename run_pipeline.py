"""Orquestador multiplataforma: ejecuta todo el pipeline con un solo comando.

    python run_pipeline.py            # pipeline completo
    python run_pipeline.py --n-estimators 200 --max-depth 5
"""
import subprocess
import sys
import time

extra = sys.argv[1:]
STEPS = [
    ("1/4 Pruebas unitarias de validación", [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"]),
    ("2/4 Verificación del contrato de datos", [sys.executable, "data_validation.py"]),
    ("3/4 Entrenamiento (MLflow)", [sys.executable, "train.py", *extra]),
    ("4/4 Validación del modelo", [sys.executable, "validate_model.py"]),
]

t0 = time.time()
for title, cmd in STEPS:
    print(f"\n=== {title} ===")
    if subprocess.run(cmd).returncode != 0:
        sys.exit(f"\n[PIPELINE DETENIDO] Falló el paso: {title}")
print(f"\n[PIPELINE COMPLETO] {time.time() - t0:.1f}s. Resultados: 'mlflow ui' -> http://127.0.0.1:5000")
