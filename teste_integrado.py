
import flet as ft
import flet_notifications as ftn
import sqlite3
import os
import csv
import io

from pathlib import Path
from datetime import datetime, timedelta


def main(page: ft.Page):
    page.title = "ADA - Validação técnica"
    page.padding = 20
    page.scroll = ft.ScrollMode.AUTO

    pasta = Path(os.environ.get(
        "FLET_APP_STORAGE_DATA", os.getcwd()
    ))

    pasta.mkdir(parents=True, exist_ok=True)
    banco = pasta / "ada_validacao.db"

    notificacoes = ftn.Notifications()

    with sqlite3.connect(banco) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS registros (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                descricao TEXT NOT NULL
            )
        """)

    campo = ft.TextField(label="Novo registro")
    status = ft.Text("Pronto para testar.")
    lista = ft.Column()

    campo_csv = ft.TextField(
        label="Dados CSV",
        multiline=True,
        min_lines=3,
        max_lines=6
    )

    def informar(mensagem):
        status.value = mensagem
        page.update()

    def consultar():
        with sqlite3.connect(banco) as conn:
            return conn.execute(
                "SELECT id, descricao FROM registros ORDER BY id"
            ).fetchall()

    def atualizar():
        lista.controls = [
            ft.Text(f"{id}: {descricao}")
            for id, descricao in consultar()
        ]
        page.update()

    def salvar(e):
        texto = (campo.value or "").strip()

        if not texto:
            informar("Digite um registro.")
            return

        with sqlite3.connect(banco) as conn:
            conn.execute(
                "INSERT INTO registros (descricao) VALUES (?)",
                (texto,)
            )

        campo.value = ""
        atualizar()
        informar("Registro salvo no SQLite.")

    def excluir(e):
        with sqlite3.connect(banco) as conn:
            conn.execute("""
                DELETE FROM registros
                WHERE id = (SELECT MAX(id) FROM registros)
            """)

        atualizar()
        informar("Último registro removido.")

    def exportar(e):
        arquivo = io.StringIO()
        escritor = csv.writer(arquivo)
        escritor.writerow(["descricao"])

        for _, descricao in consultar():
            escritor.writerow([descricao])

        campo_csv.value = arquivo.getvalue()
        informar("CSV exportado. Copie o conteúdo.")

    def importar(e):
        try:
            leitor = csv.DictReader(
                io.StringIO(campo_csv.value or "")
            )

            if leitor.fieldnames != ["descricao"]:
                raise ValueError("Cabeçalho CSV inválido.")

            dados = [
                (linha["descricao"],)
                for linha in leitor
                if linha.get("descricao")
            ]

            if not dados:
                raise ValueError("Nenhum registro encontrado.")

            with sqlite3.connect(banco) as conn:
                conn.executemany(
                    "INSERT INTO registros (descricao) VALUES (?)",
                    dados
                )

            atualizar()
            informar(f"{len(dados)} registros importados.")

        except Exception as erro:
            informar(f"Erro na importação: {erro}")

    async def notificar(e):
        try:
            if await notificacoes.request_permissions():
                await notificacoes.show(
                    id=1,
                    title="ADA Prototype",
                    body="Notificação imediata funcionando!"
                )
                informar("Notificação enviada.")
            else:
                informar("Permissão não concedida.")

        except Exception as erro:
            informar(f"Erro: {erro}")

    async def agendar(e):
        try:
            if await notificacoes.request_permissions():
                await notificacoes.schedule(
                    id=2,
                    when=timedelta(seconds=60),
                    title="ADA Prototype",
                    body="Notificação agendada funcionando!"
                )

                horario = datetime.now() + timedelta(seconds=60)

                informar(
                    f"Agendada para {horario:%H:%M:%S}. "
                    "Você pode fechar o aplicativo."
                )
            else:
                informar("Permissão não concedida.")

        except Exception as erro:
            informar(f"Erro: {erro}")

    async def pendentes(e):
        try:
            dados = await notificacoes.get_pending()
            informar(f"Notificações pendentes: {len(dados)}")
        except Exception as erro:
            informar(f"Erro: {erro}")

    async def cancelar(e):
        try:
            await notificacoes.cancel_all_pending()
            informar("Agendamentos cancelados.")
        except Exception as erro:
            informar(f"Erro: {erro}")

    page.add(
        ft.SafeArea(
            content=ft.Column(
                controls=[
                    ft.Text("ADA Prototype", size=28),
                    ft.Text("Validação técnica multiplataforma"),
                    ft.Text(f"Plataforma: {page.platform}"),
                    ft.Divider(),

                    ft.Text("1. Banco de dados", size=20),
                    campo,
                    ft.Button("Salvar registro", on_click=salvar),
                    ft.Button("Excluir último", on_click=excluir),
                    lista,
                    ft.Divider(),

                    ft.Text("2. Exportação e importação", size=20),
                    campo_csv,
                    ft.Button("Exportar CSV", on_click=exportar),
                    ft.Button("Importar CSV", on_click=importar),
                    ft.Divider(),

                    ft.Text("3. Notificações", size=20),
                    ft.Button("Notificação imediata", on_click=notificar),
                    ft.Button("Agendar em 60 segundos", on_click=agendar),
                    ft.Button("Consultar pendentes", on_click=pendentes),
                    ft.Button("Cancelar agendamentos", on_click=cancelar),
                    ft.Divider(),

                    ft.Text("4. Resultado das operações", size=20),
                    status
                ]
            )
        )
    )

    atualizar()


ft.run(main)
