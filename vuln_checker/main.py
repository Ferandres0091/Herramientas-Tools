from utils.file_loader import get_python_files
from analyzers.security import analyze_security
from analyzers.typos import analyze_typos
import datetime

def main():
    target_path = input("📂 Ingresá la carpeta del proyecto a analizar: ").strip()
    files = get_python_files(target_path)

    if not files:
        print("⚠️ No se encontraron archivos .py")
        return

    report_lines = []
    report_lines.append("<html><head><meta charset='utf-8'><title>Reporte de Análisis</title>")
    report_lines.append("<style>body{font-family:Arial;background:#fafafa;color:#333;padding:20px;}h2{color:#0066cc;} .ok{color:green;} .warn{color:red;} .typo{color:orange;}</style></head><body>")
    report_lines.append(f"<h1>Reporte de análisis - {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</h1>")

    for f in files:
        print(f"\n--- Analizando {f} ---")
        security_issues = analyze_security(f)
        typos = analyze_typos(f)

        report_lines.append(f"<h2>{f}</h2>")
        if not security_issues and not typos:
            print("✅ No se encontraron problemas")
            report_lines.append("<p class='ok'>✅ No se encontraron problemas</p>")
        else:
            for issue in security_issues:
                print(issue)
                report_lines.append(f"<p class='warn'>{issue}</p>")
            for issue in typos:
                print(issue)
                report_lines.append(f"<p class='typo'>{issue}</p>")

    report_lines.append("</body></html>")

    with open("reporte.html", "w", encoding="utf-8") as f:
        f.write("\n".join(report_lines))

    print("\n📄 Reporte generado: reporte.html (abrilo con tu navegador)")

if __name__ == "__main__":
    main()
