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

/// The design system's color roles. Use only these; never a raw color. Each follows the
/// appearance: Night (dark, the default) or Paper (light).
public enum DSColor {
    public static var canvas: Color { DSColorTokens.canvas.color }
    public static var ink: Color { DSColorTokens.ink.color }
    public static var muted: Color { DSColorTokens.muted.color }
    /// Decorative or large text only: the `$` of a command, placeholders, meta.
    public static var faint: Color { DSColorTokens.faint.color }
    /// The 1px hairline between sections, rows and cells.
    public static var rule: Color { DSColorTokens.rule.color }
    /// Cards, fields and code: a hair darker than the canvas in Night.
    public static var surface: Color { DSColorTokens.surface.color }
    /// A hovered or picked cell, a step above the canvas.
    public static var raised: Color { DSColorTokens.raised.color }
    /// The 1px border of a field, a secondary button or a chip.
    public static var edge: Color { DSColorTokens.edge.color }
    /// The one signal: live dots, the current item's tick, a speaker's label. Tiny and rare.
    public static var accent: Color { DSColorTokens.accent.color }
    public static var accentText: Color { DSColorTokens.accentText.color }
    /// The primary button's fill: white in Night, near-black in Paper.
    public static var action: Color { DSColorTokens.action.color }
    /// Words and icons on the primary button.
    public static var onAction: Color { DSColorTokens.onAction.color }
    /// A quiet filled cell, such as a key or an inline code span.
    public static var secondary: Color { DSColorTokens.secondary.color }
    /// The wash under a hovered row or ghost control.
    public static var hover: Color { DSColorTokens.hover.color }
    /// A fixed bar over what scrolls under it: the canvas, nearly opaque.
    public static var material: Color { DSColorTokens.material.color }
    /// Menus, popovers and dialogs.
    public static var elevated: Color { DSColorTokens.elevated.color }
    /// The glyph field's marks.
    public static var glyph: Color { DSColorTokens.glyph.color }
    /// The focus ring.
    public static var ring: Color { DSColorTokens.ring.color }
    public static var success: Color { DSColorTokens.success.color }
    public static var warning: Color { DSColorTokens.warning.color }
    public static var error: Color { DSColorTokens.error.color }
    public static var info: Color { DSColorTokens.info.color }
    public static var neutral: Color { DSColorTokens.neutral.color }
    /// The border a hairline turns to on hover: the edge role.
    public static var ruleStrong: Color { DSColorTokens.edge.color }
}

// MARK: - Fonts

/// The three faces of the system, one weight each. Serif speaks (display, titles, leads, card
/// names, quotes, big numbers), sans explains (body, controls, nav, captions), mono labels
/// (code, commands, indices, row numbers, keys, tabular data, readouts).
public enum DSFace: String, CaseIterable, Sendable {
    case serif, sans, mono

    /// The family name, as in the design system's `--ds-serif`, `--ds-sans` and `--ds-mono`.
    public var familyName: String {
        switch self {
        case .serif: return DSFontTokens.serif
        case .sans: return DSFontTokens.sans
        case .mono: return DSFontTokens.mono
        }
    }

    /// The font file, in Resources/Fonts.
    var file: String {
        switch self {
        case .serif: return "HedvigLettersSerif"
        case .sans: return "HedvigLettersSans"
        case .mono: return "JetBrainsMono"
        }
    }
}

/// The three faces, registered from the package's resources on first use: Hedvig Letters Serif
/// (400, optical size 12–24), Hedvig Letters Sans (400) and JetBrains Mono (weight 100–800,
/// upright and italic). Hedvig has one weight: never ask it for bold. Mono may go to 500 for a
/// command or code people copy.
public enum DSFonts {
    /// The interface face's family name, Hedvig Letters Sans.
    public static var familyName: String { DSFace.sans.familyName }
    /// The interface face's PostScript name.
    public static var postScriptName: String { postScriptName(.sans) }

