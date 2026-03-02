# presentation/components/monitoring_panel.py
import flet as ft
from theme import (
    CARD, BORDER, BORDER_LIGHT, TEXT_MUTED, SURFACE, FONT_MONO,
)
from monitoring_row import MonitoringRow

# Données de démo
_DEMO_PACKAGES = [
    ("com.example.myapp",      "1.4.5", True),
    ("com.example.dashboard",  "2.0.1", True),
    ("com.example.scanner",    "1.2.0", False),
    ("com.example.logger",     "0.9.3", True),
    ("com.example.updater",    "3.0.0", False),
]


class MonitoringPanel(ft.Container):
    def __init__(self):
        # Header
        header = ft.Container(
            content=ft.Row(
                controls=[
                    ft.Row(
                        controls=[
                            ft.Text("📱", size=13),
                            ft.Text(
                                "MONITORING APK",
                                size=11,
                                weight=ft.FontWeight.W_700,
                                color=TEXT_MUTED,
                                style=ft.TextStyle(letter_spacing=1.4),
                            ),
                        ],
                        spacing=6,
                    ),
                    ft.Container(
                        content=ft.Text(
                            f"{len(_DEMO_PACKAGES)} packages",
                            size=10,
                            font_family=FONT_MONO,
                            color=TEXT_MUTED,
                        ),
                        bgcolor=SURFACE,
                        border=ft.border.all(1, BORDER),
                        border_radius=20,
                        padding=ft.padding.symmetric(horizontal=8, vertical=2),
                    ),
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            padding=ft.padding.symmetric(horizontal=16, vertical=9),
            border=ft.border.only(bottom=ft.BorderSide(1, BORDER_LIGHT)),
        )

        # Colonnes header
        col_header = ft.Container(
            content=ft.Row(
                controls=[
                    ft.Container(
                        content=ft.Text("Package", size=10, weight=ft.FontWeight.W_600,
                                        color=TEXT_MUTED, style=ft.TextStyle(letter_spacing=1.0)),
                        expand=3,
                    ),
                    ft.Container(
                        content=ft.Text("Version", size=10, weight=ft.FontWeight.W_600,
                                        color=TEXT_MUTED, style=ft.TextStyle(letter_spacing=1.0)),
                        expand=1,
                    ),
                    ft.Container(
                        content=ft.Text("Actions", size=10, weight=ft.FontWeight.W_600,
                                        color=TEXT_MUTED, style=ft.TextStyle(letter_spacing=1.0)),
                        expand=2,
                        alignment=ft.Alignment(1, 0),
                    ),
                ],
            ),
            padding=ft.padding.symmetric(horizontal=16, vertical=7),
            border=ft.border.only(bottom=ft.BorderSide(1, BORDER_LIGHT)),
        )

        # Rows
        rows = ft.Column(
            controls=[
                MonitoringRow(
                    package_name=name,
                    version=version,
                    is_installed=installed,
                )
                for name, version, installed in _DEMO_PACKAGES
            ],
            spacing=0,
        )

        super().__init__(
            content=ft.Column(
                controls=[header, col_header, rows],
                spacing=0,
            ),
            bgcolor=CARD,
            border=ft.border.all(1, BORDER),
            border_radius=14,
            padding=0,
        )
