import os
from pathlib import Path

# Directorio base del proyecto.
BASE_DIR = Path(__file__).resolve().parent.parent

# Auditoría local.
AUDIT_DIR = BASE_DIR / "INFORMES_AUDITORIA"
AUDIT_CYCLE_HOURS = int(os.getenv("AUDIT_CYCLE_HOURS", "3"))
if AUDIT_CYCLE_HOURS <= 0:
    raise ValueError("AUDIT_CYCLE_HOURS debe ser mayor que cero.")

# Logging.
LOG_DIR = BASE_DIR / "logs"
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

# Kivy.
KIVY_WINDOW_WIDTH = 1080
KIVY_WINDOW_HEIGHT = 1920

# Permisos móviles solicitados por la aplicación.
ANDROID_PERMISSIONS = [
    "android.permission.INTERNET",
    "android.permission.WRITE_EXTERNAL_STORAGE",
    "android.permission.READ_EXTERNAL_STORAGE",
]
