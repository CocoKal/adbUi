# presentation/components/log_panel.py
import flet as ft
from theme import BORDER, FONT_MONO

# Entrées de démo
_DEMO_LOGS = [
    ("10:42:01", "INFO",    "#4A7A9B", "Connexion au device Pixel 7...",        "#7A7770"),
    ("10:42:02", "SUCCESS", "#2E6645", "Device trouvé : emulator-5554",         "#6EE09A"),
    ("10:42:03", "SUCCESS", "#2E6645", "5 packages récupérés",                  "#6EE09A"),
]


class LogPanel(ft.Container):
    def __init__(self):
        def _build_line(ts: str, lvl: str, lvl_color: str, msg: str, msg_color: str) -> ft.Text:
            return ft.Text(
                spans=[
                    ft.TextSpan(f"[{ts}] ", style=ft.TextStyle(color="#4A4743")),
                    ft.TextSpan(f"[{lvl}] ", style=ft.TextStyle(color=lvl_color, weight=ft.FontWeight.W_600)),
                    ft.TextSpan(msg, style=ft.TextStyle(color=msg_color)),
                ],
                size=11,
                font_family=FONT_MONO,
                selectable=True,
            )

        log_view = ft.ListView(
            controls=[_build_line(*entry) for entry in _DEMO_LOGS],
            auto_scroll=True,
            spacing=0,
            expand=True,
        )

        super().__init__(
            content=log_view,
            bgcolor="#252320",
            border=ft.border.all(1, "#302E2A"),
            border_radius=14,
            padding=ft.padding.symmetric(horizontal=14, vertical=11),
            height=80,
        )
