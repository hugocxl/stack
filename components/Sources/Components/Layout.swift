import SwiftUI

/// The canvas, gutter and reading column a screen sits in. It scrolls.
public struct DSPage<Content: View>: View {
    let opening: Bool
    let content: Content

    /// `opening` adds the generous top space of a page's start.
    public init(opening: Bool = true, @ViewBuilder content: () -> Content) {
        self.opening = opening
        self.content = content()
    }

    public var body: some View {
        ScrollView {
            VStack(alignment: .leading, spacing: 0) { content }
                .frame(maxWidth: DSLayout.measure, alignment: .leading)
                .padding(.horizontal, DSSpace.s5)
                .padding(.top, opening ? DSSpace.s8 : DSSpace.s6)
                .padding(.bottom, DSSpace.s9)
                .frame(maxWidth: .infinity)
        }
        .background(DSColor.canvas.ignoresSafeArea())
        // Type and ink only: the app's root chooses the appearance (Night unless it says otherwise).
        .modifier(DSTypeRoot())
    }
}

// MARK: - Masthead and footer

/// One item of the masthead or its menu: an icon before its words, and where it goes (a URL,
/// opened with the environment's `openURL`) or what it does.
public struct DSNavItem: Identifiable {
    public let id = UUID()
    let title: String
    let icon: (any IconResource)?
    let detail: String?
    let current: Bool
    let destination: URL?
    let action: (() -> Void)?

    /// `detail` is the one line under the name, in a menu.
    public init(_ title: String, icon: (any IconResource)? = nil, detail: String? = nil, current: Bool = false, destination: URL) {
        self.title = title
        self.icon = icon
        self.detail = detail
        self.current = current
        self.destination = destination
        self.action = nil
    }

    public init(_ title: String, icon: (any IconResource)? = nil, detail: String? = nil, current: Bool = false, action: @escaping () -> Void) {
        self.title = title
        self.icon = icon
        self.detail = detail
        self.current = current
        self.destination = nil
        self.action = action
    }

    @MainActor func activate(_ openURL: OpenURLAction) {
        if let destination { openURL(destination) } else { action?() }
    }
}

/// More items than the bar holds, in the platform's menu after the items.
public struct DSNavMenu {
    let title: String
    let icon: (any IconResource)?
    let items: [DSNavItem]

    public init(_ title: String, icon: (any IconResource)? = nil, items: [DSNavItem]) {
        self.title = title
        self.icon = icon
        self.items = items
    }
}

/// The nav bar of a site-like screen: the wordmark in the serif, up to three muted sans items, an
/// optional menu for more, the page link as a small square primary button (`Label →`) and the
/// sound and theme switches. Transparent at the top; `scrolled` puts it on the material with a
/// bottom hairline once content scrolls under it.
/// Apps with the platform's own navigation leave it out.
public struct DSMasthead: View {
    let wordmark: String
    let home: (() -> Void)?
    let items: [DSNavItem]
    let menu: DSNavMenu?
    let pageLink: DSNavItem?
    let sound: Binding<Bool>?
    let appearance: Binding<DSAppearance>?
    let scrolled: Bool
    @Environment(\.dsDensity) private var density
    @Environment(\.colorScheme) private var scheme
    @Environment(\.openURL) private var openURL
    @Environment(\.dsStaticRendering) private var staticRendering

    /// `appearance` adds the theme switch, `sound` the sound switch; leave either out to hide it.
    public init(_ wordmark: String, home: (() -> Void)? = nil, items: [DSNavItem] = [], menu: DSNavMenu? = nil, pageLink: DSNavItem? = nil, sound: Binding<Bool>? = nil, appearance: Binding<DSAppearance>? = nil, scrolled: Bool = false) {
        self.wordmark = wordmark
        self.home = home
        self.items = Array(items.prefix(3))
        self.menu = menu
        self.pageLink = pageLink
        self.sound = sound
        self.appearance = appearance
        self.scrolled = scrolled
    }

