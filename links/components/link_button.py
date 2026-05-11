import reflex as rx
import links.styles.styles as styles
from links.styles.styles import Size as Size


def link_button(title: str, body: str, image: str, url: str) -> rx.Component:
    return rx.link(
        rx.button(
            rx.hstack(
                rx.image(
                    src=image,
                    # Usamos estilo directo para forzar al navegador
                    style={"width": "1.5em", "height": "1.5em", "min_width": "1.5em"},
                    alt=title,
                    object_fit="contain",
                ),
                rx.vstack(
                    rx.text(title, style=styles.button_title_style),
                    rx.text(body, style=styles.button_body_style),
                    align_items="start",
                    width="100%",
                ),
                width="100%",
                align="center",
            ),
            # Forzamos el botón a ser un bloque que ocupe todo el ancho
            style={
                "width": "100%", 
                "display": "flex", 
                "height": "auto",
                "padding": "1em"
            },
        ),
        href=url,
        is_external=True,
        style={"width": "100%", "text_decoration": "none", "display": "block"},
    )