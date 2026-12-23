---
name: apple-hig-layout
description: Design and audit adaptive UI layouts following Apple Human Interface Guidelines (HIG). Use when building or reviewing iOS, iPadOS, macOS, watchOS, tvOS, or visionOS interfaces, configuring SwiftUI or UIKit Size Classes, safe areas, layout margins, readableContentGuide, Dynamic Type scaling, hit targets (44pt / 60pt), or Liquid Glass separation.
license: MIT
metadata:
  author: nemuio-o
  version: "1.0.0"
  source: "https://developer.apple.com/design/human-interface-guidelines/layout"
---

# apple-hig-layout

Apply Apple Human Interface Guidelines (HIG) layout, spacing, safe area, and multi-platform adaptation rules to UI design and implementation.

## When to Use

- Designing or reviewing screens for iOS, iPadOS, macOS, watchOS, tvOS, or visionOS
- Choosing between `compact` and `regular` Size Classes in SwiftUI or UIKit
- Setting safe area insets, layout margins, readable text widths, or background extensions
- Auditing touch/pointer target sizes, Dynamic Type resilience, or Liquid Glass control separation

## Core Principles

1. **Adapt by Size Classes, never by device or orientation**: iPad Split View, Slide Over, and iPhone Mirroring can produce any `compact` / `regular` combination. Branching on `UIDevice` idiom or portrait/landscape breaks multitasking.
2. **Preserve features across size classes**: Adjust layout density, presentation style (e.g., tab bar to sidebar), or overflow placement, but never remove functionality when a window shrinks.
3. **Rely on system layout guides, not hardcoded pixel grids**: HIG deliberately avoids mandating a fixed 8pt grid. Use system-defined safe areas, layout margins, and readable content guides so layouts stay valid across new hardware and bezel shapes.
4. **Separate controls from content (Liquid Glass)**: Let full-screen content extend behind sidebars, toolbars, and tab bars. Float controls above content with scroll edge effects rather than backing them with opaque bars.

## Size Classes Reference

| Platform | `horizontalSizeClass` | `verticalSizeClass` | Layout Notes |
| --- | --- | --- | --- |
| iOS / iPadOS | `compact` or `regular` | `compact` or `regular` | Changes dynamically with Split View, Slide Over, and window resizing |
| macOS | Window-dependent | Always `regular` | Avoid placing critical controls at the bottom edge (users drag windows below screen edge) |
| tvOS | Always `regular` | Always `regular` | Focus-driven navigation; account for focus magnification |
| watchOS | Always `compact` | Always `compact` | Scale controls/assets larger on 44-49mm watches instead of cramming more elements |
| visionOS | Window-dependent | Window-dependent | Resizable windows, volumes, and ornaments are standard; center content in ultra-wide windows |

## Exact Targets, Insets, and Typography Rules

| Rule | Platform | Value / Requirement | Reason |
| --- | --- | --- | --- |
| Minimum hit target | iOS, iPadOS, macOS, watchOS | `44 x 44 pt` | Prevents mistaps and meets Apple accessibility guidance |
| Minimum hit target | visionOS | `60 x 60 pt` | Accounts for eye-tracking + pinch precision |
| Button spacing | visionOS | `>= 60 pt` center-to-center (add `4 pt` padding if button `>= 60 pt`) | Prevents hover-effect collision in spatial UI |
| Overscan safe inset | tvOS | `60 pt` top/bottom, `80 pt` left/right | Protects primary content from TV overscan cropping |
| Default Dynamic Type | iOS / iPadOS | `Large` (e.g., Body `17pt / 22pt`, Caption 2 `11pt / 13pt`) | Layout must reflow cleanly from smallest to Accessibility XXL sizes |
| Default Dynamic Type | watchOS | `Large` (40/41/42mm), `XLarge` (44/45/46/49mm) | Automatically scales readability on larger watch cases |

## Implementation Patterns (SwiftUI & UIKit)

- **SwiftUI Size Classes**: Read `@Environment(\.horizontalSizeClass)` and `@Environment(\.verticalSizeClass)` (`UserInterfaceSizeClass`).
- **SwiftUI Safe Areas & Extensions**:
  - Use `.safeAreaInset(edge:alignment:spacing:content:)` (iOS 15+) for docked auxiliary controls instead of manual bottom padding.
  - Use `.backgroundExtensionEffect()` to mirror/blur backgrounds behind sidebars and toolbars without clipping key imagery.
  - On watchOS, apply `.scenePadding(.horizontal)` for bezel-safe text alignment and `.ignoresSafeArea(_:edges:)` only for full-bleed backgrounds.
- **UIKit Guides**:
  - Use `UIView.directionalLayoutMargins`, `layoutMarginsGuide`, and `safeAreaLayoutGuide` for RTL-safe insets.
  - Constrain long-form text to `readableContentGuide` instead of edge-to-edge margins.
  - Observe trait changes with `UITraitChangeObservable` and `UIUserInterfaceSizeClass`.
- **macOS Camera Housing**: Respect safe areas via `NSLayoutGuide` and `NSPrefersDisplaySafeAreaCompatibilityMode` so content never renders behind the notch.

## Verification Checklist

- [ ] No layout branches on device type (`isPhone`/`isPad`) or portrait/landscape orientation
- [ ] All interactive controls meet `44 x 44 pt` (`60 x 60 pt` on visionOS, `>= 60 pt` center spacing)
- [ ] Primary content respects `safeAreaLayoutGuide` / `.safeAreaInset` (and `60pt`/`80pt` insets on tvOS)
- [ ] Long-form text uses `readableContentGuide` or equivalent max-measure constraint
- [ ] Layout tested at minimum/maximum Size Classes and largest Accessibility Dynamic Type sizes without clipping

## Gotchas

- **Do not assign Primary button role to destructive actions**: Pressing Return on hardware keyboards triggers the primary button and causes accidental data loss.
- **Do not use min/max window sizes on visionOS to disable resizing**: Min/max bounds exist only to prevent overlap and preserve usability.
- **watchOS SDK letterboxing**: Apps built against watchOS 10 SDK or earlier render letterboxed and risk corner-radius clipping on Apple Watch Series 10/11 (42/46mm). Build with watchOS 11 SDK or newer.
- **Assuming horizontal iPhone means compact height everywhere**: Resized iPad windows can hit `regular` width with `compact` height; always test height independently.

## Primary Sources

- [Layout - Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/layout)
- [Buttons - Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/buttons)
- [Typography - Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/typography)
- [Supporting multiple watch sizes - Apple Developer Documentation](https://developer.apple.com/documentation/watchos-apps/supporting-multiple-watch-sizes)
