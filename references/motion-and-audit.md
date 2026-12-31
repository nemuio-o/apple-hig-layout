# Motion Physics, Performance, and Pre-Delivery Audit

Use this reference to tune interactions and run the final quality gate before delivery.

## 1. Motion Specs

1. **Frequency**: Run `>= 100x/day` actions and keyboard shortcuts at `0ms`.
2. **Purpose**: Use motion to clarify spatial continuity or direct manipulation; drop decorative flourishes.
3. **Physics**: Use spring physics (`bounce: 0` for routine UI) or Apple deceleration (`cubic-bezier(0, 0, 0.5, 1)`). Start entrances at `scale >= 0.95`, keep `:active` press at `scale: 0.96–0.97`, and limit Mode B card hover lift to `0–2px`.
4. **Durations**: Press/toggle `100–160ms`, popovers `125–220ms`, sheets `200–350ms`, non-blocking stagger `30–60ms` (cap total `< 300ms`).

## 2. Compositor & Accessibility Implementation

- Animate compositor properties only: `transform` (or standalone CSS `scale` / `translate` so existing layout transforms stay intact) and `opacity`.
- Specify explicit animated properties (e.g., `transition: opacity 160ms ease, scale 120ms ease;`).
- Wrap hover rules inside `@media (hover: hover) and (pointer: fine)`.
- Trigger scroll reveals with `IntersectionObserver` rather than scroll-event layout polling.
- Respect `@media (prefers-reduced-motion: reduce)` by disabling non-essential transitions and motion.

## 3. Automated Validation First

Run the bundled script before manual review:

```bash
python3 scripts/audit_html.py path/to/file.html
```

It checks inline JS syntax (`node --check` when available), duplicate IDs, `<input type="range">`, pseudo-scrollbars, `transition: all`, stacked `flex: 1` column risks, CSS hex palette sprawl, missing `appearance: none` on inputs, un-replaced `outline: none`, missing `prefers-reduced-motion`, and `iframe.srcdoc` usage.

## 4. Manual Pre-Delivery Checklist (P0–P3)

### P0: Correctness & Accessibility
- [ ] **Contrast**: Body `>= 4.5:1`, large text/controls `>= 3.0:1` in Light and Dark (`#0071E3` / `#D70015` for white-text solid buttons).
- [ ] **Keyboard & Focus**: Semantic `<button type>`, `<a>`, `<nav>`, `<input>` with visible `:focus-visible` ring (`2px solid #0071E3`, `outline-offset: -3px` inside sticky/fixed nav bars).
- [ ] **Names & Destructive Safety**: `aria-label` on icon-only buttons, `<label for>` on inputs, confirmation or Undo for destructive actions.
- [ ] **Mobile (`375px`)**: `>= 44×44px` touch targets, `>= 16px` inputs, `env(safe-area-inset-*)`, `0` horizontal overflow, intact stacked form input heights.

### P1: Apple Layering & Optical Craft
- [ ] **Glass Budget**: Liquid Glass on `<= 2` floating functional regions only; content cards/rows/`sheet-body` stay opaque; zero glass-on-glass.
- [ ] **Controls & Alignment**: Components match `references/component-craft.md`; sibling columns and card pairs share top/bottom edges (`align-items: stretch`).
- [ ] **Fallbacks & Geometry**: Clean under `prefers-reduced-transparency`, `prefers-contrast`, and outside `@supports` in Light and Dark; concentric radii `R_inner = max(0, R_outer - P - B)`.

### P2: Resilience & Typography
- [ ] **4 States (Mode B & Interactive Widgets)**: Normal, empty (one clear action), loading skeleton, inline error.
- [ ] **Typography**: `min-width: 0` truncation, `tabular-nums`, `text-wrap: balance`, real `…`, `font-feature-settings: normal` on `SF Pro JP`.

### P3: Forms & Media
- [ ] **Forms & Media**: Appropriate `type` / `inputmode` / `autocomplete` / `name`, explicit `aspect-ratio` or `width`/`height` on media.

## 5. Audit Report Format

1. `[P0|P1|P2|P3] path/to/file:line - concrete defect and exact fix`
2. `Area | Before | After | Why` summary table.
