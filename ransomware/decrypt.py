"""Demonstração de recuperação: os arquivos originais permanecem intactos."""

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
REPORT_PATH = BASE_DIR / "relatorio_simulacao.json"


def simulate_recovery(report_path=REPORT_PATH):
    """Lê o relatório e confirma que nada precisa ser descriptografado."""
    report_path = Path(report_path)
    if not report_path.is_file():
        raise FileNotFoundError(
            f"Relatório não encontrado: execute encrypt.py primeiro ({report_path})"
        )

    report = json.loads(report_path.read_text(encoding="utf-8"))
    if report.get("originals_modified") is not False:
        raise ValueError("Este relatório não confirma que as amostras estão intactas.")
    return {
        "status": "originals_intact",
        "files": report.get("files_observed", []),
        "note": "Nenhuma descriptografia foi necessária ou executada.",
    }


def main():
    result = simulate_recovery()
    print("SIMULAÇÃO: arquivos originais intactos; nenhuma descriptografia executada.")
    print(f"Amostras verificadas: {len(result['files'])}")


if __name__ == "__main__":
    main()
