# presentation/main_view.py
import flet as ft
from theme import SURFACE, BORDER
from configuration_panel import ConfigurationPanel
from actions_panel import ActionsPanel
from monitoring_panel import MonitoringPanel
from log_panel import LogPanel
from status_bar import StatusBar


class MainView:
    def __init__(self, page: ft.Page):
        self._page = page
        self._setup_page()
        self._build()

    def _setup_page(self) -> None:
        self._page.window.width      = 760
        self._page.window.height     = 780
        self._page.window.title      = "Android Ops Manager"
        self._page.padding           = 0

    def _build(self) -> None:
        config_panel  = ConfigurationPanel(page=self._page)
        actions_panel = ActionsPanel()
        monitoring    = MonitoringPanel()
        log_panel     = LogPanel()
        status_bar    = StatusBar()

        body = ft.Container(
            content=ft.Column(
                controls=[
                    ft.Row(
                        controls=[config_panel, actions_panel],
                        spacing=10,
                        vertical_alignment=ft.CrossAxisAlignment.START,
                    ),
                    monitoring,
                    log_panel,
                ],
                spacing=8,
                expand=True,
            ),
            padding=ft.padding.all(12),
            expand=True,
        )

        window_content = ft.Container(
            content=ft.Column(
                controls=[body, status_bar],
                spacing=0,
                expand=True,
            ),
            bgcolor=SURFACE,
            expand=True,
            shadow=ft.BoxShadow(
                blur_radius=40, spread_radius=0,
                color=ft.Colors.with_opacity(0.35, ft.Colors.BLACK),
                offset=ft.Offset(0, 12),
            ),
        )

        self._page.add(
            ft.Container(content=window_content, expand=True)
        )
