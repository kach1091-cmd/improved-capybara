"""Interfaz Kivy para ejecutar ciclos de auditoría locales."""

from pathlib import Path
import logging
import sys
from threading import Thread

from kivy.app import App
from kivy.clock import Clock
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

sys.path.insert(0, str(Path(__file__).parent))

from motor_cataleya import MotorCataleya
from utils.audit_manager import AuditManager

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - [%(levelname)s] - %(message)s",
)
logger = logging.getLogger(__name__)


class UnicornioApp(App):
    """Interfaz para iniciar y detener la generación de informes locales."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.motor = None
        self.audit_manager = AuditManager()
        self.motor_thread = None
        self.is_running = False

    def build(self):
        main_layout = BoxLayout(orientation="vertical", padding=20, spacing=15)

        title_label = Label(
            text="UNICORNIO 360\nENTORNO LOCAL",
            halign="center",
            font_size="28sp",
            color=(0, 1, 1, 1),
            size_hint_y=0.2,
        )

        status_layout = GridLayout(cols=2, spacing=10, size_hint_y=0.3)
        status_layout.add_widget(Label(
            text="ESTADO:",
            color=(0.8, 0.8, 0.8, 1),
            size_hint_x=0.4,
        ))
        self.status_value = Label(
            text="INACTIVO",
            color=(1, 0, 0, 1),
            size_hint_x=0.6,
        )
        status_layout.add_widget(self.status_value)

        status_layout.add_widget(Label(
            text="DURACIÓN DEL INFORME:",
            color=(0.8, 0.8, 0.8, 1),
        ))
        self.duration_value = Label(
            text="No medida",
            color=(0, 1, 0, 1),
        )
        status_layout.add_widget(self.duration_value)

        button_layout = BoxLayout(spacing=10, size_hint_y=0.25)
        btn_start = Button(
            text="INICIAR AUDITORÍA LOCAL",
            background_color=(0, 1, 0, 1),
            size_hint_x=0.5,
        )
        btn_start.bind(on_press=self.start_synchronization)

        btn_stop = Button(
            text="DETENER",
            background_color=(1, 0, 0, 1),
            size_hint_x=0.5,
        )
        btn_stop.bind(on_press=self.stop_synchronization)
        button_layout.add_widget(btn_start)
        button_layout.add_widget(btn_stop)

        secondary_buttons = BoxLayout(spacing=10, size_hint_y=0.15)
        btn_status = Button(
            text="CONSULTAR INFORMES",
            background_color=(0.2, 0.2, 0.8, 1),
        )
        btn_status.bind(on_press=self.check_status)

        btn_logs = Button(
            text="VER REPORTES",
            background_color=(0.8, 0.4, 0, 1),
        )
        btn_logs.bind(on_press=self.view_reports)
        secondary_buttons.add_widget(btn_status)
        secondary_buttons.add_widget(btn_logs)

        self.info_label = Label(
            text="Listo. No hay conexiones externas declaradas.",
            halign="left",
            font_size="10sp",
            color=(0.5, 0.5, 0.5, 1),
            size_hint_y=0.2,
        )

        main_layout.add_widget(title_label)
        main_layout.add_widget(status_layout)
        main_layout.add_widget(button_layout)
        main_layout.add_widget(secondary_buttons)
        main_layout.add_widget(self.info_label)

        Clock.schedule_once(lambda dt: self.initialize_motor(), 0)
        return main_layout

    def initialize_motor(self):
        try:
            self.motor = MotorCataleya()
            self.motor.on_report_created = self._on_report_created
            self.update_info("Motor local preparado; no se ha iniciado.")
            logger.info("Motor local preparado.")
        except Exception as error:
            logger.exception("Error al preparar el motor local.")
            self.update_info(f"ERROR: {error}")

    def start_synchronization(self, instance):
        if self.motor is None:
            self.update_info("ERROR: el motor local no está preparado.")
            return

        if self.is_running:
            self.update_info("Ya existe un ciclo local en ejecución.")
            return

        self.is_running = True
        self.status_value.text = "EN EJECUCIÓN"
        self.status_value.color = (1, 1, 0, 1)
        self.duration_value.text = "Midiendo..."

        self.motor_thread = Thread(
            target=self._run_motor_async,
            name="cataleya-local-audit",
            daemon=True,
        )
        self.motor_thread.start()
        self.update_info("Ciclo de auditoría local iniciado.")

    def _run_motor_async(self):
        try:
            self.motor.start()
        except Exception as error:
            logger.exception("Error en el ciclo local.")
            error_message = str(error)
            Clock.schedule_once(
                lambda dt, message=error_message: self._handle_motor_error(message),
                0,
            )
        finally:
            self.is_running = False
            Clock.schedule_once(lambda dt: self._handle_motor_stopped(), 0)

    def _on_report_created(self, report_path, duration_ms):
        Clock.schedule_once(
            lambda dt, path=report_path, duration=duration_ms:
                self._display_report_result(path, duration),
            0,
        )

    def _display_report_result(self, report_path, duration_ms):
        self.duration_value.text = f"{duration_ms:.2f} ms"
        self.update_info(f"Informe local creado: {Path(report_path).name}")

    def _handle_motor_error(self, error_message):
        self.status_value.text = "ERROR"
        self.status_value.color = (1, 0, 0, 1)
        self.update_info(f"ERROR: {error_message}")

    def _handle_motor_stopped(self):
        if self.status_value.text != "ERROR":
            self.status_value.text = "DETENIDO"
            self.status_value.color = (1, 0, 0, 1)
            self.update_info("El ciclo local terminó o fue detenido.")

    def stop_synchronization(self, instance):
        if self.motor is not None:
            self.motor.stop()
        self.is_running = False
        self.status_value.text = "DETENIENDO"
        self.status_value.color = (1, 1, 0, 1)
        self.update_info("Solicitud de detención enviada.")

    def check_status(self, instance):
        try:
            latest = self.audit_manager.get_latest_report()
            report_count = self.audit_manager.get_report_count()

            if latest:
                message = (
                    f"Informes locales: {report_count}\n"
                    f"Último: {latest['filename']}"
                )
            else:
                message = "No hay informes generados."
            self.update_info(message)
            logger.info("Consulta local: %s informes.", report_count)
        except Exception as error:
            self.update_info(f"Error consultando informes: {error}")
            logger.exception("Error en check_status.")

    def view_reports(self, instance):
        try:
            reports = self.audit_manager.get_all_reports()
            message = f"Informes disponibles: {len(reports)}\n"
            if reports:
                message += "\n".join(Path(report).name for report in reports[-3:])
            self.update_info(message)
        except Exception as error:
            self.update_info(f"Error consultando informes: {error}")
            logger.exception("Error en view_reports.")

    def update_info(self, message: str):
        Clock.schedule_once(
            lambda dt, value=message: setattr(self.info_label, "text", value),
            0,
        )


if __name__ == "__main__":
    UnicornioApp().run()
