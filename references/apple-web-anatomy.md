# Apple Web Showcase Visual Anatomy (`apple.com` / `apple.com/jp`)

Use this reference for **Mode A (Apple Web Showcase)**: product pages, launch microsites, marketing pages, and studio-grade portfolios.

## 1. Verified Color Tokens (Light and Dark Bands)

Apple marketing pages are **art-directed per section**: light bands (`#FFFFFF` / `#F5F5F7`) alternate with pure black (`#000000`) or obsidian (`#161617`) hero/product bands so studio photography pops. Do not wash marketing sections with tinted gradients.

```css
:root {
  /* Light Surfaces */
  --apple-canvas: #ffffff;
  --apple-surface-tile: #f5f5f7;
  --apple-surface-raised: #fafafc;

  /* Light Ink */
  --apple-ink-primary: #1d1d1f;        /* 16.8:1 on #fff - never pure #000 for text */
  --apple-ink-secondary: #6e6e73;      /* 5.0:1 on #fff */
  --apple-ink-muted: rgba(0, 0, 0, 0.72);
  --apple-hairline: rgba(210, 210, 215, 0.64);

  /* Actions (Single Accent) */
  --apple-action-blue: #0071e3;        /* Primary pill fill, focus ring (4.70:1 w/ white) */
  --apple-action-blue-hover: #0077ed;
  --apple-link-light: #0066cc;         /* Text chevron links & outlined pill on light */
  --apple-link-dark: #2997ff;          /* Text chevron links & outlined pill on dark */

  /* Dark Surfaces & Ink */
  --apple-dark-black: #000000;         /* Dark hero & promo tiles */
  --apple-dark-surface: #161617;       /* Dark secondary bands & dark nav base */
  --apple-dark-ink-primary: #f5f5f7;   /* Never pure #fff for long text on black */
  --apple-dark-ink-secondary: #a1a1a6;
}
```

## 2. Global Navigation and Sticky Local Sub-Nav

Apple uses classic `backdrop-filter` frosted glass on web chrome, always paired with a high-opacity fallback outside `@supports`.

### Global Nav (`44px`)

- Height: `44px`, centered inside `max-width: 980px` (or `1024px`).
- Typography: `12px`, `font-weight: 400`, `line-height: 1`, `color: rgba(0, 0, 0, 0.8)` (light) or `rgba(255, 255, 255, 0.8)` (dark).
- No bottom border and no drop shadow.
- Collapses to brand mark + search + utility + menu toggle below `834px`.

### Sticky Local Product Sub-Nav (`52px`)

- `position: sticky; top: 0; height: 52px; z-index: 40;`
- Product title (`21px` / `font-weight: 600`) on the leading edge; concise section links (`12px`) and a compact pill CTA (`12px`, `border-radius: 980px`, `#0071E3`) on the trailing edge.
- `1px solid rgba(0, 0, 0, 0.16)` (light) or `rgba(255, 255, 255, 0.24)` (dark) bottom hairline.
- **Alternating Light/Dark Bands**: Keep `.local-nav` on a single fixed theme (e.g., dark on a dark-hero product page) OR switch cleanly between light/dark classes via `IntersectionObserver` on section boundaries so legibility never flickers.
- **Mobile Hit-Area Expansion**: Keep the compact `28px` visual pill inside the `52px` bar, and expand its touch hit area to `>= 44px` on touch devices via a transparent `::after { content: ""; position: absolute; inset: -8px -4px; }`.

```css
.apple-glass-nav {
  background-color: rgba(250, 250, 252, 0.92);
}

@supports (backdrop-filter: blur(20px)) {
  .apple-glass-nav {
    background-color: rgba(250, 250, 252, 0.8);
    backdrop-filter: saturate(180%) blur(20px);
    -webkit-backdrop-filter: saturate(180%) blur(20px);
  }
}

.apple-glass-nav--dark {
  background-color: rgba(22, 22, 23, 0.88);
}

@supports (backdrop-filter: blur(20px)) {
  .apple-glass-nav--dark {
    background-color: rgba(22, 22, 23, 0.8);
    backdrop-filter: saturate(180%) blur(20px);
    -webkit-backdrop-filter: saturate(180%) blur(20px);
  }
}
```

## 3. Typography Scale and Japanese Rendering (`apple.com/jp`)

Use system-first stacks so Apple devices resolve native SF Pro and Hiragino without violating Apple's font license (do not self-host SF Pro WOFF2 on public third-party sites):

```css
:root {
  --font-apple-text: -apple-system, BlinkMacSystemFont, "SF Pro JP", "SF Pro Text",
    "Hiragino Kaku Gothic Pro", "Hiragino Sans", "Inter", "Yu Gothic", sans-serif;
  --font-apple-display: -apple-system, BlinkMacSystemFont, "SF Pro JP", "SF Pro Display",
    "Hiragino Kaku Gothic Pro", "Hiragino Sans", "Inter", "Yu Gothic", sans-serif;
}
```

