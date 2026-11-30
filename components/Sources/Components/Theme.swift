@_exported import Icons
@_exported import Sounds
@_exported import Vectors
import CoreText
import Foundation
import SwiftUI
#if canImport(UIKit)
import UIKit
#elseif canImport(AppKit)
import AppKit
#endif

// MARK: - Colors

extension DSColorToken {
    /// The role as a SwiftUI color that follows the light or dark appearance.
    public var color: Color {
        #if os(watchOS)
        return Color(rgba: dark)
        #elseif canImport(UIKit)
        let light = UIColor(rgba: light), dark = UIColor(rgba: dark)
        return Color(UIColor { $0.userInterfaceStyle == .dark ? dark : light })
        #elseif canImport(AppKit)
        let light = NSColor(rgba: light), dark = NSColor(rgba: dark)
        return Color(NSColor(name: nil) { appearance in
            appearance.bestMatch(from: [.darkAqua, .aqua]) == .darkAqua ? dark : light
        })
        #endif
    }

    /// The value for one appearance.
    public func color(for scheme: ColorScheme) -> Color {
        Color(rgba: scheme == .dark ? dark : light)
    }
}

private func channels(_ rgba: UInt32) -> (Double, Double, Double, Double) {
    (Double((rgba >> 24) & 0xFF) / 255, Double((rgba >> 16) & 0xFF) / 255, Double((rgba >> 8) & 0xFF) / 255, Double(rgba & 0xFF) / 255)
}

extension Color {
    init(rgba: UInt32) {
        let (r, g, b, a) = channels(rgba)
        self.init(.sRGB, red: r, green: g, blue: b, opacity: a)
    }
}

#if canImport(UIKit)
extension UIColor {
    convenience init(rgba: UInt32) {
        let (r, g, b, a) = channels(rgba)
        self.init(red: r, green: g, blue: b, alpha: a)
    }
}
#elseif canImport(AppKit)
extension NSColor {
    convenience init(rgba: UInt32) {
        let (r, g, b, a) = channels(rgba)
        self.init(srgbRed: r, green: g, blue: b, alpha: a)
    }
}
#endif

/// The design system's color roles. Use only these; never a raw color.
public enum DSColor {
    public static var canvas: Color { DSColorTokens.canvas.color }
    public static var ink: Color { DSColorTokens.ink.color }
    public static var muted: Color { DSColorTokens.muted.color }
    public static var faint: Color { DSColorTokens.faint.color }
    public static var rule: Color { DSColorTokens.rule.color }
    public static var surface: Color { DSColorTokens.surface.color }
    /// The edge of a card.
    public static var edge: Color { DSColorTokens.edge.color }
    public static var accent: Color { DSColorTokens.accent.color }
    public static var accentText: Color { DSColorTokens.accentText.color }
    /// The primary button's fill.
    public static var action: Color { DSColorTokens.action.color }
    /// Words and icons on the primary button.
    public static var onAction: Color { DSColorTokens.onAction.color }
    /// A fixed bar, translucent over what scrolls under it.
    public static var material: Color { DSColorTokens.material.color }
    /// Menus, popovers and dialogs.
    public static var elevated: Color { DSColorTokens.elevated.color }
    public static var success: Color { DSColorTokens.success.color }
    public static var warning: Color { DSColorTokens.warning.color }
    public static var error: Color { DSColorTokens.error.color }
    public static var info: Color { DSColorTokens.info.color }
    public static var neutral: Color { DSColorTokens.neutral.color }
    /// Ink at 40%, for hairlines that darken on hover and focus.
    public static var ruleStrong: Color { DSColorTokens.ink.color.opacity(0.4) }
}

// MARK: - Fonts

/// Allo, the system's one face, registered from the package's resources on first use. It is a
/// variable font (weight 100–900 and optical size) with no named instances, so every style picks
/// its weight on the `wght` axis; CoreText sets the optical size from the point size.
public enum DSFonts {
    /// Allo's PostScript name.
    public static let postScriptName = "AlloVariable-Regular"
    /// Allo's family name.
    public static let familyName = "Allo"

    private static let registration: Bool = {
        let name = "Allo-Variable"
        guard let url = Bundle.module.url(forResource: name, withExtension: "woff2", subdirectory: "Fonts")
            ?? Bundle.module.url(forResource: name, withExtension: "woff2") else {
            return false
        }
        var error: Unmanaged<CFError>?
        if !CTFontManagerRegisterFontsForURL(url as CFURL, .process, &error) {
            // Already registered by an earlier call or by the app is fine.
            let code = error.map { CFErrorGetCode($0.takeRetainedValue()) } ?? 0
            if code != CTFontManagerError.alreadyRegistered.rawValue { return false }
        }
        return true
    }()

