# KumbiaCSS

- Corrección del usuario: todas las páginas públicas de KumbiaCSS y su navegación deben estar en inglés. Declara `lang="en"` en las plantillas y conserva el idioma al corregir una explicación. Si el comentario admite varias interpretaciones, pregunta antes de cambiar el contenido o el diseño.
- En las páginas de componentes, explica los atributos nuevos con un ejemplo breve y usa botones que describan la acción. Pon el ejemplo completo bajo «View HTML» y comprueba la página en móvil y escritorio.
- Corrección del usuario: conserva la compatibilidad de Dialog con `:target` hasta nuevo aviso. Contrólate y otras webs consumen la hoja publicada. Snackbar usa únicamente `popover`.
- En Dialog, agrupa cada demostración y su código en un `fieldset` con `legend`. Deja espacio dentro de cada grupo y a ambos lados de los `hr` entre ejemplos.
- En Menu, muestra el ejemplo antes del código y reserva espacio para los submenús abiertos. Comprueba en móvil y escritorio que todos sus niveles sean utilizables con el resaltado activo y que el fondo de cada menú se limite a sus filas.

- Para un campo pegado a un botón, usa el grupo optativo `data-field-group`: solo ajusta la unión. Input, textarea y select comparten la base. No dupliques foco, sombra, tamaños ni sangrados; conserva los márgenes exteriores. Comprueba la unión con teclado.
- En temas oscuros, comprueba los SVG con `currentColor` en la captura, no solo el color calculado: El filtro de inversión general puede volverlos oscuros.
- KumbiaCSS es classless y JSless. Los ejemplos publicados del marco también deben funcionar sin scripts ni controladores de eventos: usar acciones nativas de HTML y comprobarlas en la página.
- KumbiaCSS es también divless: antes de crear un componente, revisar y reutilizar el patrón existente más cercano. No añadir contenedores por comodidad ni usar Toast para mostrar claves.
- En las demos de campos, reutilizar la estructura existente: el label contiene el span, el input y el icono con img. No introducir section ni details para simular el campo.

- Documentation code samples are highlighted with Pygments at build time. Run `python -m pip install -r tools/requirements.txt` once and `python tools/build-docs.py` when snippets or docs CSS/JS change. Colors use data-token in the existing web CSS; never add a browser highlighter, a third stylesheet or inline styles. Verify Color and Theme still update their highlighted strings.

- Shared native fields retain the same border and shadow on focus, including with validation colors. Do not draw a new frame when editing. Verify text inputs, selects and textareas, plus the keyboard focus of adjacent actions. Do not patch this behavior in consumers.
