import SwiftUI

/// How much an action stands out.
public enum DSButtonVariant: String, CaseIterable, Sendable {
    case primary, secondary, ghost
}

/// The button recipe as a ButtonStyle, for any SwiftUI Button.
public struct DSButtonStyle: ButtonStyle {
    public var variant: DSButtonVariant
    public var fullWidth: Bool
    public var destructive: Bool

    /// `destructive` marks an action that removes or discards: its words turn to the error role
    /// and the hairline stays, so the fill never carries the meaning alone.
    public init(_ variant: DSButtonVariant = .primary, fullWidth: Bool = false, destructive: Bool = false) {
        self.variant = variant
        self.fullWidth = fullWidth
        self.destructive = destructive
    }

    public func makeBody(configuration: Configuration) -> some View {
        StyledButton(configuration: configuration, variant: variant, fullWidth: fullWidth, destructive: destructive || configuration.role == .destructive)
    }

    private struct StyledButton: View {
        let configuration: Configuration
        let variant: DSButtonVariant
        let fullWidth: Bool
        let destructive: Bool
        @Environment(\.isEnabled) private var isEnabled
        @Environment(\.dsDensity) private var density
        @State private var hovered = false

        var body: some View {
            let metrics = density.metrics
            label
                .font(DSFont.of(.control, density))
                .lineLimit(1)
                .foregroundColor(foreground)
                // Ghost words line up with the text around them: no box, so no inset.
                .padding(.horizontal, effectiveVariant == .ghost ? 0 : metrics.inset)
                .frame(height: metrics.control)
                .frame(maxWidth: fullWidth ? .infinity : nil)
                .background(background)
                .contentShape(Rectangle())
                .opacity(isEnabled ? 1 : 0.4)
                .animation(.easeOut(duration: DSMotion.ease), value: configuration.isPressed)
                .animation(.easeOut(duration: DSMotion.ease), value: hovered)
                .onHover { hovered = $0 }
                .dsPressSounds(configuration.isPressed, primary: variant == .primary)
        }

        /// Ghost words carry a muted underline that turns to ink on hover.
        @ViewBuilder private var label: some View {
            if effectiveVariant == .ghost, #available(iOS 16, macOS 13, tvOS 16, watchOS 9, *) {
                configuration.label.underline(true, color: hovered && isEnabled ? foreground : DSColor.muted)
            } else {
                configuration.label
            }
        }

        private var effectiveVariant: DSButtonVariant { destructive && variant == .primary ? .secondary : variant }

        private var foreground: Color {
            if destructive { return DSColor.error }
            return effectiveVariant == .primary ? DSColor.onAction : DSColor.ink
        }

        /// Primary is a square of the action role (white in Night) that dims a step on hover and
        /// press; secondary is a 1px edge that fills with the raised role; ghost has no box.
        @ViewBuilder private var background: some View {
            let lit = (hovered && isEnabled) || configuration.isPressed
            switch effectiveVariant {
            case .primary:
                Rectangle().fill(DSColor.action).opacity(configuration.isPressed ? 0.8 : (lit ? 0.9 : 1))
            case .secondary:
                Rectangle().fill(lit ? DSColor.raised : .clear)
                    .overlay(Rectangle().strokeBorder(destructive ? DSColor.error.opacity(0.5) : DSColor.edge, lineWidth: 1))
            case .ghost:
                Rectangle().fill(configuration.isPressed ? DSColor.hover : .clear)
            }
        }
    }
}

extension ButtonStyle where Self == DSButtonStyle {
    /// The design-system button: `.buttonStyle(.ds(.secondary))`.
    public static func ds(_ variant: DSButtonVariant = .primary, fullWidth: Bool = false, destructive: Bool = false) -> DSButtonStyle {
        DSButtonStyle(variant, fullWidth: fullWidth, destructive: destructive)
    }
}

/// Starts an action: a square of sans words. One primary button per screen. `arrow` adds a
/// trailing `→` (as text) to an action that goes somewhere.
public struct DSButton: View {
    let title: Text
    let icon: (any IconResource)?
    let variant: DSButtonVariant
    let fullWidth: Bool
    let destructive: Bool
    let arrow: Bool
    let action: () -> Void
    @Environment(\.dsDensity) private var density

    public init(_ title: LocalizedStringKey, icon: (any IconResource)? = nil, variant: DSButtonVariant = .primary, fullWidth: Bool = false, destructive: Bool = false, arrow: Bool = false, action: @escaping () -> Void) {
        self.init(Text(title), icon: icon, variant: variant, fullWidth: fullWidth, destructive: destructive, arrow: arrow, action: action)
    }

    @_disfavoredOverload
    public init(_ title: String, icon: (any IconResource)? = nil, variant: DSButtonVariant = .primary, fullWidth: Bool = false, destructive: Bool = false, arrow: Bool = false, action: @escaping () -> Void) {
        self.init(Text(verbatim: title), icon: icon, variant: variant, fullWidth: fullWidth, destructive: destructive, arrow: arrow, action: action)
    }

