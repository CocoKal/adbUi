# presentation/components/monitoring_row.py
import flet as ft
from theme import (
    BORDER, CARD_HOVER, TEXT_PRIMARY, TEXT_MUTED, FONT_MONO,
    CLR_OK,       CLR_OK_BG,       CLR_OK_BDR,
    CLR_PENDING,  CLR_PENDING_BG,  CLR_PENDING_BDR,
    CLR_INSTALL,  CLR_INSTALL_BG,  CLR_INSTALL_BDR,
    CLR_REINSTALL, CLR_REINSTALL_BG, CLR_REINSTALL_BDR,
    CLR_DELETE,   CLR_DELETE_BG,   CLR_DELETE_BDR,
)


class MonitoringRow(ft.Container):
    def __init__(
        self,
        package_name: str,
        version: str,
        is_installed: bool,
    ):
        # ── Icône selon état ──────────────────────────────
        if is_installed:
            icon_text = "✅"
            icon_bg   = CLR_OK_BG
            icon_bdr  = CLR_OK_BDR
        else:
            icon_text = "📦"
            icon_bg   = "#2E2C28"
            icon_bdr  = BORDER

        pkg_icon = ft.Container(
            content=ft.Text(icon_text, size=14),
            width=28, height=28,
            border_radius=7,
            bgcolor=icon_bg,
            border=ft.border.all(1, icon_bdr),
            alignment=ft.Alignment(0, 0),
        )

        pkg_name = ft.Text(
            value=package_name,
            size=11,
            font_family=FONT_MONO,
            weight=ft.FontWeight.W_500,
            color=TEXT_PRIMARY,
            overflow=ft.TextOverflow.ELLIPSIS,
            expand=True,
        )

        # ── Badge version ─────────────────────────────────
        if is_installed:
            badge_color  = CLR_OK
            badge_bg     = CLR_OK_BG
            badge_bdr    = CLR_OK_BDR
            dot_color    = CLR_OK
        else:
            badge_color  = CLR_PENDING
            badge_bg     = CLR_PENDING_BG
            badge_bdr    = CLR_PENDING_BDR
            dot_color    = CLR_PENDING

        version_badge = ft.Container(
            content=ft.Row(
                controls=[
                    ft.Container(width=5, height=5, border_radius=3, bgcolor=dot_color),
                    ft.Text(f"v{version}", size=10, font_family=FONT_MONO,
                            weight=ft.FontWeight.W_500, color=badge_color),
                ],
                spacing=4,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            bgcolor=badge_bg,
            border=ft.border.all(1, badge_bdr),
            border_radius=4,
            padding=ft.padding.symmetric(horizontal=7, vertical=2),
        )

        # ── Boutons d'action ──────────────────────────────
        if is_installed:
            actions = ft.Row(
                controls=[
                    ft.Container(
                        content=ft.Row(
                            controls=[
                                ft.Text("🔄", size=11),
                                ft.Text("Réinstaller", size=10,
                                        weight=ft.FontWeight.W_600, color=CLR_REINSTALL),
                            ],
                            spacing=4,
                        ),
                        bgcolor=CLR_REINSTALL_BG,
                        border=ft.border.all(1, CLR_REINSTALL_BDR),
                        border_radius=5,
                        padding=ft.padding.symmetric(horizontal=9, vertical=4),
                    ),
                    ft.Container(
                        content=ft.Text("🗑", size=12),
                        bgcolor=CLR_DELETE_BG,
                        border=ft.border.all(1, CLR_DELETE_BDR),
                        border_radius=5,
                        padding=ft.padding.symmetric(horizontal=8, vertical=4),
                    ),
                ],
                spacing=5,
                alignment=ft.MainAxisAlignment.END,
            )
        else:
            actions = ft.Row(
                controls=[
                    ft.Container(
                        content=ft.Row(
                            controls=[
                                ft.Text("⬇", size=11),
                                ft.Text("Installer", size=10,
                                        weight=ft.FontWeight.W_600, color=CLR_INSTALL),
                            ],
                            spacing=4,
                        ),
                        bgcolor=CLR_INSTALL_BG,
                        border=ft.border.all(1, CLR_INSTALL_BDR),
                        border_radius=5,
                        padding=ft.padding.symmetric(horizontal=9, vertical=4),
                    ),
                ],
                alignment=ft.MainAxisAlignment.END,
            )

        super().__init__(
            content=ft.Row(
                controls=[
                    ft.Row(
                        controls=[pkg_icon, pkg_name],
                        spacing=8,
                        expand=3,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                    ft.Container(content=version_badge, expand=1),
                    ft.Container(content=actions, expand=2),
                ],
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            padding=ft.padding.symmetric(horizontal=16, vertical=6),
            border=ft.border.only(bottom=ft.BorderSide(1, BORDER)),
            on_hover=self._on_hover,
        )

    def _on_hover(self, e: ft.HoverEvent) -> None:
        self.bgcolor = CARD_HOVER if e.data == "true" else None
        try:
            self.update()
        except Exception:
            pass
