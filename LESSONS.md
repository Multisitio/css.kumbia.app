# Lecciones del proyecto

- Los SVG de interfaz siguen el color del texto, no el historial de enlaces ni la inversión por tema. No sobrescribir colores explícitos ni fill=none; las imágenes externas mantienen su tratamiento.

- Target input and textarea, not label, to hide the placeholder until focus. Preserve the visible label, native gray and field frame; verify click, Tab and blur.

- Figure captions inherit text alignment and use 8 px of padding. Keep the
  figure overlay unchanged and check the served bundle in Radar on narrow
  and wide screens.

- Snackbar uses a fixed 40 px bottom offset. Open the documentation demo and check the rendered gap on a narrow and a wide viewport; leave the duration and other popovers unchanged.

- Verify range tokens, keyboard focus, responsive breakpoints and reduced motion on the served stylesheet. Inspect SVG data URIs without stripping their markup.

- When deploying breakpoint changes, verify the exact media rules in the stylesheet linked by a public page, including both root typography and flex helpers. Bump that stylesheet query key and check thresholds, not just file equality.

- Keep the regular and validation shadows when adding the inside focus mark; put the mark first so the existing inset shadow does not hide it. Check the actual Gecko slider, not unknown vendor rules in Chromium.

- Verify the public reference against the compiled stylesheet after a breakpoint change. Keep one stylesheet revision in the changelog and reference; the docs page cache key is not the distributable version.

- A selector or token unused in the framework can be part of a consumer layout. MTGSearch names the soloyo grid area. Keep it, the published palette and layout tokens, and dialog :target compatibility. Recheck validation after removing duplicate selector arms.

- Content columns must not activate on mixed sections with direct form controls. Contrólate uses multiple div field groups alongside standalone labels; check those three modules and the unaffected body-measurements form before deploying a shared layout selector. Keep a content-only multi-column example in the comparison.

- Full-height native left/right dialogs cast their shadow only towards the overlay; centered dialogs keep the existing shadow. Remove the dialog container outline without suppressing keyboard focus on controls. The canonical stylesheet should revalidate its cached response on reload; keep the same production URL. Verify both themes and 390/1270 wide before publishing.

- Structural complementary borders use border: 0 and the shared 0 0 4px 0 surface glow. Audit legacy mobile and breadcrumb overrides too; nested articles remain shadowless, fieldset/controls and speech-bubble/drop affordances retain their own styling. Verify full-height drawers and both themes against the served CSS, not only source files.

- A plain open native dialog is a column container with the shared 20px gap between header, section and footer. Scope flex to open, non-hidden dialogs; do not make closed dialogs visible or add a consumer-only spacing override. Verify real header-to-footer geometry and Google sign-in in Contrólate.

- Centered dialogs use full available width on mobile (max-width 575.98px). The 20px lateral minimum applies only from 576px; keep the interior padding, gap, focus and drawer conventions unchanged. Verify 575/576 and remove consumer-specific duplicate width constraints.

- Full-width centered mobile dialogs also have zero border radius. Scope the radius token to the mobile centered dialog itself (max-width 575.98px), so a consumer using var(--dialog-border-radius) inherits it without a patch; desktop radius, drawers and other components remain unchanged. Test actual 390/575/576 widths before publishing.
