"""Ciclos de generación de informes locales para Cataleya."""

import logging
import threading
from time import perf_counter

from utils.audit_manager import AuditManager
from config import AUDIT_CYCLE_HOURS

logger = logging.getLogger(__name__)


class MotorCataleya:
    """Genera informes locales en ciclos interrumpibles."""

    def __init__(self):
        self.audit_manager = AuditManager()
        self.is_running = False
        self.cycle_interval = AUDIT_CYCLE_HOURS * 3600
        self._stop_event = threading.Event()
        self.on_report_created = None
        self.last_duration_ms = None
        self.last_report_path = None

    def start(self):
        """Inicia el ciclo; es seguro detenerlo mediante stop()."""
        if self.is_running:
            logger.warning("El motor local ya está en ejecución.")
            return

        self._stop_event.clear()
        self.is_running = True
        logger.info("Ciclo de informes locales iniciado.")

        try:
            self.run()
        finally:
            self.is_running = False
            logger.info("Ciclo de informes locales finalizado.")

    def stop(self):
        """Solicita la detención y despierta la espera del ciclo."""
        self._stop_event.set()
        self.is_running = False
        logger.info("Solicitud de detención recibida.")

    def run(self):
        """Genera un informe local y espera el siguiente ciclo."""
        consecutive_failures = 0
        max_failures = 3

        while not self._stop_event.is_set():
            inicio = perf_counter()
            try:
                report_path = self.audit_manager.create_audit_report(
                    operator="LOCAL",
                    tracking_info={
                        "TIPO": "CICLO_AUDITORIA_LOCAL",
                        "ESTADO": "COMPLETADA",
                        "ALCANCE": (
                            "Generación de un informe local. "
                            "No acredita conexión externa, rastreo ni sincronización."
                        ),
                    },
                )
                duracion_ms = (perf_counter() - inicio) * 1000
                self.last_duration_ms = duracion_ms
                self.last_report_path = report_path
                logger.info(
                    "Informe local creado en %.2f ms: %s",
                    duracion_ms,
                    report_path,
                )

                if callable(self.on_report_created):
                    try:
                        self.on_report_created(report_path, duracion_ms)
                    except Exception:
                        logger.exception("Falló la notificación del informe a la interfaz.")

                consecutive_failures = 0
                if self._stop_event.wait(self.cycle_interval):
                    break

            except Exception:
                consecutive_failures += 1
                logger.exception(
                    "Error en el ciclo local de auditoría (%s/%s).",
                    consecutive_failures,
                    max_failures,
                )

                if consecutive_failures >= max_failures:
                    logger.critical(
                        "El motor se detiene tras alcanzar el límite de errores."
                    )
                    self._stop_event.set()
                    break

                retry_delay = min(60 * (2 ** consecutive_failures), 600)
                if self._stop_event.wait(retry_delay):
                    break


def ejecutar_caza_infinita():
    """Compatibilidad con el punto de entrada histórico."""
    motor = MotorCataleya()
    try:
        motor.start()
    except KeyboardInterrupt:
        logger.info("Interrupción recibida desde la consola.")
        motor.stop()


if __name__ == "__main__":
    ejecutar_caza_infinita()