    public var body: some View {
        let metrics = density.metrics
        HStack(spacing: DSSpace.s5) {
            Button { home?() } label: {
                Text(wordmark).font(DSFont.wordmark).foregroundColor(DSColor.ink).lineLimit(1)
            }
            .buttonStyle(.plain)
            .accessibilityAddTraits(.isHeader)
            ForEach(items) { item in
                Button { item.activate(openURL) } label: { itemLabel(item.title, icon: item.icon, current: item.current) }
                    .buttonStyle(.plain)
                    .accessibilityAddTraits(item.current ? .isSelected : [])
            }
            if let menu { menuView(menu) }
            Spacer(minLength: 0)
            if let pageLink {
                Button { pageLink.activate(openURL) } label: { Text(pageLink.title) + Text(verbatim: " →") }
                    .buttonStyle(.ds(.primary))
                    .dsDensity(.compact)
            }
            if let sound {
                DSIconButton(sound.wrappedValue ? StrokeIcon.volume : StrokeIcon.volumeOff, label: "Sound", variant: .ghost) {
                    sound.wrappedValue.toggle()
                }
            }
            if let appearance {
                DSIconButton(StrokeIcon.contrast, label: "Switch theme", variant: .ghost) {
                    appearance.wrappedValue = scheme == .dark ? .light : .dark
                }
            }
        }
        .padding(.horizontal, metrics.unit)
        .frame(minHeight: density == .regular ? DSLayout.bar : metrics.bar)
        .background(scrolled ? DSColor.material : .clear)
        .overlay(alignment: .bottom) {
            Rectangle().fill(scrolled ? DSColor.rule : .clear).frame(height: 1)
        }
        .animation(.easeOut(duration: DSMotion.ease), value: scrolled)
    }

    private func itemLabel(_ title: String, icon: (any IconResource)?, current: Bool) -> some View {
        HStack(spacing: DSSpace.s2) {
            if let icon { DSIconImage(icon: icon) }
            Text(title).font(DSTextVariant.control.font(density)).lineLimit(1)
        }
        .foregroundColor(current ? DSColor.ink : DSColor.muted)
        .frame(minHeight: density.metrics.control)
        .contentShape(Rectangle())
    }

    @ViewBuilder private func menuView(_ menu: DSNavMenu) -> some View {
        let trigger = HStack(spacing: DSSpace.s1) {
            itemLabel(menu.title, icon: menu.icon, current: menu.items.contains { $0.current })
            DSIconImage(icon: StrokeIcon.chevronDown, size: density.metrics.icon - 4).foregroundColor(DSColor.muted)
        }
        #if os(iOS) || os(macOS) || os(visionOS)
        if staticRendering {
            trigger
        } else {
            Menu {
                ForEach(menu.items) { item in
                    Button { item.activate(openURL) } label: {
                        Label {
                            Text(item.title)
                            if let detail = item.detail { Text(detail) }
                        } icon: {
                            if let icon = item.icon { icon.image }
                        }
                    }
                }
            } label: { trigger }
                .dsMenuTrigger()
                .fixedSize()
                .accessibilityLabel(Text(menu.title))
        }
        #else
        trigger
        #endif
    }
}

/// One footer item: words, or a link when it has a destination.
public struct DSFooterItem: Identifiable {
    public let id = UUID()
    let title: String
    let destination: URL?

    public init(_ title: String, destination: URL? = nil) {
        self.title = title
        self.destination = destination
    }
}

/// The end of a site-like screen: one hairline, then 12pt muted sans words at both ends, such as
/// `© 2026 Hugo Corta` at the start and GitHub and npm at the end. Never a list of pages.
public struct DSFooter: View {
    let leading: [DSFooterItem]
    let trailing: [DSFooterItem]
    @Environment(\.dsStaticRendering) private var staticRendering

    public init(_ leading: [DSFooterItem], trailing: [DSFooterItem] = []) {
        self.leading = leading
        self.trailing = trailing
    }

    public var body: some View {
        VStack(alignment: .leading, spacing: 0) {
            Rectangle().fill(DSColor.rule).frame(height: 1)
            HStack(alignment: .firstTextBaseline, spacing: DSSpace.s5) {
                group(leading)
                Spacer(minLength: DSSpace.s5)
                group(trailing)
            }
            .padding(.top, DSSpace.s5)
        }
        .accessibilityElement(children: .contain)
    }

    private func group(_ items: [DSFooterItem]) -> some View {
        HStack(alignment: .firstTextBaseline, spacing: DSSpace.s5) {
            ForEach(items) { item in
                if let destination = item.destination, !staticRendering {
                    Link(destination: destination) { DSText(item.title, variant: .label) }
                } else {
                    DSText(item.title, variant: .label)
                }
            }
        }
    }
}
