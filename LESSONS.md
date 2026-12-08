# Lecciones del proyecto

- Los SVG de interfaz sin color propio son blancos en tema oscuro y siguen el texto en claro, nunca el color de enlace visitado. Tratar el valor antiguo fill="#" como ausente. Conservar rellenos y trazos de color explícito, fill=none, logotipos de color y los filtros de imágenes externas. Probar los tres botones del diálogo de movimientos de Contrólate, en particular Duplicar.

- Al cambiar las guías, regenerar el mapa y la referencia con `python tools/build-reference.py`. Ambos salen del menú público y de las vistas existentes; no requieren cambiar ni recompilar el CSS que consumen otras webs.

- En listas ordenadas usa el marcador nativo fuera del texto: al partir una linea, la segunda empieza debajo del texto y no del numero. Separa pasos adyacentes y comprueba la guia estrecha y la numeracion HTML (`start`, `value`, `reversed`).

- Render examples as a standalone code[data-language], including inside details. Wrapping belongs to the framework; keep indentation and never reintroduce a no-wrap or overflow override in guide CSS. Put the shared code-block treatment on code[data-language], not behind the documentation root ID.

- Keep disclosure behavior native: details > summary, a decorative CSS chevron at inline-end and visible keyboard focus, no classes or scripts. Check the actual screenshot for duplicate markers: Normalize gives summary display:list-item, so the display reset cannot be inside zero-specificity :where(). Use sibling spacing inside accordion groups and verify open and closed states in the guides.

- Align block examples and quotes with one shared inline-start margin. Leave inline code, inside padding and the quote's end margin alone. Check narrow layouts for overflow.

- Align accordion paragraphs with the summary using the same inline-start padding. Keep code and quotation margins independent; do not use quotation tags for layout.
