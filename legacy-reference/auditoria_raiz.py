"""Auditoría local del repositorio, sin rastreo ni telemetría inventada."""

import logging
from time import perf_counter

from utils.audit_manager import AuditManager

logger = logging.getLogger(__name__)


class AuditoriaRaiz:
    """Genera un informe local sobre la ejecución de la auditoría."""

    def __init__(self):
        self.audit_manager = AuditManager()

    def ejecutar_auditoria_raiz(self):
        inicio = perf_counter()
        report_path = self.audit_manager.create_audit_report(
            operator="LOCAL",
            tracking_info={
                "TIPO": "AUDITORIA_LOCAL",
                "ESTADO": "COMPLETADA",
                "ALCANCE": "Generación de un informe local; no realiza rastreo externo.",
            },
        )
        duracion_ms = (perf_counter() - inicio) * 1000
        logger.info(
            "Informe local creado en %.2f ms: %s",
            duracion_ms,
            report_path,
        )
        return report_path


def ejecutar_auditoria():
    """Punto de entrada compatible con los scripts anteriores."""
    return AuditoriaRaiz().ejecutar_auditoria_raiz()


if __name__ == "__main__":
    ejecutar_auditoria()
