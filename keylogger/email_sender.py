"""Cria um rascunho de e-mail local; não usa SMTP nem rede."""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DRAFT_PATH = BASE_DIR / "email_demo.eml"
DRAFT_CONTENT = (
    "To: aluno@example.invalid\n"
    "Subject: Demonstração local de segurança\n"
    "Content-Type: text/plain; charset=utf-8\n"
    "\n"
    "Simulação local: este rascunho não foi enviado.\n"
    "Nenhum dado de teclado foi coletado.\n"
)


def create_local_email_draft(output_path=DRAFT_PATH):
    """Salva um exemplo de mensagem sem transmitir qualquer informação."""
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(DRAFT_CONTENT, encoding="utf-8")
    return output_path


def main():
    output = create_local_email_draft()
    print("Rascunho de demonstração salvo localmente; não enviado.")
    print(f"Arquivo: {output}")


if __name__ == "__main__":
    main()
