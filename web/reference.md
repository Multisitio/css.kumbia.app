# KumbiaCSS reference (c082c47)

KumbiaCSS styles native HTML without classes or client-side JavaScript.

- [Start in 2 minutes](https://css.kumbia.app/contents/quick_start)
- [Download the stylesheet](https://css.kumbia.app/css/kumbia.min.css)

## Contents

- [Introduction](https://css.kumbia.app/contents/introduction)
- [Start in 2 minutes](https://css.kumbia.app/contents/quick_start)
- Appearance
  - [Vars](https://css.kumbia.app/contents/vars)
  - [Theme](https://css.kumbia.app/contents/theme)
  - [Color](https://css.kumbia.app/contents/color)
  - [Typography](https://css.kumbia.app/contents/typography)
  - [Inline text](https://css.kumbia.app/contents/text_semantics)
  - [Icons](https://css.kumbia.app/contents/icons)
- Layout
  - [Page layout](https://css.kumbia.app/contents/page_layout)
  - [Spacing](https://css.kumbia.app/contents/spacing)
  - [Card](https://css.kumbia.app/contents/card)
  - [Figure and caption](https://css.kumbia.app/contents/figure)
  - [Separator](https://css.kumbia.app/contents/separator)
  - [Scrollbar](https://css.kumbia.app/contents/scrollbar)
- Navigation
  - [Link](https://css.kumbia.app/contents/link)
  - [Navigation bar](https://css.kumbia.app/contents/navigation_bar)
  - [Aside nav](https://css.kumbia.app/contents/aside_nav)
  - [Menu](https://css.kumbia.app/contents/menu)
  - [Tabs](https://css.kumbia.app/contents/tabs)
  - [Carousel](https://css.kumbia.app/contents/carousel)
- Forms
  - [Form](https://css.kumbia.app/contents/form)
  - [Fieldset and legend](https://css.kumbia.app/contents/fieldset)
  - [Button](https://css.kumbia.app/contents/button)
  - [Text field](https://css.kumbia.app/contents/text_field)
  - [Field group](https://css.kumbia.app/contents/field_group)
  - [Textarea](https://css.kumbia.app/contents/textarea)
  - [Search](https://css.kumbia.app/contents/search)
  - [Select](https://css.kumbia.app/contents/select)
  - [Datalist](https://css.kumbia.app/contents/datalist)
  - [Checkbox](https://css.kumbia.app/contents/checkbox)
  - [Radio button](https://css.kumbia.app/contents/radio_button)
  - [Switch](https://css.kumbia.app/contents/switch)
  - [Slider](https://css.kumbia.app/contents/slider)
- Content
  - [List](https://css.kumbia.app/contents/list)
  - [Blockquote](https://css.kumbia.app/contents/blockquote)
  - [Code](https://css.kumbia.app/contents/code)
  - [Table](https://css.kumbia.app/contents/table)
- Disclosure and feedback
  - [Accordion](https://css.kumbia.app/contents/accordion)
  - [Dialog](https://css.kumbia.app/contents/dialog)
  - [Snackbar](https://css.kumbia.app/contents/snackbar)
  - [Progress indicator](https://css.kumbia.app/contents/progress)
- [Inspiration](https://css.kumbia.app/contents/inspiration)

## Introduction

https://css.kumbia.app/contents/introduction

Start in 2 minutes Markdown reference

Let's go in parts, as Jack said...

Kumbia is a lively musical and dance genre originating in Colombia, with African and indigenous influences. Dancing is like playing, fun.

CSS or "Cascading Style Sheets", is a design language used to stylize the presentation of HTML documents on the web.

And now everything together: KumbiaCSS is a web development framework based on CSS, designed to facilitate the creation and styling of web pages efficiently. In short, read only the bold.

Next, you will see everything you can do with KumbiaCSS and how to hack it to your liking.

### Using the downloaded framework

Stylesheet revision `c082c47` (10 December 2026). Download the single CSS file; there is no build step. The download URL is stable; the documentation site uses a separate cache key. See the changelog for what changed.

Download KumbiaCSS now and link /css/kumbia.min.css in your template head.

```html
<link href="/css/kumbia.min.css" rel="stylesheet">
```

### Example template

```html
<!DOCTYPE html>
<html data-theme="light" lang="en">
    <head>
        <meta charset="UTF-8">
        <meta content="width=device-width, initial-scale=1" name="viewport">
        <link href="/css/kumbia.min.css" rel="stylesheet">
        <title>Hello KumbiaCSS!</title>
    </head>
    <body>
        <main>
            <h1>Hello KumbiaCSS!</h1>
            <form method="get">
                <label>
                    Search
                    <input type="search" name="q" required>
                </label>
                <button type="submit">Search</button>
            </form>
        </main>
    </body>
</html>
```

## Start in 2 minutes

https://css.kumbia.app/contents/quick_start

KumbiaCSS gives ordinary HTML forms, buttons, tables, and other native elements a consistent look. You do not need CSS classes or JavaScript.

### Try it

You only need a browser and an HTML file. Save this as `index.html`, open it, and select Show a tip.

Native HTML handles the interaction; KumbiaCSS handles the styling.

```html
<!doctype html>
<html lang="en" data-theme="light">
<head>
	<meta charset="utf-8">
	<meta name="viewport" content="width=device-width, initial-scale=1">
	<title>Hello KumbiaCSS</title>
	<link rel="stylesheet" href="https://css.kumbia.app/css/kumbia.min.css">
</head>
<body>
	<main>
		<h1>Hello KumbiaCSS</h1>
		<details>
			<summary>Show a tip</summary>
			<p>Native HTML handles the interaction; KumbiaCSS handles the styling.</p>
		</details>
	</main>
</body>
</html>
```

### Use KumbiaCSS without an internet connection

This is optional. If you already use the online stylesheet, nothing needs to change.

- Download the stylesheet and save it in the same folder as your HTML file.

- In the head of your HTML file, replace the line that loads the online stylesheet with this one:

```html
<link rel="stylesheet" href="./kumbia.min.css">
```

Open your HTML file again. It now loads the local stylesheet.

Next: Theme and Button.

Want the latest changes? Check the stylesheet changelog.

## Vars

https://css.kumbia.app/contents/vars

Configure KumbiaCSS with standard CSS custom properties. Set them in your own stylesheet, loaded after KumbiaCSS. No JavaScript, inline styles or changes to the framework are needed.

### Set site-wide defaults

Set shared values on `:root`. In this example, the main content stops growing at 960 px and buttons use smaller corners.

```css
:root {
	--main-max-width: 960px;
	--button-border-radius: 12px;
}
```

### Change one component

Set the same property on a semantic container to change it only inside that container. The rest of the site keeps its default.

```css
article {
	--button-border-radius: 8px;
}
```

### Choose a theme and color

Use `data-theme` and `data-color` to select the built-in options. See Color for its preset values; leave the generated theme variables unchanged.

Theme · Color · Button

### Variable reference

Open a group to see what each variable controls and what values it accepts. These are component settings and Color presets, not the internal variables that generate the theme.

### Theme and palette

### Accent hue

```css
--color-hue
```

Sets the hue for a color preset.

Values: A bare hue number. Built-in presets run from 0 (red) to 330 (rose) in steps of 30; CSS wraps every 360. Use data-color to select a preset.

### Accent lightness

```css
--color-lig
```

Sets the accent lightness for the selected theme.

Values: A bare number from 0 (black) to 100 (white). The presets use 20 for light and 80 for dark; use data-theme to select the built-in pair.

### Accent saturation

```css
--color-sat
```

Sets the accent saturation shared by the theme presets.

Values: A bare number from 0 (gray) to 100 (fully saturated). The framework uses 100.

### Typography

### Body text color

```css
--body-color
```

Sets the default text color for the page.

Values: Any CSS color, such as #345, rgb(40 60 80), or currentColor.

### Body font family

```css
--body-font-family
```

Sets the body font stack and the fallback family used by buttons and figure text.

Values: One or more font families separated by commas, such as "Inter", system-ui, sans-serif.

### Body font size

```css
--body-font-size
```

Sets the base size for body text.

Values: A positive CSS length or percentage, such as 16px, 1rem, or 110%. Standard font-size keywords also work where the value feeds the font shorthand.

### Citation color

```css
--cite-color
```

Sets the text color of citations.

Values: Any CSS color, such as #345, rgb(40 60 80), or currentColor.

### Deleted text color

```css
--del-color
```

Sets the text color of deleted text.

Values: Any CSS color, such as #345, rgb(40 60 80), or currentColor.

### Emphasis color

```css
--em-color
```

Sets the text color of emphasized text.

Values: Any CSS color, such as #345, rgb(40 60 80), or currentColor.

### Heading 1 text color

```css
--h1-color
```

Sets the text color of level-1 headings.

Values: Any CSS color, such as #345, rgb(40 60 80), or currentColor.

### Heading 1 font family

```css
--h1-font-family
```

Sets the font stack of level-1 headings.

Values: One or more font families separated by commas, such as "Inter", system-ui, sans-serif.

### Heading 1 font size

```css
--h1-font-size
```

Sets the text size of level-1 headings.

Values: A positive CSS length or percentage, such as 16px, 1rem, or 110%. Standard font-size keywords also work where the value feeds the font shorthand.

### Heading 2 text color

```css
--h2-color
```

Sets the text color of level-2 headings.

Values: Any CSS color, such as #345, rgb(40 60 80), or currentColor.

### Heading 2 font family

```css
--h2-font-family
```

Sets the font stack of level-2 headings. Figure headers use it by default.

Values: One or more font families separated by commas, such as "Inter", system-ui, sans-serif.

### Heading 2 font size

```css
--h2-font-size
```

Sets the text size of level-2 headings. Figure headers use it by default.

Values: A positive CSS length or percentage, such as 16px, 1rem, or 110%. Standard font-size keywords also work where the value feeds the font shorthand.

### Heading 3 text color

```css
--h3-color
```

Sets the text color of level-3 headings.

Values: Any CSS color, such as #345, rgb(40 60 80), or currentColor.

### Heading 3 font family

```css
--h3-font-family
```

Sets the font stack of level-3 headings.

Values: One or more font families separated by commas, such as "Inter", system-ui, sans-serif.

### Heading 3 font size

```css
--h3-font-size
```

Sets the text size of level-3 headings.

Values: A positive CSS length or percentage, such as 16px, 1rem, or 110%. Standard font-size keywords also work where the value feeds the font shorthand.

### Heading 4 text color

```css
--h4-color
```

Sets the text color of level-4 headings.

Values: Any CSS color, such as #345, rgb(40 60 80), or currentColor.

### Heading 4 font family

```css
--h4-font-family
```

Sets the font stack of level-4 headings.

Values: One or more font families separated by commas, such as "Inter", system-ui, sans-serif.

### Heading 4 font size

```css
--h4-font-size
```

Sets the text size of level-4 headings.

Values: A positive CSS length or percentage, such as 16px, 1rem, or 110%. Standard font-size keywords also work where the value feeds the font shorthand.

### Heading 5 text color

```css
--h5-color
```

Sets the text color of level-5 headings.

Values: Any CSS color, such as #345, rgb(40 60 80), or currentColor.

### Heading 5 font family

```css
--h5-font-family
```

Sets the font stack of level-5 headings.

Values: One or more font families separated by commas, such as "Inter", system-ui, sans-serif.

### Heading 5 font size

```css
--h5-font-size
```

Sets the text size of level-5 headings.

Values: A positive CSS length or percentage, such as 16px, 1rem, or 110%. Standard font-size keywords also work where the value feeds the font shorthand.

### Heading 6 text color

```css
--h6-color
```

Sets the text color of level-6 headings.

Values: Any CSS color, such as #345, rgb(40 60 80), or currentColor.

### Heading 6 font family

```css
--h6-font-family
```

Sets the font stack of level-6 headings.

Values: One or more font families separated by commas, such as "Inter", system-ui, sans-serif.

### Heading 6 font size

```css
--h6-font-size
```

Sets the text size of level-6 headings.

Values: A positive CSS length or percentage, such as 16px, 1rem, or 110%. Standard font-size keywords also work where the value feeds the font shorthand.

### Root font size (L)

```css
--html-font-size-l
```

Sets the root font size (and the size of 1rem) at viewport widths 1280px to 1439.98px.

Values: A positive CSS length or percentage, such as 14px, 1em, or 100%. Avoid rem here: The root size is what defines it.

### Root font size (M)

```css
--html-font-size-m
```

Sets the root font size (and the size of 1rem) at viewport widths 992px to 1279.98px.

Values: A positive CSS length or percentage, such as 14px, 1em, or 100%. Avoid rem here: The root size is what defines it.

### Root font size (S)

```css
--html-font-size-s
```

Sets the root font size (and the size of 1rem) at viewport widths 768px to 991.98px.

Values: A positive CSS length or percentage, such as 14px, 1em, or 100%. Avoid rem here: The root size is what defines it.

### Root font size (XL)

```css
--html-font-size-xl
```

Sets the root font size (and the size of 1rem) at viewport widths 1440px to 1919.98px.

Values: A positive CSS length or percentage, such as 14px, 1em, or 100%. Avoid rem here: The root size is what defines it.

### Root font size (XS)

```css
--html-font-size-xs
```

Sets the root font size (and the size of 1rem) at viewport widths 576px to 767.98px.

Values: A positive CSS length or percentage, such as 14px, 1em, or 100%. Avoid rem here: The root size is what defines it.

### Root font size (XXL)

```css
--html-font-size-xxl
```

Sets the root font size (and the size of 1rem) at viewport widths from 1920px.

Values: A positive CSS length or percentage, such as 14px, 1em, or 100%. Avoid rem here: The root size is what defines it.

### Root font size (XXS)

```css
--html-font-size-xxs
```

Sets the root font size (and the size of 1rem) at viewport widths up to 575.98px.

Values: A positive CSS length or percentage, such as 14px, 1em, or 100%. Avoid rem here: The root size is what defines it.

### Inserted text color

```css
--ins-color
```

Sets the text color of inserted text.

Values: Any CSS color, such as #345, rgb(40 60 80), or currentColor.

### Small print color

```css
--small-color
```

Sets the text color of small print.

Values: Any CSS color, such as #345, rgb(40 60 80), or currentColor.

### Small print font family

```css
--small-font-family
```

Sets the font stack used for small print.

Values: One or more font families separated by commas, such as "Inter", system-ui, sans-serif.

### Small print font size

```css
--small-font-size
```

Sets the text size of small print.

Values: A positive CSS length or percentage, such as 16px, 1rem, or 110%. Standard font-size keywords also work where the value feeds the font shorthand.

### Strong emphasis color

```css
--strong-color
```

Sets the text color of strongly emphasized text.

Values: Any CSS color, such as #345, rgb(40 60 80), or currentColor.

### Layout and navigation

### Sidebar shadow

```css
--aside-box-shadow
```

Sets the shadow around the sidebar.

Values: A CSS box-shadow value, such as 0 2px 8px #0003, or none. Separate multiple shadows with commas.

### Maximum content width

```css
--main-max-width
```

Caps the width of the main content area; it does not force the page to be that wide.

Values: A non-negative length or percentage, such as 960px or 90%, a sizing keyword such as max-content, or none to remove the cap.

### Navigation background

```css
--nav-background
```

Sets the main navigation bar background.

Values: Any CSS background shorthand: A color, transparent, or a gradient such as linear-gradient(#123, #234).

### Navigation corner radius

```css
--nav-border-radius
```

Rounds the navigation bar itself.

Values: One to four non-negative lengths or percentages, such as 0, 16px, or 50%. A slash separates horizontal and vertical radii.

### Navigation shadow

```css
--nav-box-shadow
```

Sets the navigation bar shadow.

Values: A CSS box-shadow value, such as 0 2px 8px #0003, or none. Separate multiple shadows with commas.

### Navigation item corner radius

```css
--nav-child-border-radius
```

Rounds the direct items in the main navigation bar.

Values: One to four non-negative lengths or percentages, such as 0, 16px, or 50%. A slash separates horizontal and vertical radii.

### Navigation text color

```css
--nav-color
```

Sets the navigation bar text color.

Values: Any CSS color, such as #345, rgb(40 60 80), or currentColor.

### Navigation item spacing

```css
--nav-gap
```

Sets the gap between navigation items and across wrapped rows.

Values: One or two non-negative lengths or percentages, such as 0, 8px, or 8px 16px.

### Navigation item alignment

```css
--nav-justify-content
```

Distributes spare space along the navigation bar.

Values: Flex alignment values such as start, center, end, space-between, space-around, or space-evenly.

### Navigation block margins

```css
--nav-margin-block
```

Sets the navigation bar's outer margins (top and bottom in horizontal writing).

Values: One or two lengths, percentages, or auto. For example, 0, 20px 4px, or auto.

### Navigation inline margins

```css
--nav-margin-inline
```

Sets the navigation bar's outer margins (left and right in horizontal writing).

Values: One or two lengths, percentages, or auto. For example, 0, 20px 4px, or auto.

### Scrollbar track color

```css
--scrollbar-bg-color
```

Colors the scrollbar track and the border around the thumb in browsers that support the WebKit scrollbar selectors.

Values: Any CSS color, such as #345, rgb(40 60 80), or currentColor.

### Scrollbar thumb color

```css
--scrollbar-color
```

Colors the draggable scrollbar thumb in browsers that support the WebKit scrollbar selectors.

Values: Any CSS color, such as #345, rgb(40 60 80), or currentColor.

### Minimum tab height

```css
--tab-min-height
```

Sets the minimum height of tab controls.

Values: A non-negative length or percentage, such as 40px or 2.5rem; intrinsic sizing keywords such as min-content also work.

### Tab padding block

```css
--tab-padding-block
```

Sets the padding above and below tab content.

Values: One non-negative length or percentage, such as 8px or 1rem. Use a single value so both tab layouts work.

### Tab padding inline

```css
--tab-padding-inline
```

Sets the padding on the inline sides of tab content.

Values: One non-negative length or percentage, such as 16px or 1rem. Use a single value so both tab layouts work.

### Forms and controls

### Button corner radius

```css
--button-border-radius
```

Rounds button corners before the framework applies any joined-group overrides.

Values: One to four non-negative lengths or percentages, such as 0, 16px, or 50%. A slash separates horizontal and vertical radii.

### Button shadow

```css
--button-box-shadow
```

Sets the default button shadow.

Values: A CSS box-shadow value, such as 0 2px 8px #0003, or none. Separate multiple shadows with commas.

### Button font

```css
--button-font
```

Sets the size, family and optional weight and style of button text. Buttons set their line height separately.

Values: A CSS font shorthand, such as 600 14px/20px system-ui. Include a size and family.

### Button padding inline

```css
--button-padding-inline
```

Sets the horizontal inset on buttons without an image or SVG icon.

Values: One or two non-negative lengths or percentages, such as 12px or 8px 16px.

### Fieldset shadow

```css
--fieldset-box-shadow
```

Sets the shadow around fieldsets.

Values: A CSS box-shadow value, such as 0 2px 8px #0003, or none. Separate multiple shadows with commas.

### Form field shadow

```css
--input-box-shadow
```

Sets the default shadow of text inputs, textareas and selects. Validation rules can replace it.

Values: A CSS box-shadow value, such as 0 2px 8px #0003, or none. Separate multiple shadows with commas.

### Form field shadow geometry

```css
--input-shadow-geometry
```

Sets the offsets, blur and spread used by the default and validation shadows on fields. Their colors are added separately.

Values: Two to four lengths without a color, such as 0 1px 4px 0. Only the blur must be non-negative; do not use none here.

### Components and effects

### Card shadow

```css
--article-box-shadow
```

Sets the shadow around article cards. The framework removes it on narrow screens.

Values: A CSS box-shadow value, such as 0 2px 8px #0003, or none. Separate multiple shadows with commas.

### Carousel corner radius

```css
--carousel-border-radius
```

Rounds the visible carousel items.

Values: One to four non-negative lengths or percentages, such as 0, 16px, or 50%. A slash separates horizontal and vertical radii.

### Minimum carousel image height

```css
--carousel-min-height
```

Sets the minimum height of a carousel item.

Values: A non-negative CSS length, such as 0, 16px, or 1rem.

### Carousel item width

```css
--carousel-width
```

Sets the width of carousel items.

Values: A non-negative length or percentage, such as 20rem or 10%, or auto. The built-in slide offsets do not follow this variable; verify navigation if you change the width.

### Dialog background color

```css
--dialog-background-color
```

Sets the fill color of a dialog surface.

Values: Any CSS color, such as #345, rgb(40 60 80), or currentColor.

### Dialog corner radius

```css
--dialog-border-radius
```

Rounds dialog corners. Edge-mounted dialogs flatten the corners that touch that edge.

Values: One to four non-negative lengths or percentages, such as 0, 16px, or 50%. A slash separates horizontal and vertical radii.

### Dialog content spacing

```css
--dialog-gap
```

Sets the space between direct children in the dialog.

Values: One or two non-negative lengths or percentages, such as 0, 12px, or 12px 20px.

### Dialog padding

```css
--dialog-padding
```

Sets the inset between the dialog border and its contents.

Values: One to four non-negative lengths or percentages, such as 0, 16px, or 8px 20px.

### Right-hand dialog text alignment

```css
--dialog-right-text-align
```

Aligns text inside the right-hand dialog variant only.

Values: A CSS text-align value such as start, center, end, left, right, or justify; use initial for the browser default.

### Figure header font

```css
--figure-header-font
```

Sets the font of an article header inside a figure.

Values: A CSS font shorthand, such as 600 14px/20px system-ui. Include a size and family.

### Figure body font

```css
--figure-section-font
```

Sets the font of an article section inside a figure.

Values: A CSS font shorthand, such as 600 14px/20px system-ui. Include a size and family.

### Separator line

```css
--hr-border-top
```

Sets the thickness, style and color of the visible horizontal rule.

Values: A CSS border value such as 2px dashed #888, 1px solid currentColor, or none to hide the line.

### Snackbar border

```css
--snackbar-color
```

Sets the accent on all four borders. Defaults to the primary color without changing the background or text.

Values: Any CSS color. Use the complementary color, a validation color from the palette, or a color of your own.


## Theme

https://css.kumbia.app/contents/theme

```html
<html data-theme="dark">
```


## Color

https://css.kumbia.app/contents/color

Violet is the default. Set `data-color` on `html` to choose another color.

```html
<html data-color="sky">
```

### Vars 👇

```css
[data-theme] {
    --color-sat: 100;
}

[data-theme=light] {
    --color-lig: 20;
}

[data-theme=dark] {
    --color-lig: 80;
}
```

```css
[data-color="red"] {
    --color-hue: 0;
}

[data-color="orange"] {
    --color-hue: 30;
}

[data-color="yellow"] {
    --color-hue: 60;
}

[data-color="lime"] {
    --color-hue: 90;
}

[data-color="green"] {
    --color-hue: 120;
}

[data-color="jade"] {
    --color-hue: 150;
}

[data-color="cyan"] {
    --color-hue: 180;
}

[data-color="sky"] {
    --color-hue: 210;
}

[data-color="blue"] {
    --color-hue: 240;
}

:where(html),
[data-color="violet"] {
    --color-hue: 270;
}

[data-color="magenta"] {
    --color-hue: 300;
}

[data-color="rose"] {
    --color-hue: 330;
}
```


## Typography

https://css.kumbia.app/contents/typography

### Heading scale

Use heading levels for the document outline, not for their appearance. KumbiaCSS gives each level its own family by default; change the heading family variables together if your project needs a single voice. The root size steps from 14 to 26 px across the responsive breakpoints; rem-based headings scale with it.

### h2, appropriate for important section titles.

### h3, suitable for subtitles.

### h4, good for sublevels in the structure

```html
<h1>h1, ideal for the main title</h1>
<h2>h2, appropriate for important section titles.</h2>
<h3>h3, suitable for subtitles.</h3>
<h4>h4, good for sublevels in the structure</h4>
<h5>h5, useful for less important titles</h5>
<h6>h6, helpful for small subtitles</h6>
```

This is the text of a paragraph. This is the text of a paragraph. This is the text of a paragraph. This is the text of a paragraph. This is the text of a paragraph. This is the text of a paragraph. This is the text of a paragraph.

```html
<p>This is the text of a paragraph. This is the text of a paragraph. This is the text of a paragraph. This is the text
    of a paragraph. This is the text of a paragraph. This is the text of a paragraph. This is the text of a paragraph.
</p>
<small>This is a small text.</small>
```

```html
<i>This is a italic text.</i>
<em>This is a emphasis colored text.</em>
<b>This is a bold text.</b>
<strong>This is a strong colored text.</strong>
```

## Inline text

https://css.kumbia.app/contents/text_semantics

Distinguish emphasis, importance, edits and citations without relying on color alone.

### Markup and behavior

Use <em> for emphasis, <strong> for importance, <del> and <ins> for edits, <cite> for a work title, and <small> for side notes.

### Example

Bring a pencil. The short scenario is optional.

Starts at 18:00 19:00. We will play The Quiet Keep.

Times are local.

```html
<p><strong>Bring a pencil.</strong> The short scenario is <em>optional</em>.</p>
<p>Starts at <del>18:00</del> <ins>19:00</ins>. We will play <cite>The Quiet Keep</cite>.</p>
<p><small>Times are local.</small></p>
```

### See also

Typography · Blockquote

### Vars 👇

```css
/* Framework defaults (reference only):
 * --color, light (violet): hsl(270 100 20);
 * --color, dark (violet): hsl(270 100 80);
 * --invalid-color: #B00020;
 * --valid-color: #00C853;
 */

:where(html) {
	--cite-color: var(--color);
	--del-color: var(--invalid-color);
	--ins-color: var(--valid-color);
	--em-color: var(--color);
	--strong-color: var(--color);
}
```

```css
/* Framework defaults (reference only):
 * --on-surface, light (violet): hsl(0 0 0);
 * --on-surface, dark (violet): hsl(0 0 95);
 */

:where(html) {
	--small-color: var(--on-surface);
	--small-font-family: "Helvetica";
	--small-font-size: 80%;
}
```


## Icons

https://css.kumbia.app/contents/icons

Use KumbiaCSS’s theme-aware icon treatment in buttons, links and form controls.

### Markup and behavior

Use a monochrome SVG with currentColor for a UI glyph, or an image under icons/md with the framework’s image filters. In dark mode monochrome glyphs are white; SVGs with their own colors keep those colors. Use empty alt text when a label already names the action.

### Example

```html
<a href="#icon-example" role="button" id="icon-example">
	<svg viewBox="0 0 24 24" fill="currentColor" width="18" height="18" aria-hidden="true">
		<path d="M12 17.3 18.2 21l-1.6-7.1 5.4-4.7-7.2-.6L12 2 9.2 8.6 2 9.2l5.4 4.7L5.8 21z"/>
	</svg>
	Example link
</a>
```

### See also

Theme · Button


## Page layout

https://css.kumbia.app/contents/page_layout

Give the page recognizable landmarks with native HTML.

### Markup and behavior

Content stacks by default. To create columns in a <header>, <section> or <footer>, use one direct <div> child per column. Other direct children keep a full row, and nested divs do not create columns in the outer container. Columns stack on narrow screens.

### Example

### Schedule

Doors open at 18:30.

Games begin at 19:00.

```html
<section aria-labelledby="layout-schedule">
	<h2 id="layout-schedule">Schedule</h2>
	<div><p>Doors open at 18:30.</p></div>
	<div><p>Games begin at 19:00.</p></div>
</section>
```

### See also

Card · Navigation bar

### Vars 👇

```css
/* Framework defaults (reference only):
 * --screen-l: 1280px;
 */

:where(html) {
	--main-max-width: var(--screen-l);
}
```


## Spacing

https://css.kumbia.app/contents/spacing

Keep related elements close. Leave more room between groups. Start with the space KumbiaCSS already provides before adding any of your own.

### At a glance

### 0 px · Controls that touch

Use adjacent buttons in an action row, or Field group for a field joined to its action. The joined edge has no gap; the outside edges keep their radius.

### 4 px · Small offsets

A `blockquote` starts 4 px in from the content edge and has 4 px of top padding. The line separates the quote from the surrounding text; there is no extra space at the end edge.

### 4 px — Floating labels

Reserve 4 px inside the gap before the next stacked input, select or textarea with a floating label. Do not add it before the first field or after the last. Joined controls still touch.

### 8–16 px — Inside a component

A switch uses 4 px between its items. 8 px separates carousel slides and the label from a checkbox or radio. 12 px keeps a snackbar message and close action together. 16 px is the default gap for a row of columns.

### 20–24 px — Layout structure

20 px is the default structural gap in an article, form, main, fieldset and dialog, and the lateral inset of an article’s content sections. A grid uses 24 px between its cells. Neither is the recommended distance between independent groups.

### 40 px · Single-line controls

Text inputs and buttons start at a minimum height of 40 px. That's a size, not a gap. A multiline field can grow taller.

### Try it

### Next session

Pick a table before joining the game.

Leave one seat open for a new player.

```html
<article aria-labelledby="spacing-session">
	<header>
		<h3 id="spacing-session">Next session</h3>
	</header>
	<section>
		<p>Pick a table before joining the game.</p>
		<blockquote>
			<p>Leave one seat open for a new player.</p>
		</blockquote>
		<label>
			<span>Table name</span>
			<input name="table" placeholder=" ">
		</label>
	</section>
	<footer>
		<button type="button">Preview</button>
		<button type="button">Save</button>
	</footer>
</article>
```

### When a project needs its own spacing

Use multiples of 4 px. These examples come from ROLEplus; they are not framework defaults.

### 16 px · Within a group

The comment field and its submit button belong together. Leave less space between them than between the composer and the discussion.

### 28 px · Between a discussion and its actions

In Radar, the last comment is 28 px from the composer. That matches the distance from the quote to the article actions. Measure visible edges: A 20 px gap plus an 8 px margin leaves 28 px.

### 40 px · Between independent groups

In Palancas, leave 40 px between the theme buttons and the next group, “Heart points”. Give each group its own heading; the extra space makes a horizontal rule unnecessary. Add it only between sibling sections, not before the first or after the last. Use CSS spacing, not line breaks.

### See also

Page layout · Card · Fieldset and legend · Blockquote

## Card

https://css.kumbia.app/contents/card

### The white unicorn

### The purest creature ever seen

A unicorn is a mythological creature from European folklore. He is usually represented as a white horse with antelope legs, goat eyes and hair, and a horn on his forehead. In modern representations, however, it is identical to a horse, differing only in the existence of the horn.

In medieval times, the horns of the unicorn were believed to have the power to neutralize poisons and were considered amulets for protection against disease. Although its existence has been the subject of debate, the unicorn continues to inspire stories of fantasy and magic, as well as an abundant production of merchandise for children today.

```html
<article>
    <header>
        <h2>The white unicorn</h2>
        <h3>The purest creature ever seen</h3>
    </header>
    <img alt="Image without padding inline." src="/img/upload/unicorn_right.jpg">
    <section>
        <p>A unicorn is a mythological creature from European folklore. He is usually represented as a white horse with antelope legs, goat eyes and hair, and a horn on his forehead. In modern representations, however, it is identical to a horse, differing only in the existence of the horn.</p>

        <p>In medieval times, the horns of the unicorn were believed to have the power to neutralize poisons and were considered amulets for protection against disease. Although its existence has been the subject of debate, the unicorn continues to inspire stories of fantasy and magic, as well as an abundant production of merchandise for children today.</p>
    </section>
    <footer>
        <button type="button"><span>Action button</span></button>
        <button type="button">Hello Unicorn</button>
        <button type="submit">Buy!</button>
    </footer>
</article>
```

### Vars 👇

```css
/* Framework defaults (reference only):
 * --complementary, light (violet): hsl(calc(270 + 180) 100 20);
 * --complementary, dark (violet): hsl(calc(270 + 180) 100 80);
 */

:where(html) {
	--article-box-shadow: 2px 2px 2px -1px var(--complementary);
}
```


## Figure and caption

https://css.kumbia.app/contents/figure

Pair an image with its own caption, or present a full-screen visual feature.

### Markup and behavior

Use <figure> and <figcaption>. The framework makes figure a viewport-height visual; it is not the same as inserting a small image into a paragraph. Put meaningful visual details in alt text.

### Example

```html
<figure>
	<img src="/img/kumbiacss.svg" alt="KumbiaCSS logo">
	<figcaption>The KumbiaCSS mark</figcaption>
</figure>
```

### See also

Card · Page layout

### Vars 👇

```css
/* Framework defaults (reference only):
 * --h2-font-size: 2.6rem;
 * --h2-font-family: "Verdana";
 * --body-font-family: "Helvetica";
 */

:where(html) {
	--figure-header-font: var(--h2-font-size) var(--h2-font-family);
	--figure-section-font: 14px/20px var(--body-font-family);
}
```


## Separator

https://css.kumbia.app/contents/separator

Separate two related blocks when the subject changes.

### Markup and behavior

Use <hr> for a thematic break rather than drawing a line with an empty element.

### Example

First, choose a scenario.

Next, invite your players.

```html
<p>First, choose a scenario.</p>
<hr>
<p>Next, invite your players.</p>
```

### See also

Page layout · Typography

### Vars 👇

```css
:where(html) {
	--hr-border-top: 1px solid #80808080;
}
```


## Scrollbar

https://css.kumbia.app/contents/scrollbar

Let the framework style a genuine scrolling region without adding a JavaScript scrollbar.

### Markup and behavior

Browser support and appearance vary. Do not hide overflowing content or invent a second scrollbar when the page itself can scroll.

### Example

```html
<section aria-labelledby="scrollbar-heading">
	<h2 id="scrollbar-heading">Reference notes</h2>
	<p>This section uses the page’s native scrollbar when necessary.</p>
</section>
```

### See also

Page layout · Code

### Vars 👇

```css
/* Framework defaults (reference only):
 * --background, light (violet): hsl(0 0 100);
 * --background, dark (violet): hsl(0 0 10);
 * --on-background, light (violet): hsl(0 0 0);
 * --on-background, dark (violet): hsl(0 0 90);
 */

:where(html) {
	--scrollbar-bg-color: var(--background);
	--scrollbar-color: var(--on-background);
}
```


## Link

https://css.kumbia.app/contents/link

Navigate with a link, even when it should look like a button.

### Markup and behavior

Give <a> an href for navigation. Add role="button" for the framework’s button-shaped link pattern; use a real button for actions on the current page.

### Example

Start in 2 minutes

```html
<p><a href="/contents/quick_start">Start in 2 minutes</a></p>
<a role="button" href="/contents/button">Explore buttons</a>
```

### See also

Button · Navigation bar


## Navigation bar

https://css.kumbia.app/contents/navigation_bar

```html
<nav>
    <a href="#home" id="home"><img alt="md/home" loading="lazy" src="/img/icons/md/home.svg" width="18" height="18"> Home</a>
    <a href="#feed" id="feed"><img alt="md/feed" loading="lazy" src="/img/icons/md/feed.svg" width="18" height="18"> Feed <sup></sup></a>
    <a href="#group" id="group"><img alt="md/group" loading="lazy" src="/img/icons/md/group.svg" width="18" height="18"> Group <sup>9+</sup></a>
    <a href="#chat" id="chat"><img alt="md/chat" loading="lazy" src="/img/icons/md/chat.svg" width="18" height="18"> Chat <sup>99+</sup></a>
    <a href="#notifications" id="notifications"><img alt="md/notifications" loading="lazy" src="/img/icons/md/notifications.svg" width="18" height="18"> Notices <sup>999+</sup></a>
</nav>
```

### Vars 👇

```css
/* Framework defaults (reference only):
 * --background, light (violet): hsl(0 0 100);
 * --background, dark (violet): hsl(0 0 10);
 * --box-shadow-complementary, light (violet): 0 1px 3px 1px hsl(calc(270 + 180) 100 20);
 * --box-shadow-complementary, dark (violet): 0 1px 3px 1px hsl(calc(270 + 180) 100 80);
 * --on-background, light (violet): hsl(0 0 0);
 * --on-background, dark (violet): hsl(0 0 90);
 */

:where(html) {
	--nav-background: var(--background);
	--nav-border-radius: 40px;
	--nav-box-shadow: var(--box-shadow-complementary);
	--nav-color: var(--on-background);
	--nav-gap: 0;
	--nav-justify-content: space-between;
	--nav-margin-block: 20px 4px;
	--nav-margin-inline: 20px;
	--nav-child-border-radius: 40px;
}

@media (max-width: 575.98px) {
	:not(aside)>nav:not(:has(dialog)) {
		--nav-border-radius: 0;
		--nav-margin-block: 0 4px;
		--nav-margin-inline: 0;
	}
}

@media (max-width: 575.98px) {
	:not(aside)>nav:not(:has(dialog))>* {
		--nav-child-border-radius: 0;
	}
}
```


## Aside nav

https://css.kumbia.app/contents/aside_nav

```html
<aside id="aside-nav">
    <nav>
        <a href="#home" id="home"><img alt="md/home" loading="lazy" src="/img/icons/md/home.svg" width="18" height="18"> Home</a>
        <a href="#car" id="car"><img alt="md/directions_car" loading="lazy" src="/img/icons/md/directions_car.svg" width="18" height="18"> Car</a>
        <a href="#subway" id="subway"><img alt="md/directions_subway" loading="lazy" src="/img/icons/md/directions_subway.svg" width="18" height="18"> Subway</a>
        <a href="#railway" id="railway"><img alt="md/directions_railway" loading="lazy" src="/img/icons/md/directions_railway.svg" width="18" height="18"> Railway</a>
        <a href="#walk" id="walk"><img alt="md/directions_walk" loading="lazy" src="/img/icons/md/directions_walk.svg" width="18" height="18"> Walk</a>
        <a href="#run" id="run"><img alt="md/directions_run" loading="lazy" src="/img/icons/md/directions_run.svg" width="18" height="18"> Run</a>
        <a href="#travel" id="travel"><img alt="md/travel" loading="lazy" src="/img/icons/md/travel.svg" width="18" height="18"> Travel</a>
    </nav>
</aside>
<a href="#overlay"></a>
<a role="button" href="#aside-nav">Open Aside Nav in mobile</a>
```

### Vars 👇

```css
:where(html) {
	--aside-box-shadow: 0;
}
```


## Menu

https://css.kumbia.app/contents/menu

```html
<menu>
    <li><a href="#item1"><img alt="md/content_cut" loading="lazy" src="/img/icons/md/content_cut.svg" width="18" height="18"> Item 1 <small>⌘X</small></a></li>
    <li><a href="#item2"><img alt="md/content_copy" loading="lazy" src="/img/icons/md/content_copy.svg" width="18" height="18"> Item 2 <small>⌘C</small></a></li>
    <li><a href="#item3"><img alt="md/content_paste" loading="lazy" src="/img/icons/md/content_paste.svg" width="18" height="18"> Item 3 <small>⌘V</small></a></li>
    <li>
        <a href="#menu-2"><img alt="md/cloud" loading="lazy" src="/img/icons/md/cloud.svg" width="18" height="18"> Menu 2 <img alt="md/arrow_right" loading="lazy" src="/img/icons/md/arrow_right.svg" width="18" height="18"></a>

        <menu id="menu-2">
            <li><a href="#item4"><img alt="md/content_cut" loading="lazy" src="/img/icons/md/content_cut.svg" width="18" height="18"> Item 4 <small>⌘X</small></a></li>
            <li><a href="#item5"><img alt="md/content_copy" loading="lazy" src="/img/icons/md/content_copy.svg" width="18" height="18"> Item 5 <small>⌘C</small></a></li>
            <li>
                <a href="#menu-3"><img alt="md/cloud" loading="lazy" src="/img/icons/md/cloud.svg" width="18" height="18"> Menu 3 <img alt="md/arrow_right" loading="lazy" src="/img/icons/md/arrow_right.svg" width="18" height="18"></a>

                <menu id="menu-3">
                    <li><a href="#item7"><img alt="md/content_cut" loading="lazy" src="/img/icons/md/content_cut.svg" width="18" height="18"> Item 7 <small>⌘X</small></a></li>
                    <li>
                        <a href="#menu-4"><img alt="md/cloud" loading="lazy" src="/img/icons/md/cloud.svg" width="18" height="18"> Menu 4 <img alt="md/arrow_right" loading="lazy" src="/img/icons/md/arrow_right.svg" width="18" height="18"></a>

                        <menu id="menu-4">
                            <li>
                                <a href="#menu-5"><img alt="md/cloud" loading="lazy" src="/img/icons/md/cloud.svg" width="18" height="18"> Menu 5 <img alt="md/arrow_right" loading="lazy" src="/img/icons/md/arrow_right.svg" width="18" height="18"></a>

                                <menu id="menu-5">
                                    <li><a href="#item13"><img alt="md/content_cut" loading="lazy" src="/img/icons/md/content_cut.svg" width="18" height="18"> Item 13 <small>⌘X</small></a></li>
                                    <li><a href="#item14"><img alt="md/content_copy" loading="lazy" src="/img/icons/md/content_copy.svg" width="18" height="18"> Item 14 <small>⌘C</small></a></li>
                                    <li><a href="#item15"><img alt="md/content_paste" loading="lazy" src="/img/icons/md/content_paste.svg" width="18" height="18"> Item 15 <small>⌘V</small></a></li>
                                </menu>
                            </li>
                            <li><a href="#item10"><img alt="md/content_cut" loading="lazy" src="/img/icons/md/content_cut.svg" width="18" height="18"> Item 10 <small>⌘X</small></a></li>
                            <li><a href="#item11"><img alt="md/content_copy" loading="lazy" src="/img/icons/md/content_copy.svg" width="18" height="18"> Item 11 <small>⌘C</small></a></li>
                            <li><a href="#item12"><img alt="md/content_paste" loading="lazy" src="/img/icons/md/content_paste.svg" width="18" height="18"> Item 12 <small>⌘V</small></a></li>
                        </menu>
                    </li>
                    <li><a href="#item8"><img alt="md/content_copy" loading="lazy" src="/img/icons/md/content_copy.svg" width="18" height="18"> Item 8 <small>⌘C</small></a></li>
                    <li><a href="#item9"><img alt="md/content_paste" loading="lazy" src="/img/icons/md/content_paste.svg" width="18" height="18"> Item 9 <small>⌘V</small></a></li>
                </menu>
            </li>
            <li><a href="#item6"><img alt="md/content_paste" loading="lazy" src="/img/icons/md/content_paste.svg" width="18" height="18"> Item 6 <small>⌘V</small></a></li>
        </menu>
    </li>
</menu>
```


## Tabs

https://css.kumbia.app/contents/tabs

`data-tabs` has no numbered limit. Keep each label immediately before its panel and give each radio group a unique `name`. Older markup with numbered `tab-1` through `tab-8` still works, but is limited to eight panels.

Press Tab to enter a group and use the arrow keys to change the selected panel. Use a different radio `name` for each group and place each panel immediately after its label.

```html
<section data-tabs aria-label="Example panels">
    <label>
        <input type="radio" name="example-panels" checked>
        <span>First</span>
    </label>
    <section>First panel</section>
    <label>
        <input type="radio" name="example-panels">
        <span>Second</span>
    </label>
    <section>Second panel</section>
    <label>
        <input type="radio" name="example-panels">
        <span>Third</span>
    </label>
    <section>Third panel</section>
</section>
```

## Carousel

https://css.kumbia.app/contents/carousel

The CSS-only carousel supports up to eight slides. Keep the same radio `name` within one carousel and use a different name for each carousel on the page. Put each image and its radio inside the same `picture`.

```html
<div>
    <picture>
        <input type="radio" name="carousel_1" checked>
        <a href="#floating_city"><img src="/img/upload/floating_city.jpg"></a>
    </picture>

    <picture>
        <input type="radio" name="carousel_1">
        <a href="#force_of_nature"><img src="/img/upload/force_of_nature.jpg"></a>
    </picture>

    <picture>
        <input type="radio" name="carousel_1">
        <a href="#sea_wyrm"><img src="/img/upload/sea_wyrm.jpg"></a>
    </picture>
</div>
```

## Form

https://css.kumbia.app/contents/form

Keep the controls that submit together in one native form.

### Markup and behavior

Wrap each field with a <label>. Use a submit button and a real action URL in your app. Native validation runs before submission; KumbiaCSS styles the form without handling its data.

### Example

```html
<form action="/contents/form" method="get">
	<label>
		<span>Table name</span>
		<input name="table" required placeholder>
	</label>
	<button type="submit">Try submission</button>
</form>
```

### See also

Fieldset and legend · Text field · Button


## Fieldset and legend

https://css.kumbia.app/contents/fieldset

Group controls that answer the same question.

### Markup and behavior

Put <legend> first so it names the group, then use individual labels for the controls. Both elements get the framework’s rounded outline.

### Example

```html
<fieldset>
	<legend>Session format</legend>
	<label><input name="format" type="radio" checked> In person</label>
	<label><input name="format" type="radio"> Online</label>
</fieldset>
```

### See also

Form · Radio button

### Vars 👇

```css
/* Framework defaults (reference only):
 * --box-shadow-complementary, light (violet): 0 1px 3px 1px hsl(calc(270 + 180) 100 20);
 * --box-shadow-complementary, dark (violet): 0 1px 3px 1px hsl(calc(270 + 180) 100 80);
 */

:where(html) {
	--fieldset-box-shadow: var(--box-shadow-complementary);
}
```


## Button

https://css.kumbia.app/contents/button

I am a link <a> in KumbiaCSS.

<a role=button> <button> <button type=button role=button>

<button type=button> <button type=reset> <button type=submit>

"> "> ">

<button> <button>

```html
<p>
    <a href="#template">I am a link &lt;a> in KumbiaCSS.</a>
</p>
<p>
    <a role="button" href="#template">&lt;a role=button></a>
    <button>&lt;button></button>
    <button type="button" role="button">&lt;button type=button role=button></button>
</p>
<p>
    <button type="button">&lt;button type=button></button>
    <button type="reset">&lt;button type=reset></button>
    <button type="submit">&lt;button type=submit></button>
</p>
<p>
    <input type="button" value="&lt;input type=button>">
    <input type="reset" value="&lt;input type=reset>">
    <input type="submit" value="&lt;input type=submit>">
</p>
<p>
    <button><img alt="md/add_circle" loading="lazy" src="/img/icons/md/add_circle.svg" width="18" height="18"> &lt;button></button>
    <button disabled><img alt="md/add_circle" loading="lazy" src="/img/icons/md/add_circle.svg" width="18" height="18"> &lt;button></button>
</p>
<div>
    <button type="button">&lt;button type=button></button>
    <button type="reset">&lt;button type=reset></button>
    <button type="submit">&lt;button type=submit></button>
</div>
```

### Vars 👇

```css
/* Framework defaults (reference only):
 * --box-shadow-color, light (violet): 0 1px 3px 1px hsl(270 100 20);
 * --box-shadow-color, dark (violet): 0 1px 3px 1px hsl(270 100 80);
 * --body-font-family: "Helvetica";
 */

:where(html) {
	--button-border-radius: 20px;
	--button-box-shadow: var(--box-shadow-color);
	--button-font: 14px/20px var(--body-font-family);
	--button-padding-inline: 24px;
}
```


## Text field

https://css.kumbia.app/contents/text_field

```html
<div>
    <label>
        <input type="text" name="fields[]">
    </label>
    <label>
        <input type="text" name="fields[]">
        <i>Helper text</i>
    </label>
    <label>
        <span>Label</span>
        <input type="text" name="fields[]" placeholder>
    </label>
</div>
<div>
    <label>
        <span>Label</span>
        <input type="text" name="fields[]" placeholder>
        <i>Helper text</i>
    </label>
    <label>
        <span>Label</span>
        <input type="text" name="fields[]" placeholder aria-invalid="false">
        <i>Everything's fine!</i>
    </label>
    <label>
        <span>Label</span>
        <input type="text" name="fields[]" placeholder aria-invalid="true">
        <i>Error text</i>
    </label>
</div>
<div>
    <label>
        <span>Label</span>
        <img alt="md/search" loading="lazy" src="/img/icons/md/search.svg" width="18" height="18">
        <input type="text" name="fields[]" placeholder>
        <i>Helper text</i>
    </label>
    <label>
        <span>Label</span>
        <input type="text" name="fields[]" placeholder aria-invalid="false">
        <img alt="md/search" loading="lazy" src="/img/icons/md/search.svg" width="18" height="18">
        <i>Everything's fine!</i>
    </label>
    <label>
        <span>Label</span>
        <img alt="md/search" loading="lazy" src="/img/icons/md/search.svg" width="18" height="18">
        <input type="text" name="fields[]" placeholder aria-invalid="true">
        <img alt="md/search" loading="lazy" src="/img/icons/md/search.svg" width="18" height="18">
        <i>Error text</i>
    </label>
</div>
```

### Password field

Use a single editable password input. KumbiaCSS styles the field; the browser masks what you type. To show or hide the same value with a button, see the working KumbiaJS example.

```html
<label>
	<span>Example password</span>
	<input type="password" name="password" autocomplete="current-password" placeholder>
</label>
```

### Vars 👇

```css
/* Framework defaults (reference only):
 * --color, light (violet): hsl(270 100 20);
 * --color, dark (violet): hsl(270 100 80);
 */

:where(html) {
	--input-shadow-geometry: 1px 1px 5px 0px;
	--input-box-shadow: var(--input-shadow-geometry) var(--color);
}
```


## Field group

https://css.kumbia.app/contents/field_group

Attach a field and its adjacent action without writing new layout styles.

### Markup and behavior

Set data-field-group on the row that contains the field and the button as direct siblings. Link a separate label to the input with for and id. The inner corners meet; the outside corners retain their normal shape.

### Example

```html
<form action="/contents/field_group" method="get">
	<label for="filter-name">Filter name</label>
	<footer data-field-group>
		<input id="filter-name" type="text" name="filter">
		<button type="submit">Apply</button>
	</footer>
</form>
```

### See also

Text field · Button · Search


## Textarea

https://css.kumbia.app/contents/textarea

```html
<div>
    <label>
        <textarea name="fields[]"></textarea>
    </label>
    <label>
        <textarea name="fields[]"></textarea>
        <i>Helper text</i>
    </label>
    <label>
        <span>Label</span>
        <textarea name="fields[]" placeholder></textarea>
    </label>
</div>
<div>
    <label>
        <span>Label</span>
        <textarea name="fields[]" placeholder></textarea>
        <i>Helper text</i>
    </label>
    <label>
        <span>Label</span>
        <textarea name="fields[]" placeholder aria-invalid="false"></textarea>
        <i>Everything's fine!</i>
    </label>
    <label>
        <span>Label</span>
        <textarea name="fields[]" placeholder aria-invalid="true"></textarea>
        <i>Error text</i>
    </label>
</div>
<div>
    <label>
        <span>Label</span>
        <img alt="md/search" loading="lazy" src="/img/icons/md/search.svg" width="18" height="18">
        <textarea name="fields[]" placeholder></textarea>
        <i>Helper text</i>
    </label>
    <label>
        <span>Label</span>
        <textarea name="fields[]" placeholder aria-invalid="false"></textarea>
        <img alt="md/search" loading="lazy" src="/img/icons/md/search.svg" width="18" height="18">
        <i>Everything's fine!</i>
    </label>
    <label>
        <span>Label</span>
        <img alt="md/search" loading="lazy" src="/img/icons/md/search.svg" width="18" height="18">
        <textarea name="fields[]" placeholder aria-invalid="true"></textarea>
        <img alt="md/search" loading="lazy" src="/img/icons/md/search.svg" width="18" height="18">
        <i>Error text</i>
    </label>
</div>
```

### Vars 👇

```css
/* Framework defaults (reference only):
 * --color, light (violet): hsl(270 100 20);
 * --color, dark (violet): hsl(270 100 80);
 */

:where(html) {
	--input-shadow-geometry: 1px 1px 5px 0px;
	--input-box-shadow: var(--input-shadow-geometry) var(--color);
}
```


## Search

https://css.kumbia.app/contents/search

```html
<div>
    <search>
        <form>
            <label>
                <span>Search</span>
                <a href="#go-back"><img alt="md/arrow_back" loading="lazy" src="/img/icons/md/arrow_back.svg" width="18" height="18"></a>
                <input type="search" name="query" placeholder>
                <button><img alt="md/search" loading="lazy" src="/img/icons/md/search.svg" width="18" height="18"></button>
                <i>Helper text</i>
            </label>
        </form>
    </search>
    <search>
        <form>
            <label>
                <button><img alt="md/search" loading="lazy" src="/img/icons/md/search.svg" width="18" height="18"></button>
                <input type="search" name="query" placeholder="Search...">
            </label>
        </form>
    </search>
</div>
```

### Vars 👇

```css
/* Framework defaults (reference only):
 * --color, light (violet): hsl(270 100 20);
 * --color, dark (violet): hsl(270 100 80);
 */

:where(html) {
	--input-shadow-geometry: 1px 1px 5px 0px;
	--input-box-shadow: var(--input-shadow-geometry) var(--color);
}
```


## Select

https://css.kumbia.app/contents/select

```html
<div>
    <label>
        <select name="fields[]">
            <option value="">Select one...</option>
            <option value="item_1">Item 1</option>
            <option value="item_2">Item 2</option>
            <option value="item_3">Item 3</option>
        </select>
    </label>
    <label>
        <select name="fields[]">
            <option value="">Select one...</option>
            <option value="item_1">Item 1</option>
            <option value="item_2">Item 2</option>
            <option value="item_3">Item 3</option>
        </select>
        <i>Helper text</i>
    </label>
    <label>
        <span>Label</span>
        <select name="fields[]" placeholder="Necessary with label">
            <option value="">Select one...</option>
            <option value="item_1">Item 1</option>
            <option value="item_2">Item 2</option>
            <option value="item_3">Item 3</option>
        </select>
    </label>
</div>
<div>
    <label>
        <span>Label</span>
        <select name="fields[]" placeholder>
            <option value="">Select one...</option>
            <option value="item_1">Item 1</option>
            <option value="item_2">Item 2</option>
            <option value="item_3">Item 3</option>
        </select>
        <i>Helper text</i>
    </label>
    <label>
        <span>Label</span>
        <select name="fields[]" placeholder aria-invalid="false">
            <option value="">Select one...</option>
            <option value="item_1">Item 1</option>
            <option value="item_2">Item 2</option>
            <option value="item_3">Item 3</option>
        </select>
        <i>Everything's fine!</i>
    </label>
    <label>
        <span>Label</span>
        <select name="fields[]" placeholder aria-invalid="true">
            <option value="">Select one...</option>
            <option value="item_1">Item 1</option>
            <option value="item_2">Item 2</option>
            <option value="item_3">Item 3</option>
        </select>
        <i>Error text</i>
    </label>
</div>
```

### Vars 👇

```css
/* Framework defaults (reference only):
 * --color, light (violet): hsl(270 100 20);
 * --color, dark (violet): hsl(270 100 80);
 */

:where(html) {
	--input-shadow-geometry: 1px 1px 5px 0px;
	--input-box-shadow: var(--input-shadow-geometry) var(--color);
}
```


## Datalist

https://css.kumbia.app/contents/datalist

```html
<div>
    <label>
        <span>Choose a browser</span>
        <input type="text" list="browsers" name="fields[]" placeholder>
        <datalist id="browsers">
            <option value="Brave">Brave</option>
            <option value="Chrome">Chrome</option>
            <option value="Edge">Edge</option>
            <option value="Firefox">Firefox</option>
            <option value="Opera">Opera</option>
            <option value="Safari">Safari</option>
            <option value="Tor">Tor</option>
            <option value="Vivaldi">Vivaldi</option>
        </datalist>
    </label>
</div>
```

### Vars 👇

```css
/* Framework defaults (reference only):
 * --color, light (violet): hsl(270 100 20);
 * --color, dark (violet): hsl(270 100 80);
 */

:where(html) {
	--input-shadow-geometry: 1px 1px 5px 0px;
	--input-box-shadow: var(--input-shadow-geometry) var(--color);
}
```


## Checkbox

https://css.kumbia.app/contents/checkbox

```html
<label>
    <input type="checkbox" name="checked" checked>
    Checked
</label>
<label>
    <input type="checkbox" name="readonly" readonly>
    Readonly as Indeterminate
</label>
<label>
    <input type="checkbox" name="empty">
    Empty
</label>
<hr>
<label>
    <input type="checkbox" name="checked_disabled" checked disabled>
    Checked Disabled
</label>
<label>
    <input type="checkbox" name="readonly_disabled" readonly disabled>
    Readonly Disabled
</label>
<label>
    <input type="checkbox" name="empty_disabled" disabled>
    Empty Disabled
</label>
```


## Radio button

https://css.kumbia.app/contents/radio_button

```html
<label>
    <input type="radio" name="radio" value="checked" checked>
    Checked
</label>
<label>
    <input type="radio" name="radio" value="empty">
    Empty
</label>
<hr>
<label>
    <input type="radio" name="radio_disabled" value="checked_disabled" checked disabled>
    Checked Disabled
</label>
<label>
    <input type="radio" name="radio_disabled" value="empty_disabled" disabled>
    Empty Disabled
</label>
```


## Switch

https://css.kumbia.app/contents/switch

```html
<div>
    <label for="switch-1">
        <input type="checkbox" id="switch-1">
        <span><img alt="md/wifi" loading="lazy" src="/img/icons/md/wifi.svg" width="18" height="18"></span>
    </label>
    <label for="switch-2">
        <input type="checkbox" id="switch-2" checked>
        No <span></span> Yes
    </label>
    <label for="switch-3">
        <input type="checkbox" id="switch-3" disabled>
        Rat race <span></span> Fuck you money
    </label>
</div>
```


## Slider

https://css.kumbia.app/contents/slider

```html
<label>
    <small><b>Slider:</b></small>
    <div>
        <img alt="md/remove" loading="lazy" src="/img/icons/md/remove.svg" width="18" height="18">        <input type="range" max="10" step="1">
        <img alt="md/add" loading="lazy" src="/img/icons/md/add.svg" width="18" height="18">    </div>
    <i>Helper text</i>
</label>
<label>
    <small><b>Disabled slider:</b></small>
    <div>
        <img alt="md/volume_down" loading="lazy" src="/img/icons/md/volume_down.svg" width="18" height="18">        <input type="range" max="10" step="1" aria-invalid="true" disabled>
        <img alt="md/volume_up" loading="lazy" src="/img/icons/md/volume_up.svg" width="18" height="18">    </div>
    <i>Error text</i>
</label>
```


## List

https://css.kumbia.app/contents/list

Avatar + Text + Checkbox (inside Label)

Img + Text + Small (inside Label)

Img (height=64) + Text + Small (inside Label)

Img (height=64) + Text + Small (inside Label) Two-line list

Img (height=64) + Text + Small (inside Label) Two-line list Three-line list

```html
<ul>
    <li>Only Text</li>
    <li>
        <img alt="md/person" loading="lazy" src="/img/icons/md/person.svg" width="18" height="18"> Icon + Text
    </li>
    <li>
        <label>
            <img src="/img/avatars/xxs.lobo_blanco.png" width="40" height="40">
            <p>Avatar + Text + Checkbox (inside Label)</p>
            <input type="checkbox">
        </label>
    </li>
    <li>
        <label>
            <img src="/img/products/coffee_pot.jpg" width="56" height="56">
            <p>Img + Text + Small (inside Label)</p>
            <small>99+</small>
        </label>
    </li>
    <li>
        <label>
            <img src="/img/products/coffee_pot.jpg" width="64" height="64">
            <p>Img (height=64) + Text + Small (inside Label)</p>
            <input type="checkbox">
        </label>
    </li>
    <li>
        <label>
            <img src="/img/products/coffee_pot.jpg" width="64" height="64">
            <p>Img (height=64) + Text + Small (inside Label)<br>
            Two-line list</p>
            <input type="checkbox">
        </label>
    </li>
    <li>
        <label>
            <img src="/img/products/coffee_pot.jpg" width="64" height="64">
            <p>Img (height=64) + Text + Small (inside Label)<br>
            Two-line list<br>
            Three-line list</p>
            <input type="checkbox">
        </label>
    </li>
</ul>
```


## Blockquote

https://css.kumbia.app/contents/blockquote

Set a longer quotation apart from the surrounding text.

### Markup and behavior

Use <blockquote> for block quotations. KumbiaCSS adds a thick accent line, a 4 px inline-start margin, no inline-end margin or padding, and 4 px of top padding. Use <q> for an inline quote; it is not a miniature blockquote.

### Example

We always keep a seat open for a first-time player.

The organizer called this the open-seat rule.

```html
<blockquote>
	<p>We always keep a seat open for a first-time player.</p>
</blockquote>
<p>The organizer called this <q>the open-seat rule</q>.</p>
```

### See also

Typography · Code


## Code

https://css.kumbia.app/contents/code

Show code inside a sentence or on its own lines.

### Inline code

Use <code> for a short piece of code that belongs in a sentence.

Add `required` to an input the user must fill in.

```html
<p>Add <code>required</code> to an input the user must fill in.</p>
```

### Code block

Add `data-lang="html"` to <code> to display the example on its own lines. The block keeps the indentation and wraps on narrow screens.

```html
<label>
	<span>Email</span>
	<input type="email" name="email" required>
</label>
```

### See also

Blockquote · Text field


## Table

https://css.kumbia.app/contents/table

Present comparable values as a table rather than laying out the page with one.

### Markup and behavior

Use a <caption>, <th> headers and <tbody> rows. Use scope on header cells to make the relationships clear. The framework draws separators and alternate row backgrounds.

### Example

```html
<table>
	<caption>Open tables</caption>
	<thead><tr><th scope="col">Game</th><th scope="col">Seats</th></tr></thead>
	<tbody>
		<tr><td>Dragonbane</td><td>2</td></tr>
		<tr><td>Malandros</td><td>1</td></tr>
	</tbody>
</table>
```

### See also

List · Typography


## Accordion

https://css.kumbia.app/contents/accordion

Let readers reveal more content with a native disclosure.

### Markup and behavior

Put <summary> first inside <details>. The KumbiaCSS chevron sits at the end and changes direction when open. Use open to expand the item by default, or use the same name on sibling disclosures to let the browser keep only one open.

### Example

At 19:00.

A pencil and a character sheet.

```html
<details name="arrival">
	<summary>When do we start?</summary>
	<p>At 19:00.</p>
</details>
<details name="arrival">
	<summary>What should I bring?</summary>
	<p>A pencil and a character sheet.</p>
</details>
```

### See also

Dialog · Tabs · Blockquote


## Dialog

https://css.kumbia.app/contents/dialog

Open the example dialog, then close it with the Close button or the Esc key.

command tells the browser what to do when you press the button. Use show-modal to open the dialog and close to close it. commandfor tells the browser which dialog to use by matching its id.

### Example dialog

This text appears when the dialog opens.

In this example, both buttons use commandfor="dialog-1" to control the same dialog. A browser that supports these attributes runs both actions without JavaScript.

```html
<button type="button"
        command="show-modal"
        commandfor="dialog-1">
    Open example dialog</button>
<dialog id="dialog-1"
        aria-labelledby="title-dialog-1">
    <header>
        <h3 id="title-dialog-1">Example dialog</h3>
    </header>
    <section>
        <p>This text appears when the dialog opens.</p>
    </section>
    <footer>
        <button type="button"
                command="close"
                commandfor="dialog-1">Close</button>
    </footer>
</dialog>
```

### Example dialog

This text appears when the dialog opens.

```html
<button type="button"
        command="show-modal"
        commandfor="dialog-bottom-2">
    Open at the bottom</button>
<dialog id="dialog-bottom-2"
        aria-labelledby="title-dialog-bottom-2">
    <header>
        <h3 id="title-dialog-bottom-2">Example dialog</h3>
    </header>
    <section>
        <p>This text appears when the dialog opens.</p>
    </section>
    <footer>
        <button type="button"
                command="close"
                commandfor="dialog-bottom-2">Close</button>
    </footer>
</dialog>
```

### Example dialog

This text appears when the dialog opens.

```html
<button type="button"
        command="show-modal"
        commandfor="dialog-left-3">
    Open on the left</button>
<dialog id="dialog-left-3"
        aria-labelledby="title-dialog-left-3">
    <header>
        <h3 id="title-dialog-left-3">Example dialog</h3>
    </header>
    <section>
        <p>This text appears when the dialog opens.</p>
    </section>
    <footer>
        <button type="button"
                command="close"
                commandfor="dialog-left-3">Close</button>
    </footer>
</dialog>
```

### Example dialog

This text appears when the dialog opens.

```html
<button type="button"
        command="show-modal"
        commandfor="dialog-right-4">
    Open on the right</button>
<dialog id="dialog-right-4"
        aria-labelledby="title-dialog-right-4">
    <header>
        <h3 id="title-dialog-right-4">Example dialog</h3>
    </header>
    <section>
        <p>This text appears when the dialog opens.</p>
    </section>
    <footer>
        <button type="button"
                command="close"
                commandfor="dialog-right-4">Close</button>
    </footer>
</dialog>
```

### Example dialog

This text appears when the dialog opens.

```html
<button type="button"
        command="show-modal"
        commandfor="dialog-top-5">
    Open at the top</button>
<dialog id="dialog-top-5"
        aria-labelledby="title-dialog-top-5">
    <header>
        <h3 id="title-dialog-top-5">Example dialog</h3>
    </header>
    <section>
        <p>This text appears when the dialog opens.</p>
    </section>
    <footer>
        <button type="button"
                command="close"
                commandfor="dialog-top-5">Close</button>
    </footer>
</dialog>
```

### Example dialog

This text appears when the dialog opens.

```html
<button type="button"
        command="show-modal"
        commandfor="dialog-full-6">
    Open full screen</button>
<dialog id="dialog-full-6"
        aria-labelledby="title-dialog-full-6">
    <header>
        <h3 id="title-dialog-full-6">Example dialog</h3>
    </header>
    <section>
        <p>This text appears when the dialog opens.</p>
    </section>
    <footer>
        <button type="button"
                command="close"
                commandfor="dialog-full-6">Close</button>
    </footer>
</dialog>
```

### Vars 👇

```css
/* Framework defaults (reference only):
 * --surface, light (violet): hsl(0 0 87.5);
 * --surface, dark (violet): hsl(0 0 15);
 */

:where(html) {
	--dialog-background-color: var(--surface);
	--dialog-border-radius: 16px;
	--dialog-gap: 20px;
	--dialog-padding: 0;
	--dialog-right-text-align: initial;
}
```


## Snackbar

https://css.kumbia.app/contents/snackbar

Show a brief message without interrupting the page. Dismiss it with the × button, Esc or a click outside.

Info Warning Done Error

You have a new message.

Your session will expire soon.

Your changes have been saved.

Could not save your changes. Try again.

Each button points to its snackbar with `commandfor`. No JavaScript is needed.

```html
<p>
	<button type="button" command="show-popover" commandfor="snackbar-info">Info</button>
	<button type="button" command="show-popover" commandfor="snackbar-warning">Warning</button>
	<button type="button" command="show-popover" commandfor="snackbar-valid">Done</button>
	<button type="button" command="show-popover" commandfor="snackbar-invalid">Error</button>
</p>
<section id="snackbar-info" popover>
	<p>You have a new message.</p>
	<button type="button" command="hide-popover" commandfor="snackbar-info" aria-label="Close notification">
		<img src="/img/icons/md/close.svg" alt="">
	</button>
</section>
<section id="snackbar-warning" popover>
	<p>Your session will expire soon.</p>
	<button type="button" command="hide-popover" commandfor="snackbar-warning" aria-label="Close notification">
		<img src="/img/icons/md/close.svg" alt="">
	</button>
</section>
<section id="snackbar-valid" popover>
	<p>Your changes have been saved.</p>
	<button type="button" command="hide-popover" commandfor="snackbar-valid" aria-label="Close notification">
		<img src="/img/icons/md/close.svg" alt="">
	</button>
</section>
<section id="snackbar-invalid" popover>
	<p>Could not save your changes. Try again.</p>
	<button type="button" command="hide-popover" commandfor="snackbar-invalid" aria-label="Close notification">
		<img src="/img/icons/md/close.svg" alt="">
	</button>
</section>
```

### Colors

Use the primary color for information, the complementary color for warnings, `--invalid-color` for errors or danger, and `--valid-color` for completed actions. The border is the only thing that changes.

Set `--snackbar-color` in your stylesheet to use a palette variable or any CSS color, such as `#7653a6`. Keep the message clear without color.

```css
/* Palette defaults: --valid-color: #00C853; --invalid-color: #B00020; */
#snackbar-warning {
	--snackbar-color: var(--complementary);
}

#snackbar-valid {
	--snackbar-color: var(--valid-color);
}

#snackbar-invalid {
	--snackbar-color: var(--invalid-color);
}
```

### Vars 👇

```css
/* Framework defaults (reference only):
 * --color, light (violet): hsl(270 100 20);
 * --color, dark (violet): hsl(270 100 80);
 */

[id*="snackbar"][popover] {
	--snackbar-color: var(--color);
}
```


## Progress indicator

https://css.kumbia.app/contents/progress

```html
<progress></progress>
<progress value="25" max="100"></progress>
```


## Inspiration

https://css.kumbia.app/contents/inspiration

### More references 👇
