from nicegui import ui
from features.dashboard import page as dashboard_page
from features.pipeline import page as pipeline_page


def main():
    dashboard_page.create()
    pipeline_page.create()

    ui.run(
        title="ChessPulse",
        port=8001,
        reload=False
    )


if __name__ == "__main__":
    main()