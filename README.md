<p align="center">
  <img src="social/readme-banner.png" alt="JSONBro. Format it. Picture it. Compare it." width="100%">
</p>

<h1 align="center">JSONBro brand</h1>

<p align="center">
  The logo, icons, colours and type behind JSONBro, ready to use.
</p>

<p align="center">
  <a href="#logo">Logo</a> ·
  <a href="#icon">Icon</a> ·
  <a href="#colour">Colour</a> ·
  <a href="#type">Type</a> ·
  <a href="#name-and-voice">Name and voice</a> ·
  <a href="#which-file-do-i-need">Files</a>
</p>

---

## Logo

A pair of braces wearing sunglasses: `{ }` for JSON, the shades for the bro. It is one
shape in one colour, so it works on any background and in a single ink.

<table>
  <tr>
    <td width="33%"><img src="guidelines/preview/horizontal-white.svg" alt="Horizontal on white" width="100%"></td>
    <td width="33%"><img src="guidelines/preview/horizontal-ink.svg" alt="Horizontal on ink" width="100%"></td>
    <td width="33%"><img src="guidelines/preview/horizontal-blue.svg" alt="Horizontal on blue" width="100%"></td>
  </tr>
  <tr>
    <td width="33%"><img src="guidelines/preview/stacked-white.svg" alt="Stacked on white" width="100%"></td>
    <td width="33%"><img src="guidelines/preview/stacked-ink.svg" alt="Stacked on ink" width="100%"></td>
    <td width="33%"><img src="guidelines/preview/stacked-blue.svg" alt="Stacked on blue" width="100%"></td>
  </tr>
  <tr>
    <td width="33%"><img src="guidelines/preview/mark-white.svg" alt="Mark on white" width="100%"></td>
    <td width="33%"><img src="guidelines/preview/mark-ink.svg" alt="Mark on ink" width="100%"></td>
    <td width="33%"><img src="guidelines/preview/mark-blue.svg" alt="Mark on blue" width="100%"></td>
  </tr>
</table>

| Version | On | Files |
|---|---|---|
| `color` | White or Mist | [horizontal](logo/horizontal/jsonbro-horizontal-color.svg), [stacked](logo/stacked/jsonbro-stacked-color.svg), [mark](logo/mark/jsonbro-mark-color.svg), [wordmark](logo/wordmark/jsonbro-wordmark-color.svg) |
| `white` | Ink, Blue or a dark photo | [horizontal](logo/horizontal/jsonbro-horizontal-white.svg), [stacked](logo/stacked/jsonbro-stacked-white.svg), [mark](logo/mark/jsonbro-mark-white.svg), [wordmark](logo/wordmark/jsonbro-wordmark-white.svg) |
| `black` | Single-ink printing | [horizontal](logo/horizontal/jsonbro-horizontal-black.svg), [stacked](logo/stacked/jsonbro-stacked-black.svg), [mark](logo/mark/jsonbro-mark-black.svg), [wordmark](logo/wordmark/jsonbro-wordmark-black.svg) |

### Clear space

Leave a quarter of the mark's height empty on every side.

<img src="guidelines/clear-space.png" alt="Clear space around the logo" width="640">

### Smallest sizes

The horizontal logo needs a height of 24 px and the mark 20 px. At 16 px use
[`jsonbro-mark-16px`](logo/mark/jsonbro-mark-16px-color.svg), which is redrawn on whole pixels.

### Leave it as it is

- Don't recolour, outline, tilt or stretch it.
- Don't add a glow, a shadow or a gradient.
- Don't take the shades off.
- Don't retype the name in another font.

## Icon

<table>
  <tr>
    <td align="center" valign="bottom"><img src="icon/png/jsonbro-icon-256.png" alt="Icon at 128 px" width="128"><br><sub>128 px</sub></td>
    <td align="center" valign="bottom"><img src="icon/png/jsonbro-icon-128.png" alt="Icon at 64 px" width="64"><br><sub>64 px</sub></td>
    <td align="center" valign="bottom"><img src="icon/png/jsonbro-icon-48.png" alt="Icon at 48 px" width="48"><br><sub>48 px</sub></td>
    <td align="center" valign="bottom"><img src="icon/png/jsonbro-icon-32.png" alt="Icon at 32 px" width="32"><br><sub>32 px</sub></td>
    <td align="center" valign="bottom"><img src="icon/png/jsonbro-icon-16.png" alt="Icon at 16 px" width="16"><br><sub>16 px</sub></td>
  </tr>
</table>

