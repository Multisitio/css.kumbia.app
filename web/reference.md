# KumbiaCSS reference (26120712)

KumbiaCSS styles native HTML without classes or client-side JavaScript.

- [Start in 2 minutes](https://css.kumbia.app/contents/quick_start)
- [Download the stylesheet](https://css.kumbia.app/css/kumbia.min.css)

## Contents

- [Introduction](https://css.kumbia.app/contents/introduction)
- [Start in 2 minutes](https://css.kumbia.app/contents/quick_start)
- [Theme](https://css.kumbia.app/contents/theme)
- [Color](https://css.kumbia.app/contents/color)
- [Typography](https://css.kumbia.app/contents/typography)
- [Button](https://css.kumbia.app/contents/button)
- [Card](https://css.kumbia.app/contents/card)
- [Carousel](https://css.kumbia.app/contents/carousel)
- [Checkbox](https://css.kumbia.app/contents/checkbox)
- [Datalist](https://css.kumbia.app/contents/datalist)
- [Dialog](https://css.kumbia.app/contents/dialog)
- [List](https://css.kumbia.app/contents/list)
- [Menu](https://css.kumbia.app/contents/menu)
- [Navigation bar](https://css.kumbia.app/contents/navigation_bar)
- [Aside nav](https://css.kumbia.app/contents/aside_nav)
- [Progress indicator](https://css.kumbia.app/contents/progress)
- [Radio button](https://css.kumbia.app/contents/radio_button)
- [Search](https://css.kumbia.app/contents/search)
- [Select](https://css.kumbia.app/contents/select)
- [Slider](https://css.kumbia.app/contents/slider)
- [Snackbar](https://css.kumbia.app/contents/snackbar)
- [Switch](https://css.kumbia.app/contents/switch)
- [Tabs](https://css.kumbia.app/contents/tabs)
- [Text field](https://css.kumbia.app/contents/text_field)
- [Textarea](https://css.kumbia.app/contents/textarea)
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

Download KumbiaCSS now and link /css/kumbia.min.css in your template head.

```html
<link href="/css/kumbia.min.css" rel="stylesheet">
```

### Example template

```html
<!DOCTYPE html>
<html data-color="green" data-theme="light" lang="en">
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
<html lang="en" data-color="green" data-theme="light">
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


## Theme

https://css.kumbia.app/contents/theme

```html
<html data-theme="dark">
```


## Color

https://css.kumbia.app/contents/color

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

### Vars 👇

```css
--html-font-size-xxs: 14px;
--html-font-size-xs: 16px;
--html-font-size-s: 18px;
--html-font-size-m: 20px;
--html-font-size-l: 22px;
--html-font-size-xl: 24px;
--html-font-size-xxl: 26px;
```

```css
--h1-color: var(--on-surface);
--h2-color: var(--on-surface);
--h3-color: var(--on-surface);
--h4-color: var(--on-surface);
--h5-color: var(--on-surface);
--h6-color: var(--on-surface);
--h1-font-family: "Arial";
--h2-font-family: "Verdana";
--h3-font-family: "Georgia";
--h4-font-family: "Courier New";
--h5-font-family: "Times New Roman";
--h6-font-family: "Tahoma";
--h1-font-size: 3.2rem;
--h2-font-size: 2.6rem;
--h3-font-size: 1.8rem;
--h4-font-size: 1.4rem;
--h5-font-size: 1.2rem;
--h6-font-size: 1.1rem;
```

```css
--body-color: var(--on-surface);
--body-font-family: "Helvetica";
--body-font-size: 1rem;
```

```css
--small-color: var(--on-surface);
--small-font-family: "Helvetica";
--small-font-size: 80%;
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


## Carousel

https://css.kumbia.app/contents/carousel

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


## Progress indicator

https://css.kumbia.app/contents/progress

```html
<progress></progress>
<progress value="25" max="100"></progress>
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


## Snackbar

https://css.kumbia.app/contents/snackbar

Show a brief message at the bottom of the page. Close it with the Close button, the Esc key, or a click outside.

Your changes have been saved.

Both buttons point to the snackbar with commandfor. Use show-popover to show it and hide-popover to close it.

```html
<button type="button"
        command="show-popover"
        commandfor="snackbar-1">Show notification</button>
<div id="snackbar-1" popover>
    <p>Your changes have been saved.</p>
    <button type="button"
            command="hide-popover"
            commandfor="snackbar-1">Close</button>
</div>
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


## Tabs

https://css.kumbia.app/contents/tabs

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

### Password field with an icon

Like the fields above, the label wraps the text, input and icon. The eye switches this read-only example between its masked and visible states without JavaScript.

```html
<label id="example-password-hidden" data-password-example>
	<span>Example password</span>
	<input type="password" value="KumbiaCSS" autocomplete="off" readonly placeholder>
	<a href="#example-password-visible" aria-label="Show example password">
		<img alt="" src="/img/icons/md/visibility.svg" width="18" height="18">
	</a>
</label>
<label id="example-password-visible" data-password-example>
	<span>Example password</span>
	<input type="text" value="KumbiaCSS" autocomplete="off" readonly placeholder>
	<a href="#example-password-hidden" aria-label="Hide example password">
		<img alt="" src="/img/icons/md/visibility_off.svg" width="18" height="18">
	</a>
</label>
```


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


## Inspiration

https://css.kumbia.app/contents/inspiration

### More references 👇
