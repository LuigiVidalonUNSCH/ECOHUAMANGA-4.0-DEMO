# ECOHUAMANGA 4.0 — Demo académica predictiva en Streamlit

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
- Predicción anual por distrito para años posteriores a 2024, con diagnóstico, pronóstico y control del pronóstico.
- Pronóstico presupuestario plurianual con escenarios base y de intervención.
- Simulador presupuestario con parámetros editables y descarga de resultados.
- Recorrido didáctico «Aprende a interpretar ECOHUAMANGA».
- Descarga de CSV originales y dataset derivado de indicadores.

## Alcance y límites

Es una demo académica local basada en CSV. No conecta a Supabase, no implementa autenticación, no contiene reportes ciudadanos operativos ni mapas de rutas, y no autoriza gasto público. El índice es descriptivo. Los potenciales orgánico/reciclable son estimaciones construidas con perfiles de composición 2019–2023 aplicados a la generación municipal del último año disponible. Los costos y tasas de captura del simulador son supuestos editables. La predicción utiliza validación cronológica retrospectiva entre 2022 y 2024 para seleccionar entre persistencia y tendencia lineal robusta; muestra incertidumbre orientativa y señala observaciones extremas para revisión. El pronóstico presupuestario utiliza costos, metas y tasas de crecimiento ingresadas por el usuario, ya que el paquete no contiene una serie histórica oficial de presupuestos ni costos municipales.

Los CSV se mantienen sin modificar. La aplicación valida el catálogo aprobado exacto `050101`–`050116` en el último año de generación disponible; no se limita a comprobar que existan 16 filas.

## Diseño visual — edición atractiva y adaptable

- Identidad visual renovada con paleta verde, menta, azul y acentos cálidos.
- Tipografía de mayor tamaño y jerarquía visual más clara.
- Tarjetas con elevación, estados hover y controles visualmente diferenciados.
- Ilustraciones SVG originales incluidas localmente en `assets/` (no dependen de enlaces externos).
- Gráficos Plotly interactivos y navegación por módulos.
- Ajustes responsive para pantallas pequeñas y móviles.

## v4.1 — Corrección de despliegue

Se corrigieron las rutas de la galería y de descarga de CSV. Las ilustraciones SVG están embebidas en `app.py`, las descargas usan rutas absolutas basadas en la raíz del proyecto y se reforzó el contraste de controles. Consultar `docs/CORRECCION_ERRORES_DESPLIEGUE_v4_1.md`.
