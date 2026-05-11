import reflex as rx
from links.components.link_button import link_button
from links.components.watch_button import watch_button, watch_button_deactivate
from links.components.title import title
from links.components.link_title import link_title
from links.styles.styles import Size as Size


def links() -> rx.Component:
    return rx.vstack(
        link_title("Ponencias"),
        rx.grid(
            # Envoltorio de la sección
            rx.vstack(
                rx.vstack(
                    link_button(
                        "'Continuidad y cambio en ediciones impresas y digitales'",
                        "13° Jornadas Internas del Centro de Estudios de Teoría y Crítica Literaria, UNLP",
                        "icons/book-solid.svg",
                        "https://idihcs.fahce.unlp.edu.ar/ctcl/jornada-interna/",
                    ),
                    watch_button_deactivate("#"),
                    width="100%",
                ),
                rx.vstack(
                    link_button(
                        "'Repensar la edición de literatura en tiempos digitales'",
                        "IX Jornadas de Graduadxs y Jóvenes Investigadores en Formación de la FaHCE",
                        "icons/book-open-solid.svg",
                        "https://www.fahce.unlp.edu.ar/facultad/noticias/en-octubre-seran-las-ix-jornadas-de-graduades-e-investigadorxs-en-formacion-de-la-fahce",
                    ),
                    watch_button(
                        "https://drive.google.com/file/d/1zGk4l_TcXljaCYJxHcZVhTU-gMY1Kiv7/view?usp=sharing"
                    ),
                    width="100%",
                ),
                rx.vstack(
                    link_button(
                        "'Investigación en el grado: avances y desafíos'",
                        "V Foro Académico de Letras y Lenguas Modernas, UdelaR",
                        "icons/magnifying-glass-plus-solid.svg",
                        "https://sites.google.com/view/falejelu2023",
                    ),
                    watch_button("https://www.youtube.com/watch?v=_DW4k_mUU7s"),
                    width="100%",
                ),
                rx.vstack(
                    link_button(
                        "'Nuevas formas de escribir, editar y leer en la era del Big Data'",
                        "V Foro Académico de Letras y Lenguas Modernas, UdelaR",
                        "icons/keyboard-solid.svg",
                        "https://sites.google.com/view/falejelu2023",
                    ),
                    watch_button(
                        "https://drive.google.com/file/d/1gPAgGogMjMd7sFty6d9mFUpWIDCrZUBE/view?usp=sharing",
                    ),
                    width="100%",
                ),
                rx.vstack(
                    link_button(
                        "'‘Wakefield’: entre la ficción paranoica y el género policial'",
                        "53a Jornadas de Estudios Americanos, UNSaM y AAEA - Comisión 10 Aula 402",
                        "icons/eye-solid.svg",
                        "https://noticias.unsam.edu.ar/2023/07/20/53a-jornadas-de-estudios-americanos-nuevas-iluminaciones-perspectivas-de-la-critica-y-el-arte-en-el-sxxi/",
                    ),
                    watch_button(
                        "https://drive.google.com/file/d/108FvYLGy-X47gep2PkT-nUBW-vqa1YW6/view?usp=sharing",
                    ),
                    width="100%",
                ),
                width="100%",
                align_items="stretch",
                gap=Size.DEFAULT_LESS.value,
            ),
            columns=rx.breakpoints(initial="1", sm="2", lg="3"),
            spacing="4",
            width="100%",
        ),

        link_title("Cursos y talleres"),
        rx.grid(
            rx.vstack(
                rx.vstack(
                    link_button(
                        "IA, Wikipedia y Cultura Digital",
                        "Curso virtual 'Puentes entre las culturas escolares, digitales y libres'",
                        "icons/wikipedia-w.svg",
                        "https://wikimedia.org.ar/2023/09/27/wikipuentes-2023-ia-wikipedia-y-cultura-digital/",
                    ),
                    watch_button(
                        "https://drive.google.com/file/d/1S3O4_L_DYD3Nueb11jRTMwgXhj_jCdLL/view?usp=sharing"
                    ),
                    width="100%",
                ),
                rx.vstack(
                    link_button(
                        "Uso de bibliografía con Zotero",
                        "Taller de gestión de referencias bibliográficas con Zotero",
                        "icons/zotero.svg",
                        "https://www.fahce.unlp.edu.ar/facultad/biblioteca/agenda-bibhuma/taller-de-gestion-de-referencias-bibliograficas-con-zotero",
                    ),
                    watch_button_deactivate("#"),
                    width="100%",
                ),
                rx.vstack(
                    link_button(
                        "Lectura y escritura en investigación",
                        "Taller 'Lectoescritura en la investigación, y su rol en la formación de grado'",
                        "research.png",
                        "https://drive.google.com/file/d/1JtwoEa6xK8I1UJm9z9FAtPfYzuhEEexv/view",
                    ),
                    watch_button(
                        "https://drive.google.com/file/d/1AM0-0M9DMtLmDGWifq-mdNZGuvSBew1j/view?usp=sharing"
                    ),
                    width="100%",
                ),
                rx.vstack(
                    link_button(
                        "Bibliotecas Populares y Universidad",
                        "Primer Encuentro entre Bibliotecas Populares y Universidad",
                        "public-library.png",
                        "https://www.fahce.unlp.edu.ar/facultad/secretarias-y-prosecretarias/academica/deptos/bibliotecologia/agenda/1er-encuentro-de-bibliotecas-populares-y-universidad",
                    ),
                    watch_button(
                        "https://drive.google.com/file/d/15oMbIOJddFrzCxMwq2FSMk7_Lrq3OnGX/view?usp=sharing"
                    ),
                    width="100%",
                ),
                width="100%",
                align_items="stretch",
                gap=Size.DEFAULT_LESS.value,
            ),
            columns=rx.breakpoints(initial="1", sm="2", lg="3"),
            spacing="4",
            width="100%",
        ),
        
        # Repetir la misma lógica de align_items="stretch" para Programación e Idiomas
        width="100%",
        align_items="center",
        padding_x="1em",
    )