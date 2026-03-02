# presentation/components/actions_panel.py
import flet as ft
from theme import (
    CARD, BORDER, BORDER_LIGHT, TEXT_MUTED,
    CLR_DEPLOY,   CLR_DEPLOY_BG,   CLR_DEPLOY_BDR,
    CLR_RESET,    CLR_RESET_BG,    CLR_RESET_BDR,
    CLR_LOG,      CLR_LOG_BG,      CLR_LOG_BDR,
    CLR_VERSIONS, CLR_VERSIONS_BG, CLR_VERSIONS_BDR,
    CLR_NEUTRAL,  CLR_NEUTRAL_BG,  CLR_NEUTRAL_BDR,
    CLR_RADIO,    CLR_RADIO_BG,    CLR_RADIO_BDR,
    RADIUS_SM,
    card_title, section_title, action_btn,
)


class ActionsPanel(ft.Container):
    def __init__(self):
        content = ft.Column(
            controls=[
                card_title("Actions"),
                ft.Container(height=10),

                # ── Section APK ───────────────────────────
                section_title("APK"),
                ft.Container(height=6),
                ft.Column(
                    controls=[
                        ft.Row(controls=[
                            action_btn("Deploy All",  "🚀", CLR_DEPLOY,   CLR_DEPLOY_BG,   CLR_DEPLOY_BDR),
                            action_btn("Reset All",   "🔄", CLR_RESET,    CLR_RESET_BG,    CLR_RESET_BDR),
                        ], spacing=6),
                        ft.Row(controls=[
                            action_btn("Extract Logs",     "📋", CLR_LOG,      CLR_LOG_BG,      CLR_LOG_BDR),
                            action_btn("Versions",         "🏷",  CLR_VERSIONS, CLR_VERSIONS_BG, CLR_VERSIONS_BDR),
                        ], spacing=6),
                        ft.Row(controls=[
                            action_btn("Clear Logs", "🧹", CLR_NEUTRAL, CLR_NEUTRAL_BG, CLR_NEUTRAL_BDR),
                            action_btn("Refresh",    "↻",  CLR_NEUTRAL, CLR_NEUTRAL_BG, CLR_NEUTRAL_BDR),
                        ], spacing=6),
                    ],
                    spacing=6,
                ),

                ft.Container(height=10),
                ft.Container(height=1, bgcolor=BORDER_LIGHT),
                ft.Container(height=10),

                # ── Section Radio ─────────────────────────
                section_title("Radio"),
                ft.Container(height=6),
                ft.Column(
                    controls=[
                        ft.Row(controls=[
                            action_btn("Button 1", "📡", CLR_RADIO, CLR_RADIO_BG, CLR_RADIO_BDR),
                            action_btn("Button 2", "📡", CLR_RADIO, CLR_RADIO_BG, CLR_RADIO_BDR),
                        ], spacing=6),
                        ft.Row(controls=[
                            action_btn("Button 3", "📡", CLR_RADIO, CLR_RADIO_BG, CLR_RADIO_BDR),
                            action_btn("Button 4", "📡", CLR_RADIO, CLR_RADIO_BG, CLR_RADIO_BDR),
                        ], spacing=6),
                    ],
                    spacing=6,
                ),
            ],
            spacing=0,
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
