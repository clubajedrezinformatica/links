import reflex as rx
from links.styles.styles import Size as Size
from links.styles.colors import Color as Color
from links.styles import styles as styles


def navbar() -> rx.Component:
    return rx.hstack(
        rx.box(
            rx.text.span("mauro", color=Color.BACKGROUND_OPTIONAL.value),
            rx.text.span("_kein", color=Color.BACKGROUND.value),
            style=styles.navbar_title_style,
        ),
        padding_x="6",
        padding_y="4",
        bg=Color.PRIMARY.value,
        position="sticky",
        top="0",
        z_indez="999",
    )
