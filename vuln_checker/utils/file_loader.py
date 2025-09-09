import os

def get_python_files(path: str):
    """Recorre recursivamente una carpeta y devuelve todos los .py"""
    py_files = []
    for root, _, files in os.walk(path):
        for f in files:
            if f.endswith(".py"):
                py_files.append(os.path.join(root, f))
    return py_files
