# ECOHUAMANGA 4.0 — Corrección de errores de despliegue v4.1

## Incidencias reproducidas a partir de las capturas
1. `FileNotFoundError` en la galería de presentación al llamar `st.image()` con rutas relativas `assets/...`.
2. `FileNotFoundError` al preparar las descargas CSV desde `path.read_bytes()`.
3. Contraste insuficiente en algunos controles y elementos secundarios.

## Correcciones
- Las tres ilustraciones SVG ahora se embeben dentro de `app.py` como datos base64. La galería ya no depende de que Streamlit Cloud resuelva archivos `assets/` por ruta relativa.
- Las descargas buscan los CSV desde la raíz absoluta de la aplicación (`ROOT`) y usan `DATA` como ruta de respaldo. Si falta un archivo, se muestra un aviso concreto en vez de provocar una excepción sin manejar.
- Se reforzaron colores de texto, etiquetas, pestañas, sliders y paneles para mejorar legibilidad.

## Verificación local
- `app.py` compila correctamente con `py_compile`.
- Las pruebas automatizadas incluidas en el paquete: 2 aprobadas.
- Ambos CSV requeridos existen en `data/` en este paquete.
- No quedan llamadas `st.image()` con rutas relativas para la galería.

## Instrucciones de actualización
Subir al repositorio el contenido completo de este ZIP, conservando `app.py`, `data/`, `.streamlit/`, `requirements.txt`, `tests/` y `docs/`. No actualizar únicamente `app.py`. En Streamlit Cloud, reiniciar la aplicación después del commit.

## Nota
La verificación local no sustituye una comprobación en el entorno real de Streamlit Cloud. Tras el despliegue, abrir Presentación y Metodología y datos para verificar las ilustraciones y los tres botones de descarga.
