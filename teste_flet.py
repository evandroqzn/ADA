import flet as ft


def main(page: ft.Page):
    page.title = "ADA Prototype - Teste Flet"

    titulo = ft.Text(
        "Flet está funcionando!",
        size=24
    )

    campo = ft.TextField(
        label="Digite alguma coisa",
        width=300
    )

    resultado = ft.Text(
        "Aguardando interação..."
    )

    def testar_interacao(e):
        texto = campo.value.strip()

        if texto:
            resultado.value = f"Flet recebeu: {texto}"
        else:
            resultado.value = "Digite alguma coisa primeiro."

        page.update()

    botao = ft.Button(
        "Testar interação",
        on_click=testar_interacao
    )

    page.add(
        titulo,
        campo,
        botao,
        resultado
    )


ft.run(main)