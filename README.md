# apple-hig-layout

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Agent Skills Spec](https://img.shields.io/badge/Agent%20Skills-Open%20Spec-2ea44f.svg)](https://agentskills.io/specification)

Agent Skill (`SKILL.md` + modular `references/` + `scripts/audit_html.py`) for designing, building, and auditing Apple-caliber websites (`apple.com/jp`, `apple.com/jp/newsroom`, `developer.apple.com`) and adaptive native/web apps grounded in Apple Human Interface Guidelines (2025-2026 Liquid Glass, 8 Design Principles, concentric radii, component-level optical/physical craft, and P0-P3 UI auditing).

## Installation

```bash
npx skills add nemuio-o/apple-hig-layout
```

Or copy this directory into your agent's skills folder:

- **Claude Code**: `.claude/skills/apple-hig-layout/`
- **OpenCode**: `.opencode/skills/apple-hig-layout/`
- **Gemini CLI / Cross-agent**: `.agents/skills/apple-hig-layout/`

## Files

- [`SKILL.md`](SKILL.md): Streamlined 3-mode router (Mode A Web Showcase, Mode B Native-Feel App, Mode C Editorial/Blog & Docs), pre-code plan, core principles, `Avoid → Do Instead → Why` table, Good/Bad CSS example, gotchas, and verification loop (`v2.4.0`)
- [`references/apple-web-anatomy.md`](references/apple-web-anatomy.md): Verified `apple.com` / `apple.com/jp` color tokens, 44px/52px frosted glass navigation, Japanese typography stack, hero/2-up/bento cadence, pill CTAs, and easing curves
- [`references/macos-app-anatomy.md`](references/macos-app-anatomy.md): macOS/iOS/iPadOS/watchOS/tvOS/visionOS Liquid Glass vs. standard materials, semantic colors, typography scales, split views, unified toolbars, and Size Classes
- [`references/component-craft.md`](references/component-craft.md): Optical hairlines (`0.5px` HiDPI), specular rims, sliding segmented controls, press-stretching switches, custom pointer-driven Liquid Glass sliders, overlay `NSScroller`, focus-bloom inputs, borderless header buttons, default monochrome+accent code blocks, and opt-in Xcode syntax palette (IDE/dev docs only)
- [`references/motion-and-audit.md`](references/motion-and-audit.md): Motion specs, compositor rules, automated `audit_html.py` check, P0-P3 checklist, and `file:line` / `Before | After | Why` review format
- [`scripts/audit_html.py`](scripts/audit_html.py): Deterministic static validator for standalone HTML files (`node --check`, duplicate IDs, hex palette count, native range/scrollbars, `transition: all`, `outline` suppression, `appearance: none`, stacked `flex: 1` risk, `prefers-reduced-motion`, `iframe[srcdoc]`)
- [`LICENSE`](LICENSE): MIT License

## Primary Sources

- [Human Interface Guidelines - Getting Started (JP)](https://developer.apple.com/jp/design/human-interface-guidelines/getting-started)
- [Design Principles - Apple HIG](https://developer.apple.com/design/human-interface-guidelines/design-principles)
- [Materials & Liquid Glass - Apple HIG](https://developer.apple.com/design/human-interface-guidelines/materials)
- [Layout - Apple HIG](https://developer.apple.com/design/human-interface-guidelines/layout)

---

## 日本語の概要

Apple Human Interface Guidelines（2025-2026年版の8つのデザイン原則・Liquid Glass・Layout・Typography・Color）および実際の `apple.com/jp`・macOS/iOS システムアプリの画面構造に基づき、Apple クオリティの Web サイトとアプリを設計・実装・監査するための Agent Skill（**v2.4.0**）です。

v2.4.0 では、重複していた禁止リストを整理して `SKILL.md` を軽量化（18,306→8,466字）し、Xcode 虹色パレットを IDE・開発者ドキュメント限定の opt-in として矛盾を解消、さらに決定論的チェック用の `scripts/audit_html.py` を同梱しています。
