# presentation/components/configuration_panel.py
import flet as ft
from theme import (
    CARD, BORDER, INPUT_BG, CARD_HOVER,
    TEXT_PRIMARY, TEXT_SECONDARY, TEXT_MUTED, ACCENT,
    RADIUS_SM, FONT_MONO,
    field_label, card_title,
)
from device_modal import DeviceModal


class ConfigurationPanel(ft.Container):
    def __init__(self, page: ft.Page):
        self._page    = page
        self._mode    = "deb"
        self._source  = "jenkins"

        # État devices sélectionnés (démo : 1 par défaut)
        self._selected_devices: list[str] = ["Pixel 7"]

        # ── Champ devices ─────────────────────────────────
        self._chips_row = ft.Row(spacing=5, expand=True)
        self._sync_chips()

        self._device_field = ft.Container(
            content=ft.Row(
                controls=[
                    # Résumé chips
                    ft.Container(
                        content=ft.Row(
                            controls=[self._chips_row],
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        ),
                        bgcolor=INPUT_BG,
                        border=ft.border.all(1, BORDER),
                        border_radius=RADIUS_SM,
                        padding=ft.padding.symmetric(horizontal=10, vertical=7),
                        expand=True,
                    ),
                    # Bouton Gérer
                    ft.Container(
                        content=ft.Row(
                            controls=[
                                ft.Text("⊞", size=13, color=TEXT_SECONDARY),
                                ft.Text("Gérer", size=11, weight=ft.FontWeight.W_600, color=TEXT_SECONDARY),
                            ],
                            spacing=5,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        ),
                        bgcolor=CARD_HOVER,
                        border=ft.border.all(1, BORDER),
                        border_radius=RADIUS_SM,
                        padding=ft.padding.symmetric(horizontal=12, vertical=7),
                        on_click=self._open_device_modal,
                        on_hover=self._manage_btn_hover,
                    ),
                ],
                spacing=8,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
        )

        # ── Mode toggle ───────────────────────────────────
        self._deb_btn  = self._make_mode_btn("DEB",  True)
        self._term_btn = self._make_mode_btn("TERM", False)

        # ── Source toggle ─────────────────────────────────
        self._jenkins_btn = self._make_source_btn("⚙️", "Jenkins", True)
        self._local_btn   = self._make_source_btn("📁", "Local",   False)

        # ── Build panels ──────────────────────────────────
        self._panel_jenkins = self._build_jenkins_panel()
        self._panel_local   = self._build_local_panel()
        self._panel_local.visible = False

        content = ft.Column(
            controls=[
                card_title("Configuration"),
                ft.Container(height=2),

                # Devices
                field_label("Devices"),
                ft.Container(height=4),
                self._device_field,
                ft.Container(height=4),

                # Mode
                field_label("Mode"),
                ft.Container(height=4),
                ft.Container(
                    content=ft.Row(controls=[self._deb_btn, self._term_btn], spacing=3),
                    bgcolor=INPUT_BG,
                    border=ft.border.all(1, BORDER),
                    border_radius=RADIUS_SM,
                    padding=3,
                ),
                ft.Container(height=4),

                # Source
                field_label("Source du build"),
                ft.Container(height=4),
                ft.Container(
                    content=ft.Row(controls=[self._jenkins_btn, self._local_btn], spacing=3),
                    bgcolor=INPUT_BG,
                    border=ft.border.all(1, BORDER),
                    border_radius=RADIUS_SM,
                    padding=3,
                ),
                ft.Container(height=2),

                # Build panels
                self._panel_jenkins,
                self._panel_local,
            ],
            spacing=4,
        )

        super().__init__(
            content=content,
            bgcolor=CARD,
            border=ft.border.all(1, BORDER),
            border_radius=14,
            padding=15,
            expand=True,
            alignment=ft.Alignment(0, -1),
        )

    # ── Chips ─────────────────────────────────────────────
    def _sync_chips(self) -> None:
        self._chips_row.controls = [
            self._build_chip(name) for name in self._selected_devices
        ] if self._selected_devices else [
            ft.Text("Aucun device sélectionné", size=11, color=TEXT_MUTED)
        ]

    def _build_chip(self, name: str) -> ft.Container:
        return ft.Container(
            content=ft.Row(
                controls=[
                    ft.Container(width=5, height=5, border_radius=3, bgcolor="#6EE09A"),
                    ft.Text(name, size=10, font_family=FONT_MONO, color=ACCENT),
                ],
                spacing=5,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            bgcolor="#1E2E40",
            border=ft.border.all(1, "#2A3F55"),
            border_radius=5,
            padding=ft.padding.only(left=7, right=7, top=2, bottom=2),
        )

    # ── Modal ─────────────────────────────────────────────
    def _open_device_modal(self, e: ft.ControlEvent) -> None:
        DeviceModal(
            page=self._page,
            on_confirm=self._on_devices_confirmed,
        ).open()

    def _on_devices_confirmed(self, selected: list[str]) -> None:
        self._selected_devices = selected
        self._sync_chips()
        try:
            self._chips_row.update()
        except Exception:
            pass

    # ── Mode ──────────────────────────────────────────────
    def _make_mode_btn(self, label: str, active: bool) -> ft.Container:
        active_bg    = "#1E2E40" if label == "DEB" else "#28203E"
        active_color = ACCENT    if label == "DEB" else "#C4A8FF"
        return ft.Container(
            content=ft.Text(
                label, size=11, weight=ft.FontWeight.W_700,
                color=active_color if active else TEXT_MUTED,
                text_align=ft.TextAlign.CENTER,
                style=ft.TextStyle(letter_spacing=0.8),
            ),
            bgcolor=active_bg if active else ft.Colors.TRANSPARENT,
            border_radius=6,
            padding=ft.padding.symmetric(vertical=6),
            expand=True,
            on_click=lambda e, l=label: self._on_mode_click(l),
        )

    def _on_mode_click(self, label: str) -> None:
        self._mode = "deb" if label == "DEB" else "term"
        for btn, lbl in [(self._deb_btn, "DEB"), (self._term_btn, "TERM")]:
            is_active  = lbl == label
            this_bg    = "#1E2E40" if lbl == "DEB" else "#28203E"
            this_color = ACCENT    if lbl == "DEB" else "#C4A8FF"
            btn.bgcolor           = this_bg if is_active else ft.Colors.TRANSPARENT
            btn.content.color     = this_color if is_active else TEXT_MUTED
            try: btn.update()
            except Exception: pass

    # ── Source ────────────────────────────────────────────
    def _make_source_btn(self, icon: str, label: str, active: bool) -> ft.Container:
        return ft.Container(
            content=ft.Row(
                controls=[
                    ft.Text(icon, size=12),
                    ft.Text(label, size=11, weight=ft.FontWeight.W_600,
                            color=TEXT_PRIMARY if active else TEXT_MUTED),
                ],
                spacing=5,
                alignment=ft.MainAxisAlignment.CENTER,
            ),
            bgcolor=CARD_HOVER if active else ft.Colors.TRANSPARENT,
            border_radius=6,
            padding=ft.padding.symmetric(vertical=5),
            expand=True,
            on_click=lambda e, l=label: self._on_source_click(l),
        )

    def _on_source_click(self, label: str) -> None:
        self._source = "jenkins" if label == "Jenkins" else "local"
        for btn, lbl in [(self._jenkins_btn, "Jenkins"), (self._local_btn, "Local")]:
            is_active = lbl == label
            btn.bgcolor = CARD_HOVER if is_active else ft.Colors.TRANSPARENT
            btn.content.controls[1].color = TEXT_PRIMARY if is_active else TEXT_MUTED
            try: btn.update()
            except Exception: pass
        self._panel_jenkins.visible = (self._source == "jenkins")
        self._panel_local.visible   = (self._source == "local")
        try:
            self._panel_jenkins.update()
            self._panel_local.update()
        except Exception: pass

    # ── Build panels ──────────────────────────────────────
    def _build_jenkins_panel(self) -> ft.Column:
        return ft.Column(
            controls=[
                field_label("Build Jenkins"),
                ft.Container(height=4),
                ft.Row(
                    controls=[
                        ft.Dropdown(
                            options=[
                                ft.dropdown.Option("build-2024-02-28-#142"),
                                ft.dropdown.Option("build-2024-02-27-#141"),
                                ft.dropdown.Option("build-2024-02-26-#140"),
                            ],
                            value="build-2024-02-28-#142",
                            bgcolor=INPUT_BG,
                            border_color=BORDER,
                            border_radius=RADIUS_SM,
                            text_size=11,
                            color=TEXT_PRIMARY,
                            expand=True,
                        ),
                        ft.Container(
                            content=ft.Icon(ft.Icons.DOWNLOAD, size=20, color="#FFFFFF"),
                            width=46, height=46,
                            bgcolor="#1A6EBF",
                            border_radius=RADIUS_SM,
                            alignment=ft.Alignment(0, 0),
                            on_hover=lambda e: (
                                setattr(e.control, 'bgcolor', '#1A85E0' if e.data == 'true' else '#1A6EBF'),
                                e.control.update()
                            ),
                        ),
                    ],
                    spacing=6,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
            ],
            spacing=0,
        )

    def _build_local_panel(self) -> ft.Column:
        return ft.Column(
            controls=[
                field_label("Dossier APK local"),
                ft.Container(height=4),
                ft.Container(
                    content=ft.Row(
                        controls=[
                            ft.Text(
                                "Aucun dossier sélectionné...",
                                size=11, font_family=FONT_MONO, color=TEXT_MUTED,
                                expand=True, overflow=ft.TextOverflow.ELLIPSIS,
                            ),
                            ft.Container(
                                content=ft.Text("Parcourir", size=10,
                                                weight=ft.FontWeight.W_700, color=TEXT_SECONDARY),
                                bgcolor=CARD_HOVER,
                                border=ft.border.all(1, BORDER),
                                border_radius=4,
                                padding=ft.padding.symmetric(horizontal=8, vertical=3),
                            ),
                        ],
                        spacing=6,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                    bgcolor=INPUT_BG,
                    border=ft.border.all(1, BORDER),
                    border_radius=RADIUS_SM,
                    padding=ft.padding.symmetric(horizontal=10, vertical=7),
                ),
            ],
            spacing=0,
        )

    # ── Hover ─────────────────────────────────────────────
    def _manage_btn_hover(self, e: ft.HoverEvent) -> None:
        e.control.content.controls[0].color = TEXT_PRIMARY if e.data == "true" else TEXT_SECONDARY
        e.control.content.controls[1].color = TEXT_PRIMARY if e.data == "true" else TEXT_SECONDARY
        e.control.border = ft.border.all(1, "#6A6760" if e.data == "true" else BORDER)
        try: e.control.update()
        except Exception: pass
