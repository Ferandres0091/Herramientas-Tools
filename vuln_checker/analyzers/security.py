import ast

# Lista de funciones peligrosas que suelen ser inseguras
DANGEROUS_FUNCTIONS = ["eval", "exec", "compile", "os.system", "subprocess.Popen"]

def analyze_security(filename: str):
    """Analiza código Python en busca de funciones peligrosas."""
    findings = []
    with open(filename, "r", encoding="utf-8") as f:
        tree = ast.parse(f.read(), filename=filename)

    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id in DANGEROUS_FUNCTIONS:
                    findings.append(f"[!] Uso inseguro de {node.func.id} en {filename}, línea {node.lineno}")
            elif isinstance(node.func, ast.Attribute):
                func_name = f"{getattr(node.func.value, 'id', '')}.{node.func.attr}"
                if func_name in DANGEROUS_FUNCTIONS:
                    findings.append(f"[!] Uso inseguro de {func_name} en {filename}, línea {node.lineno}")
    return findings
