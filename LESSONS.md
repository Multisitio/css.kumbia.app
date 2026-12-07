# Lecciones del proyecto

- Los SVG de interfaz siguen el color del texto, no el historial de enlaces ni la inversión por tema. No sobrescribir colores explícitos ni fill=none; las imágenes externas mantienen su tratamiento.

- Al cambiar las guías, regenerar el mapa y la referencia con `python tools/build-reference.py`. Ambos salen del menú público y de las vistas existentes; no requieren cambiar ni recompilar el CSS que consumen otras webs.

- En listas ordenadas usa el marcador nativo fuera del texto: al partir una linea, la segunda empieza debajo del texto y no del numero. Separa pasos adyacentes y comprueba la guia estrecha y la numeracion HTML (`start`, `value`, `reversed`).

- Render examples as a standalone code[data-language], including inside details. Wrapping belongs to the framework; keep indentation and never reintroduce a no-wrap or overflow override in guide CSS. Put the shared code-block treatment on code[data-language], not behind the documentation root ID.

- Keep disclosure behavior native: details > summary, a decorative CSS chevron at inline-end and visible keyboard focus, no classes or scripts. Check the actual screenshot for duplicate markers: Normalize gives summary display:list-item, so the display reset cannot be inside zero-specificity :where(). Use sibling spacing inside accordion groups and verify open and closed states in the guides.

- Align block examples and quotes with one shared inline-start margin. Leave inline code, inside padding and the quote's end margin alone. Check narrow layouts for overflow.

- Align accordion paragraphs with the summary using the same inline-start padding. Keep code and quotation margins independent; do not use quotation tags for layout.
