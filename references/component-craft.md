# Apple Component Craft

Implementation specs for optical hairlines, surface stepping, and physical controls. Pair with `SKILL.md` for global rules (glass budget, accent restraint, mobile form safety).

## 1. Optical Hairlines, Specular Rims, and Contact Shadows

Controls read as machined surfaces through three subtle layers rather than opaque `1px solid #ccc` borders:

- **Optical Hairline**: Low-opacity rgba (`rgba(0, 0, 0, 0.08–0.12)` light; `rgba(255, 255, 255, 0.10–0.14)` dark). Drop structural dividers and rings to `0.5px` under `@media (min-resolution: 2dppx)`.
- **Border Restraint on Tonal Contrast**: Omit outer borders on `#FFFFFF` cards sitting on `#F5F5F7` / `#F2F2F7` in Light mode.
- **Top Specular Rim**: `inset 0 0.5px 0 rgba(255, 255, 255, 0.65)` (light) / `rgba(255, 255, 255, 0.16)` (dark) on raised controls and floating glass shells.
- **Two-Layer Contact Shadow**:
  - Raised control / thumb: `0 1px 2px rgba(0, 0, 0, 0.12), 0 0.5px 1px rgba(0, 0, 0, 0.08)`
  - Floating popover / menu: `0 10px 30px rgba(0, 0, 0, 0.14), 0 1px 3px rgba(0, 0, 0, 0.08)`

## 2. Segmented Control (`NSSegmentedControl` / `UISegmentedControl`)

A single physical indicator glides inside a recessed trough:

- **Track**: `background: rgba(120, 120, 128, 0.12)` (light) / `0.24` (dark), `box-shadow: inset 0 0.5px 1px rgba(0, 0, 0, 0.06)`, `border-radius: 9px`, `padding: 2px`.
- **Sliding Thumb**: Single absolutely positioned pill (`border-radius: 7px`, `#FFFFFF` light / `#636366` dark, `0.5px` border + contact shadow) moved via `translateX(...)` over `220ms cubic-bezier(0.22, 1, 0.36, 1)`.
- **Auto-Hiding Dividers**: `1px` (`0.5px` on 2x) vertical hairlines (`height: 52%`, `rgba(60, 60, 67, 0.18)`) between unselected segments; fade to `opacity: 0` (`120ms`) next to the active segment.

## 3. Toggle Switch (`UISwitch` / `NSSwitch`)

- **Geometry (`2px` inset all around)**: macOS `38×22px` track / `18×18px` thumb; iOS/touch `51×31px` track / `27×27px` thumb (`border-radius: 980px`).
- **Track Color**: Off `rgba(120, 120, 128, 0.18)` (light) / `0.34` (dark) with `inset 0 0.5px 1.5px rgba(0, 0, 0, 0.10)`. On `#34C759` or domain accent (`200ms cubic-bezier(0.22, 1, 0.36, 1)`).
- **Press Stretch**: On `.is-pressed` / `:active`, widen thumb by `+4px` (desktop `18→22px`, mobile `27→33px`), anchoring the outer edge when checked.

## 4. Custom Pointer-Driven Slider (`UISlider` / `NSSlider`)

Use a custom DOM control (`role="slider"`, `tabindex="0"`, `aria-valuemin/max/now`, `setPointerCapture`, Arrow keys) so the thumb can morph into transient Liquid Glass while dragging.

- **Track**: `4px` tall, `border-radius: 980px`, recessed trough `rgba(120, 120, 128, 0.20)` with leading fill in `--accent-solid`.
- **Thumb at Rest**: `26×18px` capsule (`20px` circle on compact scrubbers), opaque `#FFFFFF`, `0.5px solid rgba(0, 0, 0, 0.08)`, shadow `0 1px 4px rgba(0, 0, 0, 0.18), 0 0.5px 1px rgba(0, 0, 0, 0.10)`.
- **Thumb While Dragging (`.is-dragging`)**: Add standalone `scale: 1.24 1.12;` (keeping `transform: translate(-50%, -50%)` intact), `background: rgba(255, 255, 255, 0.44)` (light) / `0.26` (dark), `backdrop-filter: blur(6px) saturate(180%)`, specular rim `inset 0 0.5px 0 rgba(255, 255, 255, 0.90)`. Spring back over `160ms cubic-bezier(0.22, 1, 0.36, 1)`.
- **Optional Detent Ticks**: `2×8px` marks (`rgba(120, 120, 128, 0.34)`) with magnetic snapping for stepped values.

