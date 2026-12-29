# Unificación y procedencia

Fecha de consolidación: 2026-12-28. Cuenta revisada mediante la conexión GitHub autorizada.

## Ocho repositorios visibles revisados

| Repositorio | Resultado | Tratamiento |
|---|---|---|
| `improved-palm-tree` | Proyecto Cataleya/Unicornio con código Python/Kivy, web estática y configuración Android heredada | Solo lectura. Se copiaron siete módulos fuente seguros a `legacy-reference/`. El repositorio y su rama `main` no se modificaron. |
| `CORE` | README mínimo y estructura que contiene una copia/plantilla Rails | No se importó como producto: no aporta módulos Cataleya operativos. |
| `SOB` | README de una línea que remite al proyecto original | Se registró como referencia; no contiene implementación independiente. |
| `shiny-fishstick` | Plantilla genérica Rails/Codespaces | Excluida del runtime por no ser una aplicación Cataleya. |
| `asfaltadosyacabadosprofesionales` | Sitio de una actividad comercial distinta | Excluido por no pertenecer a Cataleya360. |
| `improved-capybara` | Repositorio independiente vacío al iniciar esta consolidación | Elegido como contenedor disponible para Cataleya360. |
| `symmetrical-spoon` | Repositorio vacío | No aporta código. |
| `bookish-waddle` | Repositorio con rama Codespaces no publicada/resoluble | No se pudo verificar contenido utilizable; no se incorporó. |

## Componentes preservados

Los siguientes archivos proceden de `improved-palm-tree/main` y se conservan como referencia histórica, no como runtime de la nueva PWA:

- `legacy-reference/main.py`
- `legacy-reference/motor_cataleya.py`
- `legacy-reference/config.py`
- `legacy-reference/requirements.txt`
- `legacy-reference/utils/audit_manager.py`
- `legacy-reference/utils/file_lock.py`
- `legacy-reference/auditoria_raiz.py`

## Exclusiones de seguridad y calidad

No se copiaron archivos cifrados, binarios opacos, configuraciones que aparentan contener credenciales o identificadores de terceros, `node_modules`, scripts de autodestrucción/ocultamiento, archivos de logs personales ni artefactos de construcción. No se copiaron secretos, claves ni tokens. Los módulos Kivy se conservan sin afirmar que compilan en Android.

## Separación de identidades y repositorios

- Catalina / Proyecto Unicornio raíz: permanece separado.
- Cataleya heredada: solo referencia técnica.
- Cataleya360: producto independiente en este repositorio.
- Firebase: integración aplazada; la beta funciona localmente sin ella.

## Límites comprobables

Esta consolidación no es una copia binaria completa de todos los repositorios. Se hizo una selección por pertinencia y seguridad. El repo de destino disponible se llama técnicamente `improved-capybara`; el nombre de producto y marca es **Cataleya360 — Soberanía Jurídica**. No hay permiso técnico disponible en la conexión para renombrar el repositorio.
