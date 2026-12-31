# macOS, iOS, and Cross-Platform Native App Anatomy (HIG 2025-2026)

Use this reference for **Mode B (Apple Native-Feel App)**: macOS, iPadOS, iOS, watchOS, tvOS, visionOS, and web productivity, analytics, media, or AI chat apps inspired by Finder, System Settings, Notes, Safari, Music, and Messages.

## 1. Liquid Glass Budget vs. Standard Materials

1. **Glass Budget (`<= 2` floating regions per viewport)**: Limit Liquid Glass to at most 2 floating functional regions per screen (e.g., sidebar + bottom player bar, or top toolbar + active popover), plus transient controls during active drag. Never glassify sidebar + toolbar + inspector + drawer simultaneously.
2. **Content Layer (Opaque or Standard Materials)**: Document canvases, lists, tables, forms, cards, code blocks, and inner `sheet-body` containers holding settings/forms. **Never apply Liquid Glass here.**
3. **Opaque Fallbacks**: Provide opaque fallbacks (`0.94`) outside `@supports (backdrop-filter: blur(20px))` for **both** Light and Dark modes, switching to `0.72`/`0.74` + `saturate(180%) blur(20px)` inside `@supports`, and reverting to solid under `@media (prefers-reduced-transparency: reduce)`. For clear glass over bright media, add a `35%` dark scrim (`rgba(0, 0, 0, 0.35)`).

## 2. Semantic System Color Architecture and Domain Accents

| Semantic Token | Light Mode Value | Dark Mode Value | Role and WCAG Note |
| --- | --- | --- | --- |
| `--bg-base` | `#FFFFFF` | `#1C1C1E` (macOS) / `#000000` (iOS) | Primary content canvas |
| `--bg-secondary` | `#F5F5F7` (macOS) / `#F2F2F7` (iOS) | `#242426` / `#1C1C1E` | Grouped canvas, code well, inset section |
| `--bg-elevated` | `#FFFFFF` | `#2C2C2E` | Elevated cards, sheets, popovers in dark mode |
| `--label-primary` | `#1D1D1F` | `#F5F5F7` | Main text, primary icons |
| `--label-secondary` | `#6E6E73` | `#98989D` | Subtitles, metadata, timestamps |
| `--label-tertiary` | `#8E8E93` | `#636366` | Placeholders, inactive items |
| `--separator` | `rgba(60, 60, 67, 0.16)` | `rgba(84, 84, 88, 0.45)` | `0.5px`/`1px` hairline dividers only |
| `--fill-subtle` | `rgba(120, 120, 128, 0.12)` | `rgba(120, 120, 128, 0.24)` | Hover states, search fields, segmented track |
| `--accent-solid` | `#0071E3` (`4.70:1` w/ `#fff`) | `#0071E3` (w/ `#fff`) | Default primary buttons (WCAG AA) |
| `--accent-music` | `#D60017` (solid CTA) / `#FA233B` (tint/icon) | `#FA233B` (tint) / `#D60017` (solid CTA) | Apple Music / media domain accent |
| `--destructive-solid` | `#D70015` (`5.38:1` w/ `#fff`) | `#C10012` (`6.40:1` w/ `#fff`) | Solid destructive buttons (raw `#FF3B30` fails AA) |

For analytics charts and multi-category status indicators, use calibrated Apple System Colors (`#0071E3` Blue, `#34C759` Green, `#5856D6` Indigo, `#30B0C7` Teal, `#FF9500` Orange) rather than flat monochrome gray.

## 3. macOS vs. iOS Typography Scales and Responsive Bridge

Default responsive web apps to `16px` inputs / `44px` touch targets, stepping down to macOS `13px` / `30px` inside `@media (pointer: fine) and (min-width: 834px)`.

| Text Style | iOS / iPadOS | macOS Desktop App |
| --- | --- | --- |
| Large Title | `34px / 41px / 700` | `26px / 32px / 700` |
| Title 1 / 2 / 3 | `28 / 22 / 20px` (`600`) | `22 / 17 / 15px` (`600`) |
| Headline / Body | `17px / 22px` (`600` / `400`) | `13px / 16px` (`600` / `400`) |
| Callout / Subhead | `16px` / `15px` | `12px` / `11px` |
| Footnote / Caption | `13px` (`11px` floor) | `10px` (`10px` floor) |

## 4. Window Architecture, Surface Stepping, and Component Guardrails

- **Concentric Corner Math**: `R_inner = max(0, R_outer - padding - border)` (decouple if `padding > 24px`; capsule `980px` pills exempt).
- **2/3-Pane Split View**: Floating Sidebar (`200 - 260px`, max 2 hierarchy levels, never pin critical controls at bottom edge) + Opaque Content Canvas (`flex: 1; min-width: 0`) + Optional Opaque Right Inspector (`260 - 320px`, separated by a `0.5px` hairline rather than extra glass).
- **Unified Toolbar (`48 - 52px`)**: Leading (sidebar toggle, back/forward, title), Center (contextual/segmented tools, never mix symbols & text), Trailing (search, inspector, primary action). Reveal bottom hairline only when scrolled.
- **iOS Inset Grouped Lists & Modal Sheets**: On `#F2F2F7` light grouped canvas, white `#FFFFFF` list groups and summary cards have **zero outer border** (tonal contrast defines the card). Inside a modal sheet or popover, never wrap `sheet-body` or `popover-body` in a second redundant border.
- **AI / Messaging Streams**: Compact bubbles for short user/human turns only; long-form AI responses with prose/code/tables sit directly on the clean canvas (`transparent`, zero bubble wrapper).
- **Native Controls**: Follow `references/component-craft.md` strictly (custom pointer-driven Liquid Glass sliders, custom DOM overlay `NSScroller` scrollbars, press-stretching switches, sliding segmented controls, Xcode syntax highlighting).
- **Size Classes & Platform Targets**: Adapt by Size Classes (`compact`/`regular`), never device/orientation; `44 x 44pt` touch, `60 x 60pt` visionOS (`>= 60pt` spacing), `60pt`/`80pt` tvOS overscan, watchOS 11+ SDK.
