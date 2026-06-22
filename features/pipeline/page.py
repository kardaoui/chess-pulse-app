from nicegui import ui
from features.pipeline.service import lancer_synchronisation


def create():
    @ui.page("/pipeline")
    def pipeline_page():
        ui.label("ChessPulse — Synchronisation").classes("text-2xl font-bold mb-4")

        status = ui.label("").classes("text-gray-500")
        bouton = ui.button("Sync mes parties", icon="sync")

        async def on_sync():
            bouton.disable()
            status.set_text("⏳ Synchronisation en cours...")
            try:
                result = await ui.run_javascript(
                    "return true"
                )
                data = lancer_synchronisation()
                status.set_text(f"✅ {data.get('message', 'Terminé')}")
            except Exception as e:
                status.set_text(f"❌ Erreur : {str(e)}")
            finally:
                bouton.enable()

        bouton.on("click", on_sync)