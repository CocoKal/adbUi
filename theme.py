# presentation/theme.py
import flet as ft

# ── Surfaces ──────────────────────────────────────────────
BG           = "#2A2825"
SURFACE      = "#312F2B"
CARD         = "#3A3733"
CARD_HOVER   = "#403D39"
INPUT_BG     = "#2E2C28"
DROPDOWN_BG  = "#252320"
STATUSBAR_BG = "#1E1C19"
LOG_BG       = "#252320"
TITLEBAR_BG  = "#252320"

# ── Borders ───────────────────────────────────────────────
BORDER       = "#4A4743"
BORDER_LIGHT = "#423F3B"

# ── Text ──────────────────────────────────────────────────
TEXT_PRIMARY   = "#EDE9E3"
TEXT_SECONDARY = "#9E9A93"
TEXT_MUTED     = "#6A6760"

# ── Accent ────────────────────────────────────────────────
ACCENT = "#7DC4FF"

# ── Semantic action colors ────────────────────────────────
CLR_DEPLOY   = "#7DC4FF"; CLR_DEPLOY_BG   = "#1E2E40"; CLR_DEPLOY_BDR   = "#2A3F55"
CLR_RESET    = "#C4A8FF"; CLR_RESET_BG    = "#28203E"; CLR_RESET_BDR    = "#372C52"
CLR_LOG      = "#6EE09A"; CLR_LOG_BG      = "#1A2E22"; CLR_LOG_BDR      = "#234530"
CLR_VERSIONS = "#FFAD6B"; CLR_VERSIONS_BG = "#322010"; CLR_VERSIONS_BDR = "#4A3018"
CLR_NEUTRAL  = "#7A7770"; CLR_NEUTRAL_BG  = "#3A3733"; CLR_NEUTRAL_BDR  = "#4A4743"
CLR_RADIO    = "#67E8F9"; CLR_RADIO_BG    = "#1A2830"; CLR_RADIO_BDR    = "#1E3A45"

# ── Package / install colors ──────────────────────────────
CLR_OK           = "#6EE09A"; CLR_OK_BG       = "#1A2E22"; CLR_OK_BDR       = "#234530"
CLR_PENDING      = "#FFAD6B"; CLR_PENDING_BG  = "#322010"; CLR_PENDING_BDR  = "#4A3018"
CLR_INSTALL      = "#7DC4FF"; CLR_INSTALL_BG  = "#1E2E40"; CLR_INSTALL_BDR  = "#2A3F55"
CLR_REINSTALL    = "#C4A8FF"; CLR_REINSTALL_BG= "#28203E"; CLR_REINSTALL_BDR= "#372C52"
CLR_DELETE       = "#FF9090"; CLR_DELETE_BG   = "#3A2020"; CLR_DELETE_BDR   = "#4E2A2A"

# ── Dep status ────────────────────────────────────────────
CLR_DEP_OK   = "#6EE09A"; CLR_DEP_OK_BG   = "#1A2E22"
CLR_DEP_WARN = "#FFAD6B"; CLR_DEP_WARN_BG = "#322010"
CLR_DEP_ERR  = "#FF9090"; CLR_DEP_ERR_BG  = "#3A2020"

# ── Layout ────────────────────────────────────────────────
RADIUS    = 14
RADIUS_SM = 8
FONT_MONO = "Courier New"


def card(content: ft.Control, padding: int = 15, **kwargs) -> ft.Container:
    return ft.Container(
        content=content,
        bgcolor=CARD,
        border=ft.border.all(1, BORDER),
        border_radius=RADIUS,
        padding=padding,
        **kwargs,
    )


def field_label(text: str) -> ft.Text:
    return ft.Text(
        value=text.upper(),
        size=10,
        weight=ft.FontWeight.W_700,
        color=TEXT_MUTED,
        style=ft.TextStyle(letter_spacing=1.2),
    )


def card_title(text: str) -> ft.Text:
    return ft.Text(
        value=text.upper(),
        size=11,
        weight=ft.FontWeight.W_700,
        color=TEXT_MUTED,
        style=ft.TextStyle(letter_spacing=1.4),
    )


def section_title(text: str) -> ft.Text:
    return ft.Text(
        value=text.upper(),
        size=10,
        weight=ft.FontWeight.W_700,
        color=TEXT_MUTED,
        style=ft.TextStyle(letter_spacing=1.2),
    )


def toggle_btn(
    label: str,
    active: bool,
    active_bg: str,
    active_color: str,
    on_click=None,
) -> ft.Container:
    return ft.Container(
        content=ft.Text(
            label,
            size=11,
            weight=ft.FontWeight.W_700,
            color=active_color if active else TEXT_MUTED,
            text_align=ft.TextAlign.CENTER,
            style=ft.TextStyle(letter_spacing=0.8),
        ),
        bgcolor=active_bg if active else ft.Colors.TRANSPARENT,
        border_radius=6,
        padding=ft.padding.symmetric(vertical=6),
        expand=True,
        on_click=on_click,
    )


def action_btn(
    label: str,
    icon: str,
    color: str,
    bgcolor: str,
    border_color: str,
    on_click=None,
) -> ft.Container:
    c = ft.Container(
        content=ft.Row(
            controls=[
                ft.Text(icon, size=12),
                ft.Text(label, size=10, weight=ft.FontWeight.W_600, color=color),
            ],
            spacing=5,
            alignment=ft.MainAxisAlignment.CENTER,
        ),
        bgcolor=bgcolor,
        border=ft.border.all(1, border_color),
        border_radius=RADIUS_SM,
        padding=ft.padding.symmetric(horizontal=6, vertical=8),
        expand=True,
        on_click=on_click,
    )

    def _hover(e):
        e.control.bgcolor = _brighten(bgcolor) if e.data == "true" else bgcolor
        e.control.update()

    c.on_hover = _hover
    return c


def _brighten(hex_color: str) -> str:
    """Éclaircit une couleur hex de ~20%."""
    hex_color = hex_color.lstrip("#")
    r, g, b = int(hex_color[0:2], 16), int(hex_color[2:4], 16), int(hex_color[4:6], 16)
    r = min(255, int(r * 1.25))
    g = min(255, int(g * 1.25))
    b = min(255, int(b * 1.25))
    return f"#{r:02x}{g:02x}{b:02x}"