    private static let files = DSFace.allCases.map(\.file) + ["JetBrainsMono-Italic"]

    /// Each file's default instance, by file name, from the package's resources.
    nonisolated(unsafe) private static let descriptors: [String: CTFontDescriptor] = {
        var result: [String: CTFontDescriptor] = [:]
        for name in files {
            guard let url = Bundle.module.url(forResource: name, withExtension: "woff2", subdirectory: "Fonts")
                ?? Bundle.module.url(forResource: name, withExtension: "woff2") else { continue }
            var error: Unmanaged<CFError>?
            if !CTFontManagerRegisterFontsForURL(url as CFURL, .process, &error) {
                // Already registered by an earlier call or by the app is fine.
                let code = error.map { CFErrorGetCode($0.takeRetainedValue()) } ?? 0
                if code != CTFontManagerError.alreadyRegistered.rawValue { continue }
            }
            guard let all = CTFontManagerCreateFontDescriptorsFromURL(url as CFURL) as? [CTFontDescriptor], !all.isEmpty else { continue }
            // A variable font lists its named instances; take the regular (or italic) one.
            let regular = all.first { descriptor in
                let name = CTFontDescriptorCopyAttribute(descriptor, kCTFontNameAttribute) as? String ?? ""
                return name.hasSuffix("-Regular") || name.hasSuffix("-Italic") || name.hasSuffix("ptRegular")
            }
            result[name] = regular ?? all[0]
        }
        return result
    }()

    /// Registers the faces. Safe to call more than once; `dsTheme()` calls it for you.
    @discardableResult
    public static func register() -> Bool { descriptors.count == files.count }

    /// A face's PostScript name.
    public static func postScriptName(_ face: DSFace, italic: Bool = false) -> String {
        CTFontCopyPostScriptName(ctFont(face, size: 16, italic: italic)) as String
    }

    /// A face at a point size. `weight` is read by mono alone (its `wght` axis, 100–800); the
    /// serif sets its optical size (`opsz`, 12–24) from the point size.
    public static func ctFont(_ face: DSFace, size: CGFloat, weight: CGFloat = 400, italic: Bool = false) -> CTFont {
        let file = face == .mono && italic ? "JetBrainsMono-Italic" : face.file
        guard let base = descriptors[file] else {
            return CTFontCreateWithName(face.familyName as CFString, size, nil)
        }
        var variation: [UInt32: CGFloat] = [:]
        switch face {
        case .serif: variation[0x6F70_737A] = min(24, max(12, size)) // 'opsz'
        case .mono: variation[0x7767_6874] = min(800, max(100, weight)) // 'wght'
        case .sans: break
        }
        let descriptor = variation.isEmpty ? base : CTFontDescriptorCreateCopyWithAttributes(base, [kCTFontVariationAttribute: variation] as CFDictionary)
        return CTFontCreateWithFontDescriptor(descriptor, size, nil)
    }

    /// The interface face (Hedvig Letters Sans) at a point size. It has one weight; `weight` is
    /// kept for source compatibility and ignored.
    public static func ctFont(size: CGFloat, weight: CGFloat) -> CTFont {
        ctFont(.sans, size: size)
    }

    /// A face as a SwiftUI font. On iOS, tvOS and watchOS the size follows Dynamic Type relative
    /// to `textStyle`, as `Font.custom(_:size:relativeTo:)` would.
    public static func font(_ face: DSFace, size: CGFloat, weight: CGFloat = 400, italic: Bool = false, relativeTo textStyle: Font.TextStyle = .body) -> Font {
        Font(ctFont(face, size: scaled(size, textStyle), weight: weight, italic: italic))
    }

    /// The interface face as a SwiftUI font. `weight` is ignored: Hedvig has one weight.
    public static func font(size: CGFloat, weight: CGFloat, relativeTo textStyle: Font.TextStyle = .body) -> Font {
        font(.sans, size: size, relativeTo: textStyle)
    }

