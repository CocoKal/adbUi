# presentation/components/device_modal.py
import flet as ft
from theme import (
    INPUT_BG, BORDER, BORDER_LIGHT, CARD, CARD_HOVER,
    TEXT_PRIMARY, TEXT_SECONDARY, TEXT_MUTED, ACCENT, FONT_MONO,
    RADIUS_SM,
)

_DEMO_DEVICES = [
    ("Pixel 7",    "emulator-5554",     True,  True,  "Android 13"),
    ("Galaxy S22", "R5CX10ABCDE",       True,  True,  "Android 14"),
    ("Pixel 6a",   "192.168.1.42:5555", False, False, "Android 12"),
    ("OnePlus 11", "OP11-DEV-00421",    False, True,  "Android 13"),
]


class DeviceModal:
    def __init__(self, page: ft.Page, on_confirm=None):
        self._page       = page
        self._on_confirm = on_confirm
        self._selected   = {name: sel for name, _, sel, _, _ in _DEMO_DEVICES}

        # Refs directes sur les widgets mutables — pas de rebuild
        self._check_boxes: dict[str, ft.Container] = {}
        self._item_rows:   dict[str, ft.Container] = {}
        self._count_text   = ft.Text(self._count_label(), size=10,
                                     font_family=FONT_MONO, color=TEXT_MUTED)

        self._list_col = ft.Column(
            controls=[self._build_item(*dev) for dev in _DEMO_DEVICES],
            spacing=0,
        )

        self._dialog = ft.AlertDialog(
            modal=True,
            bgcolor="#252320",
            shape=ft.RoundedRectangleBorder(radius=16),
            content_padding=ft.padding.all(0),
            inset_padding=ft.padding.symmetric(horizontal=80, vertical=60),
            title=None,
            content=self._build_content(),
            actions=None,
        )

    # ── Public ────────────────────────────────────────────
    def open(self) -> None:
        if self._dialog not in self._page.overlay:
            self._page.overlay.append(self._dialog)
        self._dialog.open = True
        self._page.update()

    def _close(self) -> None:
        self._dialog.open = False
        self._page.update()

    # ── Build (une seule fois) ────────────────────────────
    def _build_content(self) -> ft.Container:
        header = ft.Container(
            content=ft.Row(
                controls=[
                    ft.Text("Sélectionner les devices", size=13,
                            weight=ft.FontWeight.W_700, color=TEXT_PRIMARY),
                    ft.Container(
                        content=ft.Text("✕", size=12, color=TEXT_MUTED,
                                        text_align=ft.TextAlign.CENTER),
                        width=28, height=28, border_radius=6,
                        alignment=ft.Alignment(0, 0),
                        on_click=lambda e: self._close(),
                        on_hover=lambda e: self._hover_close(e),
                    ),
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            padding=ft.padding.symmetric(horizontal=20, vertical=14),
            border=ft.border.only(bottom=ft.BorderSide(1, BORDER_LIGHT)),
        )

        search_field = ft.TextField(
            hint_text="Rechercher...",
            hint_style=ft.TextStyle(color=TEXT_MUTED, size=11),
            border=ft.InputBorder.NONE,
            text_size=11,
            color=TEXT_PRIMARY,
            text_style=ft.TextStyle(font_family=FONT_MONO),
            cursor_color=ACCENT,
            expand=True,
            on_change=self._on_search,
            content_padding=ft.padding.only(bottom=2),
        )

        search = ft.Container(
            content=ft.Row(
                controls=[ft.Text("🔍", size=11, color=TEXT_MUTED), search_field],
                spacing=8,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            bgcolor=INPUT_BG,
            border=ft.border.all(1, BORDER),
            border_radius=RADIUS_SM,
            padding=ft.padding.only(left=12, right=8, top=2, bottom=2),
            margin=ft.margin.symmetric(horizontal=16, vertical=10),
        )

        list_container = ft.Container(
            content=ft.Column(
                controls=[self._list_col],
                scroll=ft.ScrollMode.AUTO,
                spacing=0,
            ),
            height=200,
        )

        footer = ft.Container(
            content=ft.Row(
                controls=[
                    ft.Row(controls=[
                        self._count_text,
                        ft.Container(
                            content=ft.Row(
                                controls=[
                                    ft.Text("↺", size=11),
                                    ft.Text("Rafraîchir", size=10,
                                            weight=ft.FontWeight.W_600, color=TEXT_SECONDARY),
                                ],
                                spacing=4,
                            ),
                            bgcolor=CARD,
                            border=ft.border.all(1, BORDER),
                            border_radius=5,
                            padding=ft.padding.symmetric(horizontal=8, vertical=4),
                        ),
                    ], spacing=10),
                    ft.Row(controls=[
                        ft.Container(
                            content=ft.Text("Annuler", size=11,
                                            weight=ft.FontWeight.W_600, color=TEXT_SECONDARY),
                            bgcolor=CARD,
                            border=ft.border.all(1, BORDER),
                            border_radius=RADIUS_SM,
                            padding=ft.padding.symmetric(horizontal=14, vertical=7),
                            on_click=lambda e: self._close(),
                        ),
                        ft.Container(
                            content=ft.Text("Confirmer", size=11,
                                            weight=ft.FontWeight.W_600, color=ACCENT),
                            bgcolor="#1E2E40",
                            border=ft.border.all(1, "#2A3F55"),
                            border_radius=RADIUS_SM,
                            padding=ft.padding.symmetric(horizontal=14, vertical=7),
                            on_click=self._on_confirm_click,
                        ),
                    ], spacing=8),
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            bgcolor="#1E1C19",
            border=ft.border.only(top=ft.BorderSide(1, BORDER_LIGHT)),
            padding=ft.padding.symmetric(horizontal=16, vertical=10),
        )

        return ft.Container(
            content=ft.Column(
                controls=[header, search, list_container, footer],
                spacing=0,
                tight=True,
            ),
            width=420,
        )

    def _build_item(self, name: str, serial: str, selected: bool,
                    online: bool, meta: str) -> ft.Container:
        dot_color = "#6EE09A" if online else "#FF9090"

        check = ft.Container(
            width=16, height=16, border_radius=4,
            bgcolor="#1E2E40" if selected else INPUT_BG,
            border=ft.border.all(1, ACCENT if selected else BORDER),
            alignment=ft.Alignment(0, 0),
            content=ft.Text(
                "✓" if selected else "",
                size=10, color=ACCENT,
                text_align=ft.TextAlign.CENTER,
            ),
        )
        self._check_boxes[name] = check

        right_widget = (
            ft.Text(meta, size=10, color=TEXT_MUTED)
            if online else
            ft.Container(
                content=ft.Text("OFFLINE", size=9, weight=ft.FontWeight.W_700,
                                color="#FF9090"),
                bgcolor="#3A2020", border=ft.border.all(1, "#4E2A2A"),
                border_radius=3,
                padding=ft.padding.symmetric(horizontal=5, vertical=1),
            )
        )

        row = ft.Container(
            data=name,
            content=ft.Row(
                controls=[
                    check,
                    ft.Container(width=8, height=8, border_radius=4, bgcolor=dot_color),
                    ft.Column(
                        controls=[
                            ft.Text(name,   size=11, font_family=FONT_MONO,
                                    weight=ft.FontWeight.W_500, color=TEXT_PRIMARY),
                            ft.Text(serial, size=10, font_family=FONT_MONO,
                                    color=TEXT_MUTED),
                        ],
                        spacing=1, expand=True,
                    ),
                    right_widget,
                ],
                spacing=10,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            bgcolor="#1E2232" if selected else ft.Colors.TRANSPARENT,
            padding=ft.padding.symmetric(horizontal=16, vertical=9),
            border=ft.border.only(bottom=ft.BorderSide(1, BORDER_LIGHT)),
            on_click=lambda e, n=name: self._toggle_item(n),
        )
        self._item_rows[name] = row
        return row

    # ── Interactions — mutation directe, pas de rebuild ───
    def _toggle_item(self, name: str) -> None:
        self._selected[name] = not self._selected[name]
        sel   = self._selected[name]
        check = self._check_boxes[name]
        row   = self._item_rows[name]

        check.content.value = "✓" if sel else ""
        check.bgcolor       = "#1E2E40" if sel else INPUT_BG
        check.border        = ft.border.all(1, ACCENT if sel else BORDER)
        row.bgcolor         = "#1E2232" if sel else ft.Colors.TRANSPARENT
        self._count_text.value = self._count_label()

        # Un seul update groupé
        check.update()
        row.update()
        self._count_text.update()

    def _on_search(self, e: ft.ControlEvent) -> None:
        q = e.control.value.lower()
        for name, row in self._item_rows.items():
            serial = row.content.controls[2].controls[1].value.lower()
            row.visible = (q in name.lower() or q in serial)
        self._list_col.update()

    def _on_confirm_click(self, e: ft.ControlEvent) -> None:
        selected = [n for n, v in self._selected.items() if v]
        self._close()
        if self._on_confirm:
            self._on_confirm(selected)

    def _count_label(self) -> str:
        total = len(_DEMO_DEVICES)
        sel   = sum(1 for v in self._selected.values() if v)
        return f"{total} devices · {sel} sélectionné{'s' if sel > 1 else ''}"

    def _hover_close(self, e: ft.HoverEvent) -> None:
        e.control.bgcolor      = "#3A3733" if e.data == "true" else ft.Colors.TRANSPARENT
        e.control.content.color= "#FF5F57" if e.data == "true" else TEXT_MUTED
        e.control.update()
