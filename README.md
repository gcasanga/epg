# EPG en español

Repositorio personal con la guía electrónica de programación (**EPG en español**) generada en `dummy.xml` y comprimida en `dummy.tar.gz`.

## Actualización automática mensual

Las fechas de los programas se actualizan automáticamente mediante **GitHub Actions** ([`.github/workflows/update-epg.yml`](.github/workflows/update-epg.yml)):

- **Frecuencia:** el día **1 de cada mes a las 08:00 UTC** (`0 8 1 * *`).
- **Ejecución manual:** se puede lanzar en cualquier momento desde la pestaña **Actions → Actualizar EPG mensualmente → Run workflow**.
- **Funcionamiento:** ejecuta `actualiza_epg.py` para fijar `start` a la fecha/hora actual (UTC) y `stop` a **+35 días** (margen suficiente para meses de 31 días), regenera `dummy.tar.gz` y hace commit/push automático a `main`.

## Notas importantes del repositorio

- **Idioma:** este EPG es **en español**.