- Keep `font-feature-settings: normal` on Japanese copy when `SF Pro JP` / `Hiragino` is used; do not blindly apply `palt` to body paragraphs.
- Never apply synthetic italics (`font-style: italic`) to Japanese text.
- Use `text-wrap: balance` on multi-line display headings and `font-variant-numeric: tabular-nums` on prices and specs.

| Role | Desktop Size | Weight | Line-Height | Letter-Spacing | Usage |
| --- | --- | --- | --- | --- | --- |
| Hero Display (`h1`) | `56px` - `80px` | `600` | `1.05` - `1.08` | `-0.015em` (EN) / `normal` (JP) | Product page hero title |
| Full-Tile Headline | `48px` - `56px` | `600` | `1.07` - `1.08` | `-0.005em` | Full-bleed showcase section |
| Half-Tile / Section (`h2`/`h3`) | `32px` - `40px` | `600` | `1.10` - `1.125` | `0` | 2-up promo tiles, bento headlines |
| Subhead / Callout | `21px` - `28px` | `400` - `500` | `1.14` - `1.24` | `+0.007em` - `+0.011em` | Subtitle under hero headline |
| Body Copy | `17px` | `400` | `1.47` (`25px`) | `-0.022em` (EN) / `normal` (JP) | Paragraphs, specs, primary pill labels |
| Caption / Small Pill | `14px` | `400` / `600` | `1.42` - `1.47` | `-0.016em` (EN) / `normal` (JP) | Pricing notes, half-tile pill CTAs |
| Nav / Footnote | `12px` | `400` | `1.0` (nav) / `1.42` (footer) | `normal` | Global nav, footer directory, footnotes |

## 4. Spatial Rhythm, Tiles, and Bento Grids

- **Content Containers**: Hero max-width `1680px`, standard showcase container `1260px`, inner text column `980px` (`22px` horizontal gutter), body copy measure capped at `600px`.
- **Breakpoints**: Large `>= 1024px` (or `1068px`), Medium `834px - 1023px`, Small `<= 833px`.
- **Spacing Scale**: `4, 6, 8, 12, 17, 22, 32, 44, 54, 88px`. Product storytelling sections use `80px - 150px` vertical padding.
- **Full-Bleed Hero Tile**: `~692px` tall on desktop, square corners (`0px`), centered copy starting `54px` from top (`headline` -> `6px` -> `subhead` -> `17px` -> `CTA row`), clean product visual anchored in lower half. Separated from adjacent tiles by a `12px` `#FFFFFF` seam, zero borders, zero shadows.
- **2-Column Promo Grid**: Two `~580px`-tall square tiles per row, `12px` outer margin and `12px` gap; drops outer margin to `0` and stacks to 1 column below `834px`.
- **Bento Feature Cards (Product Pages)**: Rounded corners (`24px - 28px`), `#F5F5F7` (light) or `#161617` / `#1D1D1F` (dark) solid fill, generous internal padding (`32px - 44px`), tonal separation instead of drop shadows, and at most one focal visual or typographic stat per card.
- **Horizontal Media Gallery**: Large feature cards (`12px - 20px` gap) with adjacent card peeking at the viewport edge; only floating media thumbnails carry a soft shadow (`3px 5px 30px rgba(0, 0, 0, 0.22)`).

## 5. Buttons, Interactive Sliders, and Focus Rings

- **Primary Pill CTA**: `background: #0071E3; color: #FFFFFF; border-radius: 980px; font-weight: 400;`. Full tile: `44px` tall, `17px` text, `padding: 8px 22px`. Half tile: `36px` tall, `14px` text, `padding: 7px 16px`. Hover: `#0077ED`.
- **Secondary Outlined Pill**: `background: transparent; border: 1px solid #0066CC; color: #0066CC; border-radius: 980px;` (on dark bands: `#2997FF`). Spaced `14px - 17px` from the primary pill.
- **Tertiary Text Link**: Bare `#0066CC` (light) or `#2997FF` (dark) link followed by a crisp chevron (`>`), underline on hover only.
- **Interactive Range Sliders & Scrollbars**: Never leave `<input type="range">` or page scrollbars at browser defaults; use `appearance: none` with a `4px-6px` pill track, active-fill gradient, and a crisp `20px` white circular thumb (`box-shadow: 0 1px 4px rgba(0, 0, 0, 0.22)`).
- **Focus Ring**: `outline: 2px solid #0071E3; outline-offset: 3px;` on `:focus-visible`.

## 6. Web Motion Curves and Progressive Enhancement

Use Apple's verified easing curves instead of generic `ease`:

- Workhorse UI transition: `cubic-bezier(0.4, 0, 0.6, 1)`
- Nav / flyout reveal: `cubic-bezier(0.25, 0.1, 0.3, 1)`
- Deceleration / iOS settle: `cubic-bezier(0, 0, 0.5, 1)`
- Section entrance reveal: `cubic-bezier(0.33, 1, 0.68, 1)`

Keep non-user-triggered scroll reveals to key story moments, never fade-and-slide every single card identically, and degrade sticky scroll sequences to crisp static frames under `prefers-reduced-motion: reduce` and on low-power mobile screens.
