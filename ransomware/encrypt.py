"""Demonstração inofensiva: inventaria fixtures sem cifrar ou alterá-las."""

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
TEST_DIR = BASE_DIR / "arquivos_teste"
REPORT_PATH = BASE_DIR / "relatorio_simulacao.json"


def create_simulation_report(test_dir=TEST_DIR, report_path=REPORT_PATH):
    """Registra nomes de arquivos de teste; nunca altera seus conteúdos."""
    test_dir = Path(test_dir)
    report_path = Path(report_path)
    if not test_dir.is_dir():
        raise FileNotFoundError(f"Pasta de amostras não encontrada: {test_dir}")

    filenames = sorted(
        path.name for path in test_dir.iterdir()
        if path.is_file() and path.suffix.lower() == ".txt"
    )
    report = {
        "mode": "simulation_only",
        "files_observed": filenames,
        "originals_modified": False,
        "note": "Nenhum arquivo foi criptografado ou alterado.",
    }
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return report


def main():
    report = create_simulation_report()
    print("SIMULAÇÃO: nenhum arquivo foi criptografado ou alterado.")
    print(f"Amostras observadas: {len(report['files_observed'])}")
    print(f"Relatório local: {REPORT_PATH}")


if __name__ == "__main__":
    main()
