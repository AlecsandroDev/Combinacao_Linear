import combinacao_linear as cl
import render_plane as pl
import flet as ft

def main(page: ft.Page):
    page.title = "Vetores com Navegação"
    page.scroll = ft.ScrollMode.AUTO
    page.window.maximized = True
    page.theme_mode = "dark"

    # Campos de entrada para vetores
    input_a1 = ft.TextField(label="Vetor 1 x", width=150)
    input_a2 = ft.TextField(label="Vetor 1 y", width=150)

    input_b1 = ft.TextField(label="Vetor 2 x", width=150)
    input_b2 = ft.TextField(label="Vetor 2 y", width=150)

    input_c1 = ft.TextField(label="Vetor Comparação x", width=150)
    input_c2 = ft.TextField(label="Vetor Comparação y", width=150)

    def enviar(e):
        try:
            # Validação
            valores = [
                input_a1.value, input_a2.value,
                input_b1.value, input_b2.value,
                input_c1.value, input_c2.value
            ]
            if any(v.strip() == "" for v in valores):
                _abrir_dialogo("⚠️ Erro", "Preencha todos os campos.")
                return

            # Conversão e chamada da função
            vetor_a = [int(input_a1.value), int(input_a2.value)]
            vetor_b = [int(input_b1.value), int(input_b2.value)]
            vetor_c = [int(input_c1.value), int(input_c2.value)]

            resultado = cl.combinacao_linear(vetor_a, vetor_b, vetor_c)


            # Interpretação Geométrica -> Multiplicando pelo valor de x e y do 3 vetor
            vetores = [
                [vetor_a[0], vetor_a[1], "red"],
                [vetor_b[0], vetor_b[1], "blue"],
                [vetor_c[0], vetor_c[1], "green"]
            ]

            # Salva o resultado e navega
            page.client_storage.set("resultado_texto", resultado)
            page.go("/resultado")

            try:
              pl.plt.close()
            except:
              pass
            
            pl.model_geometric(vetores)


            
        
        except ValueError:
            _abrir_dialogo("Erro", "Insira apenas números inteiros.")

    def _abrir_dialogo(titulo, mensagem):
        dlg = ft.AlertDialog(
            title=ft.Text(titulo),
            content=ft.Text(mensagem),
            actions=[ft.TextButton("OK", on_click=lambda e: _fechar_dialogo())]
        )
        page.dialog = dlg
        dlg.open = True
        page.update()

    def _fechar_dialogo():
        page.dialog.open = False
        page.update()

    def route_change(e):
        page.views.clear()

        if page.route == "/resultado":
            resultado = page.client_storage.get("resultado_texto") or "Nenhum resultado disponível"
            page.views.append(
                ft.View(
                    "/resultado",
                    controls=[
                        ft.Text("Resultado da Combinação Linear", size=25),
                        ft.Text(resultado, selectable=True),
                        ft.ElevatedButton("Voltar", on_click=lambda _: page.go("/"))
                    ]
                )
            )
        else:
            # Página principal
            page.views.append(
                ft.View(
                    "/",
                    controls=[
                        ft.Text("Insira dois valores para cada vetor", size=25),
                        ft.Row([input_a1, input_a2]),
                        ft.Row([input_b1, input_b2]),
                        ft.Row([input_c1, input_c2]),
                        ft.ElevatedButton("Enviar", on_click=enviar, bgcolor=ft.Colors.GREEN)
                    ]
                )
            )
        page.update()

    page.on_route_change = route_change
    page.go(page.route)

ft.app(target=main, view=ft.AppView.FLET_APP)
