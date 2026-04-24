import reflex as rx

config = rx.Config(
    app_name="PROG_IV_main",
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ]
)