The [rounded icon](icon/jsonbro-icon.svg) is for the Marketplace and app listings. Where the
platform cuts its own corners, use the [square one](icon/jsonbro-icon-square.svg).

## Colour

| | Name | Hex | Use |
|---|---|---|---|
| <img src="guidelines/preview/color-blue.svg" alt="" width="80"> | **Blue** | `#1667F2` | Primary: the mark, the icon, links and actions |
| <img src="guidelines/preview/color-ink.svg" alt="" width="80"> | **Ink** | `#0A192F` | Wordmark and text on light, dark backgrounds |
| <img src="guidelines/preview/color-sky.svg" alt="" width="80"> | **Sky** | `#6BA5FF` | Blue for text and accents on Ink |
| <img src="guidelines/preview/color-white.svg" alt="" width="80"> | **White** | `#FFFFFF` | The mark on Blue or Ink, light backgrounds |
| <img src="guidelines/preview/color-mist.svg" alt="" width="80"> | **Mist** | `#F3F6FA` | Quiet light surface |
| <img src="guidelines/preview/color-slate.svg" alt="" width="80"> | **Slate** | `#4A5A70` | Secondary text on light |

The same values are in [`tokens/colors.css`](tokens/colors.css) and
[`tokens/colors.json`](tokens/colors.json).

<details>
<summary><strong>Which pairs are readable</strong></summary>

<br>

Contrast, against the 4.5:1 that WCAG AA asks of body text:

| Pair | Ratio | Body text |
|---|---|---|
| White on Ink | 17.60 | Yes |
| Sky on Ink | 7.08 | Yes |
| Slate on White | 7.03 | Yes |
| White on Blue, Blue on White | 4.93 | Yes |
| Blue on Mist | 4.55 | Yes |
| Blue on Ink | 3.57 | No, use Sky |
| Sky on White | 2.48 | No, use Blue |

</details>

## Type

| Font | For |
|---|---|
| [Archivo](https://fonts.google.com/specimen/Archivo) | Headings and text |
| [IBM Plex Mono](https://fonts.google.com/specimen/IBM+Plex+Mono) | Code, and the wordmark |

Both are free under the SIL Open Font License. The wordmark is already converted to
outlines, so the logo files need no font installed.

Inside the VS Code extension, keep the editor's own fonts and theme colours. The brand
belongs on the icon, the Marketplace page and the website, not on top of someone's theme.

## Name and voice

In text, write **JSONBro**: one word, capital JSON, capital B. Not "JSON Bro", "JsonBro" or
"JSONbro". Lowercase `jsonbro` is for the logo and for code, such as package names, commands
and setting keys.

The tagline is **Format it. Picture it. Compare it.**

The voice is direct, dry and useful, like the friend who fixes your JSON and doesn't make a
thing of it. Say what happened and what to do next. The name carries the joke, so the copy
doesn't have to.

## Which file do I need?

| Where | File |
|---|---|
| VS Code Marketplace icon | [`icon/png/jsonbro-icon-256.png`](icon/png/jsonbro-icon-256.png) |
| GitHub, X, Discord or npm avatar | [`social/avatar.png`](social/avatar.png), safe in a circle |
| README banner | [`social/readme-banner.png`](social/readme-banner.png), 2172 × 724 |
| GitHub social preview, link previews | [`social/social-card.png`](social/social-card.png), 1280 × 640 |
| `jsonbro-labs` organization profile | [`social/org-banner.png`](social/org-banner.png), 1600 × 440, copied into the `.github` repository |
| X header | [`social/x-header.png`](social/x-header.png), 1500 × 500 |
| Website favicon | [`favicon.svg`](icon/favicon.svg), [`favicon.ico`](icon/favicon.ico), [`apple-touch-icon.png`](icon/apple-touch-icon.png) |
| Website header, documents, slides | [`logo/horizontal/`](logo/horizontal) |
| Narrow or centred layouts | [`logo/stacked/`](logo/stacked) |

Use the SVG wherever it is accepted. The PNG logos have transparent backgrounds.

## Changing something

Every image is generated. Edit [`scripts/build.py`](scripts/build.py), never an exported file:

```sh
brew install resvg imagemagick
python3 scripts/build.py
```

To change any wording, outline it again first (macOS only). `labs.txt` and `org-tagline.txt`
work the same way, for the organization banner:

```sh
swift scripts/outline-text.swift path/to/IBMPlexMono-SemiBold.ttf 600 100 -50 "jsonbro" > source/wordmark.txt
swift scripts/outline-text.swift path/to/Archivo-Variable.ttf 500 100 -10 "Format it. Picture it. Compare it." > source/tagline.txt
```