    /// The face's own line height (ascent, descent and leading) as a multiple of its size.
    static func naturalLeading(_ face: DSFace) -> CGFloat {
        naturalLeadings[face] ?? 1.3
    }

    private static let naturalLeadings: [DSFace: CGFloat] = {
        var result: [DSFace: CGFloat] = [:]
        for face in DSFace.allCases {
            let font = ctFont(face, size: 100)
            result[face] = (CTFontGetAscent(font) + CTFontGetDescent(font) + CTFontGetLeading(font)) / 100
        }
        return result
    }()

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

/// One of the system's type styles. Hierarchy comes from the face, the size and the ink, never
/// from weight: every style is 400.
public enum DSTextVariant: String, CaseIterable, Sendable {
    /// Body copy: sans 16pt / 1.6.
    case reading
    /// A card or row name: serif 24pt.
    case heading
    /// A section or screen title: serif 36pt / 1.08.
    case title
    /// Interface text, card bodies and captions: sans 14pt.
    case small
    /// A field's label, a cell's name, meta: sans 12pt, muted.
    case label
    /// Code and tabular data: mono 14pt / 1.65.
    case code
    /// Buttons, nav and menus: sans 14pt.
    case control
    /// The hero's headline: serif 52pt / 0.98. Home and welcome screens only.
    case display
    /// The big muted paragraph under a title: serif 20pt / 1.4.
    case lead
    /// A quote or a spoken line: serif 20pt.
    case quote
    /// An eyebrow or section index (`01 · Listen`), a row number (`3.1`): mono 12pt, muted.
    case index

    /// The monospace style is `code`.
    public static var mono: DSTextVariant { .code }

    /// The face the style is set in.
    public var face: DSFace {
        switch self {
        case .display, .title, .lead, .heading, .quote: return .serif
        case .reading, .small, .label, .control: return .sans
        case .code, .index: return .mono
        }
    }

    /// Every style is 400: Hedvig has one weight.
    public var weight: CGFloat { 400 }

    /// Point size at the default Dynamic Type size, at regular density.
    public var size: CGFloat { size(.regular) }

    /// Point size at a density. Regular takes the design system's sizes (the smallest end of a
    /// fluid one); compact, for desktop tools, steps every size down.
    public func size(_ density: DSDensity) -> CGFloat {
        let regular = density == .regular
        switch self {
        case .display: return regular ? DSTypeSize.display.min : 36
        case .title: return regular ? DSTypeSize.title.min : DSTypeSize.heading.min
        case .lead: return regular ? DSTypeSize.lead.min : 17
        case .heading: return regular ? DSTypeSize.heading.min : 17
        case .quote: return regular ? DSTypeSize.quote.min : 15
        case .reading: return regular ? DSTypeSize.reading.min : 13
        case .small: return regular ? DSTypeSize.small.min : 12
        case .control: return regular ? DSTypeSize.control.min : 13
        case .code: return regular ? DSTypeSize.code.min : 12
        case .label, .index: return regular ? DSTypeSize.label.min : 11
        }
    }

    var textStyle: Font.TextStyle {
        switch self {
        case .display: return .largeTitle
        case .title: return .title
        case .lead, .heading, .quote: return .title3
        case .reading: return .body
        case .small, .control, .code: return .callout
        case .label, .index: return .caption
        }
    }

    /// The line height as a multiple of the size.
    public var leading: CGFloat {
        switch self {
        case .display: return DSLeading.display
        case .title: return DSLeading.title
        case .lead: return DSLeading.lead
        case .heading: return 1.33
        case .quote: return 1.375
        case .reading: return DSLeading.reading
        case .small, .control: return DSLeading.ui
        case .label, .index: return 1.33
        case .code: return 1.65
        }
    }

    /// Letter spacing in points.
    public var tracking: CGFloat { tracking(.regular) }

    public func tracking(_ density: DSDensity) -> CGFloat {
        switch self {
        case .display: return size(density) * DSTracking.display
        case .title: return size(density) * DSTracking.title
        default: return 0
        }
    }

