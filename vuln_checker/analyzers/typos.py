import re

# Palabras clave de Python para comparar posibles typos
PYTHON_KEYWORDS = {
    "def", "class", "import", "from", "return", "if", "else",
    "elif", "while", "for", "try", "except", "with", "as", "True", "False", "None"
}

def analyze_typos(filename: str):
    """Busca errores de tipeo en palabras clave (ej: retrun en lugar de return)."""
    findings = []
    with open(filename, "r", encoding="utf-8") as f:
        lines = f.readlines()

    for idx, line in enumerate(lines, start=1):
        words = re.findall(r"[A-Za-z_]+", line)
        for w in words:
            if len(w) > 3 and any(abs(len(w) - len(k)) <= 2 for k in PYTHON_KEYWORDS):
                if w not in PYTHON_KEYWORDS:
                    for k in PYTHON_KEYWORDS:
                        if levenshtein_distance(w, k) == 1:
                            findings.append(f"[?] Posible error de tipeo '{w}' en {filename}, línea {idx}. Quizás quisiste escribir '{k}'")
    return findings

def levenshtein_distance(a, b):
    """Calcula distancia de Levenshtein entre dos strings."""
    dp = [[i + j if i * j == 0 else 0 for j in range(len(b)+1)] for i in range(len(a)+1)]
    for i in range(1, len(a)+1):
        for j in range(1, len(b)+1):
            dp[i][j] = min(
                dp[i-1][j] + 1,
                dp[i][j-1] + 1,
                dp[i-1][j-1] + (0 if a[i-1] == b[j-1] else 1)
            )
    return dp[len(a)][len(b)]
