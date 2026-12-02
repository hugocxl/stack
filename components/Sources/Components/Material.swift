import SwiftUI

// The material of the system: solid, square and flat. A cell or a control is the surface (a hair
// darker than the canvas in Night) inside a 1px hairline; a picked or pressed one is raised, a
// step above the canvas. No sheen, no gradients, no frosted glass and no drop shadow, except the
// lift under a dialog or a menu (a 1px edge ring and one deep soft shadow).

/// The material colors, as Paper and Night pairs.
public enum DSMaterialTokens {
    /// A picked or pressed cap: the raised role.
    public static let plate = DSColorTokens.raised
    /// Fields, wells, tracks and code: the surface role.
    public static let well = DSColorTokens.surface
}

extension DSColor {
    /// A picked or pressed cap: the raised role.
    public static var plate: Color { DSMaterialTokens.plate.color }
    /// Fields, wells, tracks and code: the surface role.
    public static var well: Color { DSMaterialTokens.well.color }
}

/// The shadow under an overlay, for one appearance.
struct DSLighting {
    let dark: Bool

    init(_ scheme: ColorScheme) { dark = scheme == .dark }

    var lift: Color { .black.opacity(dark ? 0.6 : 0.12) }
}

/// A cap: a fill (or `fill`, transparent by default) inside a 1px edge. Pressed, it is raised.
struct DSRaised<S: InsettableShape>: ViewModifier {
    let shape: S
    let fill: Color?
    let pressed: Bool

    func body(content: Content) -> some View {
        content.background {
            shape.fill(pressed ? DSColor.raised : (fill ?? Color.clear))
                .overlay(shape.strokeBorder(DSColor.edge, lineWidth: 1))
        }
    }
}

/// A well: the surface inside a 1px edge. No inner shadow.
struct DSWell<S: InsettableShape>: View {
    let shape: S
    let fill: Color

    var body: some View {
        shape.fill(fill).overlay(shape.strokeBorder(DSColor.edge, lineWidth: 1))
    }
}

struct DSInset<S: InsettableShape>: ViewModifier {
    let shape: S
    let fill: Color?

    func body(content: Content) -> some View {
        content.background { DSWell(shape: shape, fill: fill ?? DSColor.surface) }
    }
}

/// The lift under a dialog or a menu: the elevated role, a 1px edge ring and one deep soft shadow.
struct DSLift<S: InsettableShape>: ViewModifier {
    let shape: S
    @Environment(\.colorScheme) private var scheme

    func body(content: Content) -> some View {
        let light = DSLighting(scheme)
        content
            .background(shape.fill(DSColor.elevated).shadow(color: light.lift, radius: 24, x: 0, y: 24))
            .overlay(shape.strokeBorder(DSColor.edge, lineWidth: 1))
    }
}

/// A card: the surface inside a 1px rule; hovered, it is raised and its border turns to the edge.
struct DSCardChrome<S: InsettableShape>: ViewModifier {
    let shape: S
    let hovered: Bool

    func body(content: Content) -> some View {
        content
            .background(shape.fill(hovered ? DSColor.raised : DSColor.surface))
            .overlay(shape.strokeBorder(hovered ? DSColor.edge : DSColor.rule, lineWidth: 1))
    }
}

extension View {
    /// Draw this view on a cap of `shape`: a 1px edge, raised when `pressed`.
    public func dsRaised<S: InsettableShape>(_ shape: S, fill: Color? = nil, pressed: Bool = false) -> some View {
        modifier(DSRaised(shape: shape, fill: fill, pressed: pressed))
    }

    /// Draw this view in a well of `shape`: the surface inside a 1px edge.
    public func dsInset<S: InsettableShape>(_ shape: S, fill: Color? = nil) -> some View {
        modifier(DSInset(shape: shape, fill: fill))
    }

    /// Lift this view above the screen, as a dialog or a menu.
    public func dsLift<S: InsettableShape>(_ shape: S) -> some View {
        modifier(DSLift(shape: shape))
    }

    /// Draw this view as a square card: the surface inside a 1px rule, raised when `hovered`.
    public func dsCard(hovered: Bool = false) -> some View {
        modifier(DSCardChrome(shape: Rectangle(), hovered: hovered))
    }
}
