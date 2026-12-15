# ECOHUAMANGA 4.0 — Demo académica en Streamlit

Aplicación demostrativa para explorar información histórica de generación y composición de residuos sólidos en los 16 distritos del catálogo UBIGEO aprobado para Huamanga.

## Ejecutar localmente

Requiere Python 3.10 o superior.

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Desplegar en Streamlit Community Cloud

1. Crear un repositorio GitHub público.
2. Subir **el contenido de este ZIP**, no la carpeta contenedora del ZIP.
3. En Streamlit Community Cloud, seleccionar **New app** y conectar el repositorio.
4. Seleccionar rama `main` y archivo principal `app.py`.
5. Pulsar **Deploy**.

No se requieren secretos, credenciales ni conexión a Supabase para esta demo.

## Estructura

```text
app.py
requirements.txt
.streamlit/config.toml
data/
  generacion_residuos_2014_2024.csv
  composicion_residuos_2019_2024.csv
docs/
tests/
```

## Qué incluye

- Presentación institucional y objetivos.
- Resumen ejecutivo y tabla de los 16 distritos.
- Comparación territorial por distintos criterios.
- Simulador presupuestario con parámetros editables y descarga de resultados.
- Recorrido didáctico «Aprende a interpretar ECOHUAMANGA».
- Descarga de CSV originales y dataset derivado de indicadores.

## Alcance y límites

Es una demo académica local basada en CSV. No conecta a Supabase, no implementa autenticación, no contiene reportes ciudadanos operativos ni mapas de rutas, y no autoriza gasto público. El índice es descriptivo. Los potenciales orgánico/reciclable son estimaciones construidas con perfiles de composición 2019–2023 aplicados a la generación municipal del último año disponible. Los costos y tasas de captura del simulador son supuestos editables.

Los CSV se mantienen sin modificar. La aplicación valida el catálogo aprobado exacto `050101`–`050116` en el último año de generación disponible; no se limita a comprobar que existan 16 filas.
