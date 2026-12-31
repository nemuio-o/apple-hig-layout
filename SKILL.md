---
name: apple-hig-layout
description: Designs, builds, and audits restrained, Apple-caliber websites, editorial docs, and native-feeling macOS/iOS/iPadOS web apps grounded in Apple HIG (Liquid Glass and the 8 Design Principles) and apple.com/jp anatomy. Use when creating, redesigning, polishing, or reviewing product pages, landing pages, blogs, developer docs, portfolios, dashboards, or minimal UIs—including implicit requests to remove AI-generated color/layout slop, align multi-column cards, refine Japanese typography, or build Liquid Glass navigation and tactile controls. Skip for loud promotional banners, game HUDs, or backend-only tasks.
license: MIT
metadata:
  author: nemuio-o
  version: "2.4.1"
  source: "https://developer.apple.com/jp/design/human-interface-guidelines/getting-started"
---
# apple-hig-layout

Build websites and apps with the restraint, optical precision, and spatial clarity of Apple's web properties (`apple.com/jp`, `apple.com/jp/newsroom`, `developer.apple.com`) and native system apps (Finder, System Settings, Notes, Safari, Music).

## 1. Choose Surface Mode & Load References

Classify the target screen before coding and load only the references needed:

| Mode | Use For | Defaults (`VARIANCE / MOTION / DENSITY`) | Load Reference |
| --- | --- | --- | --- |
| **Mode A: Web Showcase** (`Persuade`) | Product pages, landing pages, store configurators, portfolios | `5 / 5 / 3` (`24-96px` rhythm, 1 reveal) | `references/apple-web-anatomy.md` |
| **Mode B: Native-Feel App** (`Operate`) | macOS/iOS/iPadOS apps, dashboards, media players, AI chat, settings | `2 / 3 / 7` (`8-32px` rhythm, `0ms` frequent actions) | `references/macos-app-anatomy.md` |
| **Mode C: Editorial & Docs** (`Read`) | Newsroom indexes, blogs, API docs, knowledge bases | `3 / 2 / 5` (`680px` measure, `1.7-1.8` JP leading) | `references/apple-web-anatomy.md` |

- Load `references/component-craft.md` only when styling controls (hairlines, segmented controls, switches, sliders, overlay scrollbars, inputs, buttons, code blocks).
- Load `references/motion-and-audit.md` only when tuning animations or running the P0–P3 review.
- Skip `references/` files that don't apply to the current task.

## 2. Pre-Code Plan (Brief, Before Writing Code)

Write a 5-line design plan before writing HTML/CSS/JS:

1. **Mode & Breakpoints**: Mode A/B/C, `375px` / `834px` / `1280px+`, Light/Dark strategy (`[data-theme]`).
2. **Tokens & Surface Stepping**: Neutral canvas, secondary surface, elevated surface, primary/secondary ink, hairline, and **one primary accent** (`#0071E3` light / `#2997FF` dark; `#FA233B` for music/media; `#D70015` / `#C10012` destructive only). Step adjacent surfaces tonally so nested elements never share the same background token.
3. **Glass Budget (`<= 2` regions)**: Name the 1–2 floating functional regions using Liquid Glass (e.g., sticky nav, floating sidebar, bottom bar, active popover). Keep every content surface opaque.
4. **Typography**: System stack (`-apple-system, BlinkMacSystemFont, "SF Pro JP", "SF Pro Text", "Hiragino Sans", "Inter", sans-serif`), `SF Pro Display` at `>= 20px`, `tabular-nums` for numbers, `17px` web/iOS body (`13px` macOS desktop, `16px+` mobile inputs).
5. **Layout Variety**: On multi-section or multi-page sites, vary geometry (asymmetric splits, `1.3fr : 0.7fr` pairs, dark statement bands, hairline index lists, 2-column spec sheets) while staying on Apple's neutral + single-accent palette.

## 3. Core Design Principles (Why → How)

- **Restraint & Liquid Glass Layering**: Functional chrome recedes so content leads. Apply `backdrop-filter: saturate(180%) blur(20px)` (with opaque `.92`/`.88` fallbacks outside `@supports`) only to floating chrome (`<= 2` regions, no glass-on-glass). Put a `35%` dark scrim over bright photography under clear glass so contrast stays `>= 4.5:1`.
- **Tonal Separation Over Borders**: When a `#FFFFFF` card sits on `#F5F5F7` or `#F2F2F7`, tone alone defines the edge—omit outer borders in Light mode. Use `0.5px` HiDPI hairlines only where adjacent surfaces share a tone or in Dark mode elevation (`#000000` / `#161617` base → `#1C1C1E` / `#2C2C2E` raised).
- **Concentric Geometry & Edge Alignment**: Compute nested radii as `R_inner = max(0, R_outer - padding - border)` (decouple if `padding > 24px`; `980px` pills exempt). On side-by-side columns and `1.3fr : 0.7fr` pairs, use `align-items: stretch` with shared desktop media heights (reverting to `aspect-ratio` on mobile) so top and bottom edges align.
- **Japanese Typography**: Keep `font-feature-settings: normal` when `SF Pro JP` is active (avoid global `palt` and synthetic italics). Use `line-height: 1.7–1.8` in editorial prose (`max-width: 680px`) and `1.45–1.47` in marketing copy.
- **Direct, Calm Motion**: Keep high-frequency actions at `0ms` and feedback at `100–200ms`. Animate compositor properties only (`transform` / standalone `scale` & `translate`, `opacity`), starting entrances at `scale >= 0.95` and honoring `prefers-reduced-motion`.
- **One Primary CTA & Honest Controls**: Use pill buttons (`980px`) with concise verb-first labels (`保存`, `購入`). Reserve interactive controls for real user tasks; avoid decorative demo sliders under hero imagery.

