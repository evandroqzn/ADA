import flet as ft
import flet_notifications as ftn


def main(page: ft.Page):
    page.title = "ADA - Teste de notificações"

    notificacoes = ftn.Notifications()

    async def notificar(e):
        if await notificacoes.request_permissions():
            await notificacoes.show(
                id=1,
                title="ADA Prototype",
                body="Notificação de teste!"
            )

    page.add(
        ft.SafeArea(
            content=ft.Column(
                controls=[
                    ft.Text("Teste de notificações", size=24),
                    ft.Button(
                        "Enviar notificação",
                        on_click=notificar
                    )
                ]
            )
        )
    )


ft.run(main)