    /// Registers the face. Safe to call more than once; `dsTheme()` calls it for you.
    @discardableResult
    public static func register() -> Bool { registration }

    /// Allo at a point size and a weight on its `wght` axis (400 reading, 500 controls,
    /// 600 titles and headings, 700 the wordmark).
    public static func ctFont(size: CGFloat, weight: CGFloat) -> CTFont {
        register()
        let wght: UInt32 = 0x7767_6874 // 'wght'
        let descriptor = CTFontDescriptorCreateWithAttributes([
            kCTFontNameAttribute: postScriptName,
            kCTFontVariationAttribute: [wght: weight],
        ] as CFDictionary)
        return CTFontCreateWithFontDescriptor(descriptor, size, nil)
    }

    /// Allo as a SwiftUI font. On iOS, tvOS and watchOS the size follows Dynamic Type relative to
    /// `textStyle`, as `Font.custom(_:size:relativeTo:)` would.
    public static func font(size: CGFloat, weight: CGFloat, relativeTo textStyle: Font.TextStyle = .body) -> Font {
        Font(ctFont(size: scaled(size, textStyle), weight: weight))
    }

    private static func scaled(_ size: CGFloat, _ textStyle: Font.TextStyle) -> CGFloat {
        #if canImport(UIKit)
        return UIFontMetrics(forTextStyle: textStyle.uiTextStyle).scaledValue(for: size)
        #else
        return size
        #endif
    }
}

#if canImport(UIKit)
extension Font.TextStyle {
    var uiTextStyle: UIFont.TextStyle {
        switch self {
        case .largeTitle:
            #if os(tvOS)
            return .title1
            #else
            return .largeTitle
            #endif
        case .title: return .title1
        case .title2: return .title2
        case .title3: return .title3
        case .headline: return .headline
        case .subheadline: return .subheadline
        case .callout: return .callout
        case .footnote: return .footnote
        case .caption: return .caption1
        case .caption2: return .caption2
        default: return .body
        }
    }
}
#endif

/// One of the system's type styles, all in Allo. There is no monospace face: code and figures
/// that must line up use Allo with tabular figures (`.monospacedDigit()`).
public enum DSTextVariant: String, CaseIterable, Sendable {
    case reading, heading, title, small, label, code, control

    /// Code was set in a monospace face before design system 0.3; it is now Allo, as `code`.
    @available(*, deprecated, renamed: "code", message: "The design system has no monospace face; use .code (Allo with tabular figures).")
    public static var mono: DSTextVariant { .code }

    /// The weight on Allo's `wght` axis: 400 for reading, labels and code, 500 for controls and
    /// 600 for titles and headings.
    public var weight: CGFloat {
        switch self {
        case .reading, .small, .label, .code: return 400
        case .control: return 500
        case .heading, .title: return 600
        }
    }

    /// Point size at the default Dynamic Type size, at regular density.
    public var size: CGFloat { size(.regular) }

    /// Point size at a density. The system uses one size, the reading size: 17pt, or 13pt at
    /// compact density. Styles differ by weight and tone, not by size. The title alone
    /// is larger (1.4×, or 1.3× compact), once per screen.
    public func size(_ density: DSDensity) -> CGFloat {
        let reading: CGFloat = density == .regular ? 17 : 13
        switch self {
        case .title: return density == .regular ? 24 : 17
        case .reading, .heading, .small, .label, .code, .control: return reading
        }
    }

    var textStyle: Font.TextStyle {
        switch self {
        case .reading, .heading: return .body
        case .title: return .title2
        case .small: return .subheadline
        case .label: return .caption
        case .code: return .callout
        case .control: return .callout
        }
    }

    /// Letter spacing in points.
    public var tracking: CGFloat { tracking(.regular) }

    public func tracking(_ density: DSDensity) -> CGFloat {
        let size = size(density)
        switch self {
        case .title: return size * -0.02
        case .heading: return size * -0.01
        default: return 0
        }
    }

    /// Extra space between lines, matching the web line heights.
    public var lineSpacing: CGFloat { lineSpacing(.regular) }

