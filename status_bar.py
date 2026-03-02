# presentation/components/status_bar.py
import flet as ft
from theme import FONT_MONO

_DEPS = [
    ("ADB",     "#6EE09A", "#1A2E22"),
    ("AAPT",    "#6EE09A", "#1A2E22"),
    ("Jenkins", "#FFAD6B", "#322010"),
]


def _dep_badge(name: str, color: str, hover_bg: str) -> ft.Container:
    dot = ft.Container(
        width=5, height=5, border_radius=3,
        bgcolor=color,
        shadow=ft.BoxShadow(blur_radius=4, color=f"{color}88"),
    )
    label = ft.Text(
        name, size=10, font_family=FONT_MONO,
        weight=ft.FontWeight.W_600, color=color,
        style=ft.TextStyle(letter_spacing=0.8),
    )
    badge = ft.Container(
        content=ft.Row(
            controls=[dot, label],
            spacing=5,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        padding=ft.padding.symmetric(horizontal=9, vertical=2),
        border_radius=3,
    )

    def on_hover(e: ft.HoverEvent) -> None:
        badge.bgcolor = hover_bg if e.data == "true" else None
        try:
            badge.update()
        except Exception:
            pass

    badge.on_hover = on_hover
    return badge


def _sep() -> ft.Container:
    return ft.Container(width=1, height=12, bgcolor="#3A3733",
                        margin=ft.margin.symmetric(horizontal=3))


class StatusBar(ft.Container):
    def __init__(self):
        badges = []
        for i, (name, color, hover_bg) in enumerate(_DEPS):
            badges.append(_dep_badge(name, color, hover_bg))
            if i < len(_DEPS) - 1:
                badges.append(_sep())

        super().__init__(
            content=ft.Row(
                controls=[
                    ft.Text(
                        "v1.0.0",
                        size=10,
                        font_family=FONT_MONO,
                        color="#3A3733",
                        style=ft.TextStyle(letter_spacing=0.6),
                    ),
                    ft.Row(controls=badges, spacing=2),
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            bgcolor="#1E1C19",
            border=ft.border.only(top=ft.BorderSide(1, "#2A2825")),
            padding=ft.padding.symmetric(horizontal=14),
            height=26,
        )
