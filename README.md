# Cataleya360 — Soberanía Jurídica

Nueva línea independiente de Cataleya360, alojada en este repositorio separado. **No modifica** `kach1091-cmd/improved-palm-tree`, su `main`, ni la identidad raíz Catalina / Proyecto Unicornio.

## Estado honesto
- Web: PWA funcional con almacenamiento local, panel de trabajo, registro de expedientes, tareas y exportación/importación JSON.
- Android: proyecto preparado para Capacitor. El workflow genera un APK debug como artefacto cuando GitHub Actions está disponible y tiene cuota.
- Firebase: desacoplado; no es requisito para ejecutar la beta.
- Backend/IA, autenticación multiusuario, sincronización remota y firma legal: no conectados ni declarados como funciones activas.

## Ejecutar web
Abrir `www/index.html` en un navegador o servir `www/` mediante un servidor estático HTTPS para instalarla como PWA.

## Android
`npm install`, `npx cap add android`, `npx cap sync android`; luego compilar con Android Studio o ejecutar el workflow `.github/workflows/android-apk.yml`. El APK debug no es una publicación firmada de Play Store.

## Fuentes revisadas y política de unificación
Se revisaron los ocho repositorios visibles de la cuenta conectada. Solo se reutilizan componentes y documentación pertinentes y seguros. Se excluyen repositorios vacíos, plantillas genéricas, el sitio de asfaltados por ser ajeno al producto, dependencias vendorizadas, archivos cifrados/binarios, credenciales, archivos de configuración de terceros y scripts de destrucción/ocultamiento. Los módulos Kivy históricos de la rama original se conservan como referencia separada en `legacy-reference/`; no se ejecutan desde la nueva aplicación.

## Privacidad y seguridad
- Los datos de expedientes se guardan en el navegador del dispositivo.
- Exporta copias de respaldo; no hay sincronización en nube.
- No introduzcas contraseñas, tokens, secretos ni datos personales de terceros en una demo.
- El contenido es apoyo organizativo y documental; no sustituye criterio profesional ni asesoría jurídica.

## Linaje
- Proyecto independiente: Cataleya360.
- Fuente técnica histórica consultada: `kach1091-cmd/improved-palm-tree` (solo lectura).
- Catalina / raíz original: identidad y proyecto separados; no se fusionan.