    public func lineSpacing(_ density: DSDensity) -> CGFloat {
        let size = size(density)
        switch self {
        case .reading, .heading: return size * 0.1
        case .small: return size * 0.2
        case .label: return size * 0.2
        case .code: return size * 0.4
        default: return 0
        }
    }

    public var font: Font { font(.regular) }

    public func font(_ density: DSDensity) -> Font {
        DSFonts.font(size: size(density), weight: weight, relativeTo: textStyle)
    }
}

/// Fonts by style, for the rare view that sets one directly.
public enum DSFont {
    public static var reading: Font { DSTextVariant.reading.font }
    public static var heading: Font { DSTextVariant.heading.font }
    public static var title: Font { DSTextVariant.title.font }
    public static var small: Font { DSTextVariant.small.font }
    public static var label: Font { DSTextVariant.label.font }
    public static var control: Font { DSTextVariant.control.font }
    /// The wordmark: Allo at 700, the one place the system goes bolder than 600.
    public static var wordmark: Font { DSFonts.font(size: DSTextVariant.reading.size, weight: 700) }
    /// Code was set in a monospace face before design system 0.3; it is now Allo, as `code`.
    @available(*, deprecated, renamed: "code", message: "The design system has no monospace face; use DSFont.code (Allo with tabular figures).")
    public static var mono: Font { code }
    /// Code blocks and inline code: Allo at the reading size. Add `.monospacedDigit()` where
    /// figures must line up.
    public static var code: Font { code(.regular) }

    /// Code at a density: Allo at the reading size.
    public static func code(_ density: DSDensity) -> Font { DSTextVariant.code.font(density) }

    /// Large figures read at a distance, such as a readout's or a screen's value: Allo at the
    /// title size and the reading weight. Add `.monospacedDigit()` so they hold still as they change.
    public static func figure(_ density: DSDensity) -> Font {
        DSFonts.font(size: DSTextVariant.title.size(density), weight: DSTextVariant.reading.weight, relativeTo: .title2)
    }

    /// The hero's headline, the one text larger than the title: Allo at 600, 1.5× the title
    /// (36pt, the web's smallest display size, or 25.5pt compact). Home and welcome screens only.
    public static func display(_ density: DSDensity) -> Font {
        DSFonts.font(size: displaySize(density), weight: DSTextVariant.title.weight, relativeTo: .largeTitle)
    }

    /// The display size at a density, in points.
    public static func displaySize(_ density: DSDensity) -> CGFloat { DSTextVariant.title.size(density) * 1.5 }

    /// A style at a density.
    public static func of(_ variant: DSTextVariant, _ density: DSDensity) -> Font { variant.font(density) }
}

// MARK: - Theme

/// Light, dark, or whatever the system uses.
public enum DSAppearance: String, CaseIterable, Sendable {
    case system, light, dark

    var colorScheme: ColorScheme? {
        switch self {
        case .system: return nil
        case .light: return .light
        case .dark: return .dark
        }
    }
}

/// The root of every app: registers the fonts and sets the reading type, ink and tint.
public struct DSTheme: ViewModifier {
    public var appearance: DSAppearance
    @Environment(\.dsDensity) private var density

    public init(appearance: DSAppearance = .system) {
        self.appearance = appearance
        DSFonts.register()
    }

    public func body(content: Content) -> some View {
        content
            .font(DSFont.of(.reading, density))
            .foregroundColor(DSColor.ink)
            .tint(DSColor.ink)
            .preferredColorScheme(appearance.colorScheme)
    }
}

extension View {
    /// Apply the design system at the root of an app or a screen.
    public func dsTheme(_ appearance: DSAppearance = .system) -> some View {
        modifier(DSTheme(appearance: appearance))
    }
}

// MARK: - Icons

/// An icon at the system size, in the current foreground color.
struct DSIconImage: View {
    let icon: any IconResource
    var size: CGFloat? = nil
    @Environment(\.dsDensity) private var density

    var body: some View {
        let size = size ?? density.metrics.icon
        return icon.image
            .resizable()
            .scaledToFit()
            .frame(width: size, height: size)
            .accessibilityHidden(true)
    }
}

// MARK: - Static rendering

private struct DSStaticRenderingKey: EnvironmentKey {
    static let defaultValue = false
}

extension EnvironmentValues {
    /// Draws platform controls (text fields, menus, scroll views) as plain views, so
    /// ImageRenderer can capture them. Used only for the website's captures.
    var dsStaticRendering: Bool {
        get { self[DSStaticRenderingKey.self] }
        set { self[DSStaticRenderingKey.self] = newValue }
    }
}
