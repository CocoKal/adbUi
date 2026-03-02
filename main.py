# main.py
import flet as ft
from main_view import MainView


def main(page: ft.Page) -> None:
    MainView(page)


ft.run(main, assets_dir="assets")