## 4. Common Pitfalls: Do This Instead

| Avoid | Do Instead | Why |
| --- | --- | --- |
| Multi-hue SaaS accents (`#5856d6` + `#30b0c7` + `#34c759` + neon) | Single primary accent + monochrome opacity steps for secondary chart series | Keeps 85–90% of chrome neutral and prevents "AI-generated" color noise |
| Swapping to beige/terracotta/serif to avoid monotony | Vary layout geometry while keeping `#FFFFFF` / `#F5F5F7` / `#000000` + `#0071E3` | Preserves Apple visual identity across multi-page sites |
| `<input type="range">` or `::-webkit-scrollbar-thumb` | Custom pointer-driven DOM slider & overlay `NSScroller` (`references/component-craft.md`) | Native widgets block transient Liquid Glass morphing and occupy fixed space |
| `flex: 1` on inputs inside mobile `flex-direction: column` | `flex: none; width: 100%; height: 48px; min-height: 48px; appearance: none;` | `flex-basis: 0%` collapses stacked inputs vertically and iOS adds default chrome |
| Mutating `el.style.transform` on positioned thumbs/switches | Animate standalone CSS `scale` and `translate` properties | Preserves existing CSS `translate(-50%, -50%)` layout positioning |
| Rebuilding a working page from scratch during polish | Edit only the targeted CSS/JS/sections; preserve SVGs, copy, and structure | Prevents regressions and keeps existing craft intact |

### Quick Good vs. Bad Example (Stacked Newsletter Form)

```css
/* Bad: collapses vertically on mobile when parent switches to flex-direction: column */
.form-row { display: flex; gap: 12px; }
.form-row input { flex: 1; height: 48px; border-radius: 980px; }

/* Good: stays 48px tall on mobile, matches button radius, strips iOS default chrome */
.form-row { display: flex; gap: 12px; }
.form-row input {
  flex: 1 1 auto; min-width: 0; height: 48px; border-radius: 980px;
  -webkit-appearance: none; appearance: none;
}
@media (max-width: 640px) {
  .form-row { flex-direction: column; }
  .form-row input, .form-row button { flex: none; width: 100%; height: 48px; min-height: 48px; }
}
```

## 5. Gotchas (From Real Failure Modes)

- **Don't self-host SF Pro WOFF2** on public sites (Apple's license restricts third-party web hosting); use the system font stack.
- **Avoid SVG `feDisplacementMap` refraction** (poor cross-browser parity and frame drops); use `saturate(180%) blur(20px)`, a subtle top specular inset, and a `0.5px` translucent hairline.
- **Prevent sticky nav focus-ring clipping**: Apply `outline-offset: -3px` on links inside sticky/fixed nav bars so `:focus-visible` outlines never clip at the viewport edge.
- **Don't fight manual `[data-theme]` toggles**: Avoid `!important` `@media (prefers-color-scheme: dark)` rules that override explicit light/dark toggles.
- **Test standalone HTML directly**: Nested `iframe.srcdoc` previews can block clicks or scripts; always verify interactive behavior on the standalone HTML file.

## 6. Verification Loop (Run → Fix → Repeat)

1. Run the bundled deterministic validator on every created or edited HTML file:
   ```bash
   python3 scripts/audit_html.py path/to/file.html
   ```
   Fix all `[ERROR]` findings and inspect `[WARN]` items before proceeding.
2. Verify **3 viewports** (`375px` with `0` horizontal overflow and intact stacked inputs, `834px`, `1280px+`), **Light/Dark modes**, and **accessibility states** (`prefers-reduced-motion`, `prefers-reduced-transparency`, keyboard tab order, `aria-label`).
3. For Mode B apps or interactive widgets, verify all **4 states**: normal, empty (one clear action), loading skeleton, inline error.
4. When auditing existing code, report findings as `[P0|P1|P2|P3] path/to/file:line - issue & fix` followed by an `Area | Before | After | Why` table.
