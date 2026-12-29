"""Gestor de informes de auditoría locales."""

import logging
import threading
import uuid
from datetime import datetime, timezone
from pathlib import Path

from config import AUDIT_DIR

logger = logging.getLogger(__name__)


class AuditManager:
    """Gestiona informes locales sin borrar el historial automáticamente."""

    def __init__(self, audit_dir: str | Path | None = None):
        self.audit_dir = Path(audit_dir) if audit_dir is not None else AUDIT_DIR
        self.audit_dir.mkdir(parents=True, exist_ok=True)
        self._lock = threading.RLock()
        logger.info("AuditManager inicializado en %s", self.audit_dir)

    def create_audit_report(self, operator: str, tracking_info: dict) -> str:
        """Crea un informe UTF-8 con identificador único."""
        with self._lock:
            timestamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
            unique_id = uuid.uuid4().hex[:8]
            filename = self.audit_dir / f"AUDITORIA_{timestamp}_{unique_id}.md"

            try:
                with filename.open("x", encoding="utf-8") as report:
                    report.write(f"# INFORME DE AUDITORÍA - {timestamp} UTC\n")
                    report.write(f"OPERADOR: {operator}\n")
                    report.write(f"ID_UNICO: {unique_id}\n")
                    report.write("-" * 80 + "\n")
                    for key, value in tracking_info.items():
                        report.write(f"{key}: {value}\n")

                logger.info("Informe creado: %s", filename)
                return str(filename)
            except OSError:
                logger.exception("No se pudo crear el informe de auditoría.")
                raise

    def get_latest_report(self) -> dict | None:
        """Devuelve metadatos del informe más reciente, si existe."""
        with self._lock:
            reports = sorted(self.audit_dir.glob("AUDITORIA_*.md"))
            if not reports:
                return None

            latest = max(reports, key=lambda report: report.stat().st_mtime)
            return {
                "path": str(latest),
                "filename": latest.name,
                "timestamp": latest.stat().st_mtime,
                "size": latest.stat().st_size,
            }

    def get_all_reports(self) -> list[str]:
        """Devuelve las rutas de los informes existentes."""
        with self._lock:
            return sorted(str(report) for report in self.audit_dir.glob("AUDITORIA_*.md"))

    def cleanup_old_reports(self, days: int = 7) -> int:
        """Bloquea la eliminación automática para preservar evidencia histórica."""
        raise RuntimeError(
            "La eliminación de informes está deshabilitada. "
            "El historial de auditoría debe conservarse."
        )

    def get_report_count(self) -> int:
        """Devuelve la cantidad de informes existentes."""
        with self._lock:
            return sum(1 for _ in self.audit_dir.glob("AUDITORIA_*.md"))
