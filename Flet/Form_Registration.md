import flet as ft

BG_TOP = "#1fc8ff"
BG_BOTTOM = "#22d3b3"
BRAND = "#19cdd0"
TEXT_MAIN = "#4b5f86"
FIELD_BG = "#eaf1fb"
BNT_ACTIVE = "#1fcbb8"
BTN_DISABLED = "#dce6f2"

def main(page: ft.Page):
    page.title = "Регистрация"
    page.padding = 0
    page.window.width = 860
    page.window.height = 850

    def make_field(label, password = False):
        return ft.TextField(
            label = label,
            label_style = ft.TextStyle(color=TEXT_MAIN, size = 14),
            password = password,
            can_reveal_password = password,
            filled = True,
            bgcolor = FIELD_BG,
            border_radius = 12,
            border_color = BRAND,
            border_width = 1,
            text_size = 15,
            color = TEXT_MAIN,
            cursor_color = BRAND,
            content_padding = ft.Padding.symmetric(horizontal = 14, vertical = 14),
            on_change = validate,
        )

    def validate(e = None):
        ok = (
            bool(first_name.value.strip())
            and "@" in email.value
            and len(password.value) >= 8
            and robot.value
        )
        submit.disabled = not ok
        page.update()

    def on_submit(e):
        page.show_dialog(
            ft.snackbar(content = ft.Text(f"аккаунт создан для: {first_name.value} {last_name.value}"))
        )
    first_name = make_field("First Name")
    last_name = make_field("Last Name")
    email = make_field("Email")
    password = make_field("Password", password= True)

    robot = ft.Checkbox(
        label = "I am not robot",
        label_style = ft.TextStyle(color=TEXT_MAIN, size = 14),
        active_color = BRAND,
        on_change = validate,
    )

    submit = ft.Button(
        content = "Submit",
        disabled = True,
        on_click = on_submit,
        height = 60,
        style = ft.ButtonStyle(
            color= ft.Colors.WHITE,
            bgcolor={
                ft.ControlState.DISABLED: BTN_DISABLED,
                ft.ControlState.DEFAULT: BNT_ACTIVE,
            },
            shape=ft.RoundedRectangleBorder(radius=22),
            elevation= 0,
            text_style= ft.TextStyle(size=16, weight=ft.FontWeight.BOLD),
        ),
    )

    card = ft.Container(
        width = 420,
        padding = ft.Padding.all(26),
        bgcolor = ft.Colors.WHITE,
        border_radius = 12,

        content = ft.Column(
            spacing = 12,
            horizontal_alignment = ft.CrossAxisAlignment.CENTER,
            controls = [
                ft.Text("Денис и Илья ООО - БИБА И БОБА", size = 36, weight = ft.FontWeight.W_600, color = BRAND),
                ft.Text("Делаем деньги из воздуха", size = 36, color = TEXT_MAIN),
                ft.Container(height = 6),
                first_name,
                last_name,
                email,
                password,
                ft.Row([robot], alignment = ft.MainAxisAlignment.START),
                ft.Row([submit]),
                ft.Text(
                    spans =[
                        ft.TextSpan("Абу аба бубу ыыыы"),
                        ft.TextSpan(
                            "Sign In",
                            style = ft.TextStyle(color=TEXT_MAIN, size = 14),
                            url ="https://google.com",
                        ),
                    ],
                    size = 12,
                    color = TEXT_MAIN,
                ),
            ],
        ),
    )
    submit.expand = True
    page.add(
        ft.Container(
            expand = True,
            gradient = ft.LinearGradient(
                begin = ft.Alignment.TOP_CENTER,
                end = ft.Alignment.BOTTOM_CENTER,
                colors= [BG_TOP, BG_BOTTOM],
            ),
            content = ft.Column(
                controls=[card],
                alignment = ft.MainAxisAlignment.CENTER,
                horizontal_alignment = ft.CrossAxisAlignment.CENTER,
                scroll = ft.ScrollMode.AUTO,
                expand = True,
            ),
        )
    )
ft.run(main)