## 5. Custom Overlay Scrollbar (`NSScroller` Behavior)

Hide native scrollbars (`scrollbar-width: none; -ms-overflow-style: none;` and `::-webkit-scrollbar { display: none; }`) and render an overlay `.scroller-track` (`right: 2px; width: 12px;`) containing `.scroller-thumb` (`width: 5px; border-radius: 980px; opacity: 0;`).

- Sync thumb position to `scrollTop` via `translateY(...)` with pointer drag support.
- Fade in to `opacity: 1` on `scroll` or `.scroller-track:hover`, widen `5px→8px` on hover/drag, fade out after `700ms` idle.

## 6. Text Inputs and Search Fields (`NSSearchField` / `UITextField`)

- **Rest State**: `rgba(120, 120, 128, 0.09)` (light) / `0.22` (dark), `0.5px solid rgba(0, 0, 0, 0.08)` (light) / `rgba(255, 255, 255, 0.10)` (dark), `inset 0 0.5px 1px rgba(0, 0, 0, 0.06)`, `border-radius: 8px` (or `980px` pill).
- **Focus Bloom (`140ms cubic-bezier(0, 0, 0.5, 1)`)**: `background: var(--bg-base)`, `border-color: rgba(0, 113, 227, 0.78)`, `box-shadow: 0 0 0 3.5px rgba(0, 113, 227, 0.28)` (dark: `rgba(10, 132, 255, 0.38)`).
- Always include `-webkit-appearance: none; appearance: none;` and match stacked mobile height (`>= 44–48px`) and radius with adjacent CTA buttons.

## 7. Buttons (`NSButton`, Borderless Header Actions, Pill CTAs)

- **Header / Code-Header Utility Buttons**: Transparent, zero border at rest. Under `@media (hover: hover)`: `rgba(120, 120, 128, 0.12)` wash (`border-radius: 7px`); `:active`: `rgba(120, 120, 128, 0.20)` + `scale: 0.95` (`100ms`).
- **Secondary / Push Button**: `#FFFFFF` (light) / `rgba(255, 255, 255, 0.10)` (dark), `0.5px` border, top specular `inset 0 0.5px 0 rgba(255, 255, 255, 0.70)`, shadow `0 0.5px 1px rgba(0, 0, 0, 0.08)`.
- **Primary Button**: Solid `#0071E3` (`4.70:1` with `#FFFFFF`), `inset 0 0.5px 0 rgba(255, 255, 255, 0.26)`; hover `#0077ED`; `:active` `#0062C4` + `scale: 0.97` (`110ms`).

## 8. Inset Hairline Lists and Sidebar Selection

- **Grouped Lists**: Indent `0.5px` hairline dividers (`left: 44–52px`, aligned to label edge) on rows with leading icons. Zero outer border on white cards resting on `#F2F2F7`.
- **Sidebar Rows**: Inset `6–8px` horizontally (`border-radius: 7px`), zero border, `0ms` selection highlight on keyboard navigation.

## 9. Rich-Content Streams and Code Syntax Highlighting

- **AI / Multi-Paragraph Replies**: Keep short 1–3 line human prompts in bubbles; place long-form AI replies (prose, lists, tables, code) directly on the open canvas (`transparent`, zero outer bubble) so embedded code cards sit at 1 elevation level.
- **Default Code Styling (Product / Editorial Sites)**: To stay aligned with Apple's restrained monochrome + single-accent palette, highlight code blocks using neutral ink steps (`--ink-primary`, `--ink-secondary`, `--ink-muted`) plus the single view accent (`#0071E3` / `#2997FF`) for keywords or key identifiers.
- **Xcode Syntax Palette (Opt-In: IDE / Developer Docs Only)**: Use the fuller Xcode palette only when building a dedicated code editor, API reference, or developer tool where semantic token scanning is the primary task:
  - Light (`#F5F5F7` well on `#FFFFFF`): Keyword `#9B2393`, Property `#326D74`, String `#C41A16`, Number `#1C00CF`, Comment `#5D6C79`, Type `#0B4F79`.
  - Dark (`#1C1C1E` well on `#000000`/`#161617`): Keyword `#FC5FA3`, Property `#67B7A4`, String `#FC6A5D`, Number `#D0BF69`, Comment `#6C7986`, Type `#5DD8FF`.
