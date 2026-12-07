# Lecciones del proyecto

- Los SVG de interfaz siguen el color del texto, no el historial de enlaces ni la inversión por tema. No sobrescribir colores explícitos ni fill=none; las imágenes externas mantienen su tratamiento.

- Al cambiar las guías, regenerar el mapa y la referencia con `python tools/build-reference.py`. Ambos salen del menú público y de las vistas existentes; no requieren cambiar ni recompilar el CSS que consumen otras webs.