    public init(_ title: Text, icon: (any IconResource)? = nil, variant: DSButtonVariant = .primary, fullWidth: Bool = false, destructive: Bool = false, arrow: Bool = false, action: @escaping () -> Void) {
        self.title = title
        self.icon = icon
        self.variant = variant
        self.fullWidth = fullWidth
        self.destructive = destructive
        self.arrow = arrow
        self.action = action
    }

    public var body: some View {
        Button(action: action) {
            HStack(spacing: DSSpace.s2) {
                if let icon { DSIconImage(icon: icon) }
                arrow ? title + Text(verbatim: " →") : title
            }
        }
        .buttonStyle(DSButtonStyle(variant, fullWidth: fullWidth, destructive: destructive))
    }
}

/// outline has a 1px square edge; ghost has none.
public enum DSIconButtonVariant: String, CaseIterable, Sendable {
    case outline, ghost
}

/// The icon button recipe as a ButtonStyle.
public struct DSIconButtonStyle: ButtonStyle {
    public var variant: DSIconButtonVariant
    public var isOn: Bool

    /// `isOn` shows a toggle's on state, or the open view a toolbar button stands for: ink on
    /// the surface. Never the accent.
    public init(_ variant: DSIconButtonVariant = .outline, isOn: Bool = false) {
        self.variant = variant
        self.isOn = isOn
    }

    public func makeBody(configuration: Configuration) -> some View {
        StyledIconButton(configuration: configuration, variant: variant, isOn: isOn)
    }

    private struct StyledIconButton: View {
        let configuration: Configuration
        let variant: DSIconButtonVariant
        let isOn: Bool
        @Environment(\.isEnabled) private var isEnabled
        @Environment(\.dsDensity) private var density
        @State private var hovered = false

        var body: some View {
            let target = density.metrics.control
            let lit = isOn || configuration.isPressed || (hovered && isEnabled)
            configuration.label
                .foregroundColor(variant == .ghost && !lit ? DSColor.muted : DSColor.ink)
                .frame(width: target, height: target)
                .background(cap)
                .contentShape(Rectangle())
                .opacity(isEnabled ? 1 : 0.4)
                .animation(.easeOut(duration: DSMotion.ease), value: configuration.isPressed)
                .animation(.easeOut(duration: DSMotion.ease), value: isOn)
                .onHover { hovered = $0 }
                .dsPressSounds(configuration.isPressed)
        }

        /// outline is a square 1px edge; ghost has none. Hovered, pressed or on, both fill with
        /// the raised role.
        @ViewBuilder private var cap: some View {
            let down = isOn || configuration.isPressed || (hovered && isEnabled)
            switch variant {
            case .outline:
                Rectangle().fill(down ? DSColor.raised : .clear)
                    .overlay(Rectangle().strokeBorder(DSColor.edge, lineWidth: 1))
            case .ghost:
                Rectangle().fill(down ? DSColor.raised : .clear)
            }
        }
    }
}

/// An action shown only as an icon, in a square the size of the target.
public struct DSIconButton: View {
    let icon: any IconResource
    let label: String
    let variant: DSIconButtonVariant
    let isOn: Bool
    let action: () -> Void

    public init(_ icon: any IconResource, label: String, variant: DSIconButtonVariant = .outline, isOn: Bool = false, action: @escaping () -> Void) {
        self.icon = icon
        self.label = label
        self.variant = variant
        self.isOn = isOn
        self.action = action
    }

    public var body: some View {
        Button(action: action) { DSIconImage(icon: icon) }
            .buttonStyle(DSIconButtonStyle(variant, isOn: isOn))
            .accessibilityLabel(Text(label))
            .accessibilityAddTraits(isOn ? .isSelected : [])
            .help(Text(label))
    }
}

/// inline sits in running text; standalone has no underline and a full target.
public enum DSLinkVariant: String, CaseIterable, Sendable {
    case inline, standalone
}

/// Takes people somewhere: ink words with a muted underline that turns to ink on hover.
public struct DSLink: View {
    let title: String
    let destination: URL
    let icon: (any IconResource)?
    let variant: DSLinkVariant
    let external: Bool
    @State private var hovered = false
    @Environment(\.dsDensity) private var density

    public init(_ title: String, destination: URL, icon: (any IconResource)? = nil, variant: DSLinkVariant = .inline, external: Bool = false) {
        self.title = title
        self.destination = destination
        self.icon = icon
        self.variant = variant
        self.external = external
    }

    public var body: some View {
        let metrics = density.metrics
        Link(destination: destination) {
            HStack(spacing: DSSpace.s2) {
                if let icon { DSIconImage(icon: icon, size: metrics.icon - 2) }
                Text(title)
                    .underline(variant == .inline, color: hovered ? DSColor.ink : DSColor.muted)
                if external { DSIconImage(icon: StrokeIcon.arrowUpRight, size: metrics.icon - 4).foregroundColor(DSColor.muted) }
            }
            .font(DSFont.of(variant == .standalone ? .control : .reading, density))
            .foregroundColor(DSColor.ink)
            .frame(height: variant == .standalone ? metrics.control : nil)
            .contentShape(Rectangle())
        }
        .onHover { hovered = $0 }
    }
}
