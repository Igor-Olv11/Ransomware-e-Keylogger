"""Demonstração transparente sem hooks: não monitora o teclado."""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
LOG_PATH = BASE_DIR / "keylog_demo.txt"
DEMO_CONTENT = (
    "SIMULAÇÃO DIDÁTICA\n"
    "Nenhuma tecla foi capturada.\n"
    "Este arquivo contém apenas texto demonstrativo fixo.\n"
)


def write_demo_log(output_path=LOG_PATH):
    """Escreve conteúdo fixo para demonstrar um artefato de log local."""
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(DEMO_CONTENT, encoding="utf-8")
    return output_path


def main():
    output = write_demo_log()
    print("SIMULAÇÃO: nenhuma tecla foi capturada.")
    print(f"Arquivo demonstrativo local: {output}")


if __name__ == "__main__":
    main()