    /// Extra space between lines, so the line height matches the web's.
    public var lineSpacing: CGFloat { lineSpacing(.regular) }

    public func lineSpacing(_ density: DSDensity) -> CGFloat {
        max(0, size(density) * (leading - DSFonts.naturalLeading(face)))
    }

    /// The tone a style takes unless told otherwise: labels, indices and leads are muted.
    public var defaultTone: DSTextTone {
        switch self {
        case .label, .index, .lead: return .muted
        default: return .ink
        }
    }

    public var font: Font { font(.regular) }

    public func font(_ density: DSDensity) -> Font {
        DSFonts.font(face, size: size(density), relativeTo: textStyle)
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
    /// The wordmark: the serif at 18pt.
    public static var wordmark: Font { DSFonts.font(.serif, size: 18, relativeTo: .headline) }
    /// Code: the mono face, as `code`.
    public static var mono: Font { code }
    /// Code blocks and inline code: JetBrains Mono.
    public static var code: Font { code(.regular) }

    /// Code at a density.
    public static func code(_ density: DSDensity) -> Font { DSTextVariant.code.font(density) }

    /// A command people copy: mono at 500, the one place the system goes heavier.
    public static func command(_ density: DSDensity) -> Font {
        DSFonts.font(.mono, size: DSTextVariant.code.size(density), weight: 500, relativeTo: .callout)
    }

    /// Large figures read at a distance, such as a readout's or a screen's value: mono at the
    /// heading size, so they hold still as they change.
    public static func figure(_ density: DSDensity) -> Font {
        DSFonts.font(.mono, size: DSTextVariant.heading.size(density), relativeTo: .title2)
    }

    /// A stat's big number: the serif at the title size.
    public static func stat(_ density: DSDensity) -> Font { DSTextVariant.title.font(density) }

    /// The hero's headline: the serif at display size. Home and welcome screens only.
    public static func display(_ density: DSDensity) -> Font { DSTextVariant.display.font(density) }

    /// The display size at a density, in points.
    public static func displaySize(_ density: DSDensity) -> CGFloat { DSTextVariant.display.size(density) }

    /// A style at a density.
    public static func of(_ variant: DSTextVariant, _ density: DSDensity) -> Font { variant.font(density) }
}

// MARK: - Theme

/// Night (dark, the default), Paper (light), or whatever the system uses.
public enum DSAppearance: String, CaseIterable, Sendable {
    case system, light, dark

    /// Night: the near-black default.
    public static var night: DSAppearance { .dark }
    /// Paper: Night's exact inverse.
    public static var paper: DSAppearance { .light }

    var colorScheme: ColorScheme? {
        switch self {
        case .system: return nil
        case .light: return .light
        case .dark: return .dark
        }
    }
}

/// The root of every app: registers the faces, sets the reading type, ink and tint, and the
/// appearance: Night unless the app asks for Paper or the system's.
public struct DSTheme: ViewModifier {
    public var appearance: DSAppearance
    @Environment(\.dsDensity) private var density

    public init(appearance: DSAppearance = .night) {
        self.appearance = appearance
        DSFonts.register()
    }

    public func body(content: Content) -> some View {
        content
            .modifier(DSTypeRoot())
            .preferredColorScheme(appearance.colorScheme)
    }
}

/// The reading type, ink and tint, without choosing the appearance.
struct DSTypeRoot: ViewModifier {
    @Environment(\.dsDensity) private var density

    init() { DSFonts.register() }

    func body(content: Content) -> some View {
        content
            .font(DSFont.of(.reading, density))
            .foregroundColor(DSColor.ink)
            .tint(DSColor.ink)
    }
}

extension View {
    /// Apply the design system at the root of an app or a screen: `.dsTheme()` is Night,
    /// `.dsTheme(.paper)` the light inverse, `.dsTheme(.system)` follows the device.
    public func dsTheme(_ appearance: DSAppearance = .night) -> some View {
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
