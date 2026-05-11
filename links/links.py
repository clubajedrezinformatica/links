import reflex as rx
from links.components.navbar import navbar
from links.views.header.header import header
from links.views.links.links import links
from links.components.footer import footer
from links.views.colleges.colleges import colleges
import links.styles.styles as styles
from links.styles.styles import Size as Size


# class State(rx.State):
#    pass


def index() -> rx.Component:
    return rx.box(
        navbar(),
        rx.center(
            rx.vstack(
                header(),
                links(),
                colleges(),
                width="100%",
                max_width=styles.MAX_WIDTH,
                align_items="stretch",
                spacing="8",
                padding_x="4",
                padding_y="8",
            ),
            width="100%",
        ),
        footer(),
    )


app = rx.App(stylesheets=styles.STYLESHEETS, style=styles.BASE_STYLE)
app.add_page(
    index,
    title="mauro_kein | Investigación, programación y docencia",
    description="Mi nombre es Mauro Kein. Soy investigador, docente y programador.",
)
