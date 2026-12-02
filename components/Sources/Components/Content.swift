import SwiftUI
#if canImport(UIKit)
import UIKit
#elseif canImport(AppKit)
import AppKit
#endif

/// The name of the screen in the serif, with an optional muted byline.
public struct DSTitle: View {
    let title: String
    let byline: String?

    public init(_ title: String, byline: String? = nil) {
        self.title = title
        self.byline = byline
    }

    public var body: some View {
        VStack(alignment: .leading, spacing: 0) {
            // A title fits on one line; long names give way in the middle.
            DSText(title, variant: .title).lineLimit(1).truncationMode(.middle)
                .accessibilityAddTraits(.isHeader)
            if let byline { DSText(byline, variant: .title, tone: .muted).lineLimit(1).truncationMode(.middle) }
        }
        .frame(maxWidth: .infinity, alignment: .leading)
    }
}

/// An action of the hero: its words and what it does.
public struct DSHeroAction {
    let title: String
    let action: () -> Void

    public init(_ title: String, action: @escaping () -> Void) {
        self.title = title
        self.action = action
    }
}

/// The hero's headline: one sentence in the serif at display size. An `accent` phrase, or a
/// closing period, is set in muted grey after it.
struct DSHeroHeadline: View {
    let sentence: String
    let accent: String?
    @Environment(\.dsDensity) private var density

    var body: some View {
        let variant = DSTextVariant.display
        var text: Text
        if let accent {
            text = Text(sentence).foregroundColor(DSColor.ink) + Text(" ") + Text(accent).foregroundColor(DSColor.muted)
        } else if sentence.hasSuffix(".") {
            text = Text(String(sentence.dropLast())).foregroundColor(DSColor.ink) + Text(".").foregroundColor(DSColor.muted)
        } else {
            text = Text(sentence).foregroundColor(DSColor.ink)
        }
        return text
            .font(variant.font(density))
            .tracking(variant.tracking(density))
            .lineSpacing(variant.lineSpacing(density))
            .fixedSize(horizontal: false, vertical: true)
            .frame(maxWidth: .infinity, alignment: .leading)
            .accessibilityAddTraits(.isHeader)
    }
}

/// Opens a home or welcome screen, on the leading edge: an optional mono eyebrow, one huge
/// serif headline (an `accent` phrase or a closing period in muted grey), a full-width hairline,
/// then a muted sans subhead with the actions or a command chip after it.
public struct DSHero: View {
    let headline: String
    let accent: String?
    let eyebrow: String?
    let subhead: String?
    let primary: DSHeroAction?
    let secondary: DSHeroAction?
    let command: String?
    @Environment(\.dsDensity) private var density

    /// `command` adds a command chip people copy, such as `pnpm add @hugocxl/components`.
    public init(_ headline: String, accent: String? = nil, eyebrow: String? = nil, subhead: String? = nil, primary: DSHeroAction? = nil, secondary: DSHeroAction? = nil, command: String? = nil) {
        self.headline = headline
        self.accent = accent
        self.eyebrow = eyebrow
        self.subhead = subhead
        self.primary = primary
        self.secondary = secondary
        self.command = command
    }

    public var body: some View {
        VStack(alignment: .leading, spacing: 0) {
            if let eyebrow {
                DSText(eyebrow, variant: .index).padding(.bottom, DSSpace.s5)
            }
            DSHeroHeadline(sentence: headline, accent: accent)
            if subhead != nil || primary != nil || secondary != nil || command != nil {
                DSDivider().padding(.top, DSSpace.s6)
                VStack(alignment: .leading, spacing: DSSpace.s5) {
                    if let subhead {
                        DSText(subhead, variant: .small, tone: .muted).frame(maxWidth: 340, alignment: .leading)
                    }
                    if primary != nil || secondary != nil {
                        HStack(spacing: DSSpace.s3) {
                            if let primary { DSButton(primary.title, arrow: true, action: primary.action) }
                            if let secondary { DSButton(secondary.title, variant: .secondary, action: secondary.action) }
                        }
                    }
                    if let command { DSCommand(command) }
                }
                .padding(.top, DSSpace.s5)
            }
        }
        .frame(maxWidth: .infinity, alignment: .leading)
    }
}

/// The statement became the hero in design system 0.3. This draws the hero's headline alone.
@available(*, deprecated, message: "The statement became the hero in design system 0.3; use DSHero.")
public struct DSStatement: View {
    let sentence: String
    let accent: String?

    public init(_ sentence: String, accent: String? = nil) {
        self.sentence = sentence
        self.accent = accent
    }

    public var body: some View {
        DSHeroHeadline(sentence: sentence, accent: accent)
    }
}

/// A command people copy, as a chip: the surface in a square 1px edge, a faint `$`, the command
/// in mono ink (500), a blinking block caret and an icon-only copy button. Only the command is
/// copied.
public struct DSCommand: View {
    let command: String
    let prompt: String?
    let caret: Bool
    let copyable: Bool
    let copyLabel: String
    @State private var copied = false
    @State private var hovered = false
    @Environment(\.dsDensity) private var density
    @Environment(\.dsStaticRendering) private var staticRendering
    @Environment(\.accessibilityReduceMotion) private var reduceMotion

    /// `prompt` is the faint mark before the command (nil for none); `caret` the blinking block
    /// after it; `copyable` the copy button, named `copyLabel`.
    public init(_ command: String, prompt: String? = "$", caret: Bool = true, copyable: Bool = true, copyLabel: String = "Copy the command") {
        self.command = command
        self.prompt = prompt
        self.caret = caret
        self.copyable = copyable
        self.copyLabel = copyLabel
    }

    public var body: some View {
        let metrics = density.metrics
        HStack(spacing: DSSpace.s3) {
            HStack(spacing: DSSpace.s2) {
                if let prompt { Text(prompt).font(DSFont.code(density)).foregroundColor(DSColor.faint).accessibilityHidden(true) }
                Text(command).font(DSFont.command(density)).foregroundColor(DSColor.ink).lineLimit(1)
                    .fixedSize(horizontal: true, vertical: false)
                if caret { caretView }
            }
            #if os(iOS) || os(macOS) || os(visionOS)
            if copyable {
                Button(action: copy) {
                    DSIconImage(icon: copied ? StrokeIcon.copyCheck : StrokeIcon.copy, size: metrics.icon - 2)
                        .foregroundColor(copied || hovered ? DSColor.ink : DSColor.muted)
                        .frame(width: metrics.icon + DSSpace.s2, height: metrics.control)
                        .contentShape(Rectangle())
                }
                .buttonStyle(.plain)
                .onHover { hovered = $0 }
                .accessibilityLabel(Text(copied ? "Copied" : copyLabel))
                .help(Text(copyLabel))
            }
            #endif
        }
        .padding(.leading, metrics.inset)
        .padding(.trailing, copyable ? DSSpace.s2 : metrics.inset)
        .frame(height: metrics.control)
        .background(DSColor.surface)
        .overlay(Rectangle().strokeBorder(DSColor.edge, lineWidth: 1))
        .accessibilityElement(children: .contain)
        .accessibilityLabel(Text(command))
    }

    /// The block caret, blinking once a second in steps; still when motion is reduced.
    @ViewBuilder private var caretView: some View {
        let block = Text("\u{258C}").font(DSFont.code(density)).foregroundColor(DSColor.muted).accessibilityHidden(true)
        if staticRendering || reduceMotion {
            block
        } else {
            TimelineView(.periodic(from: .now, by: 0.5)) { context in
                block.opacity(Int(context.date.timeIntervalSinceReferenceDate * 2) % 2 == 0 ? 1 : 0)
            }
        }
    }

    private func copy() {
        DSPasteboard.copy(command)
        copied = true
        DispatchQueue.main.asyncAfter(deadline: .now() + 1.6) { copied = false }
    }
}

/// Puts words on the system pasteboard.
enum DSPasteboard {
    static func copy(_ string: String) {
        #if os(iOS) || os(visionOS)
        UIPasteboard.general.string = string
        #elseif os(macOS)
        NSPasteboard.general.clearContents()
        NSPasteboard.general.setString(string, forType: .string)
        #endif
    }
}

/// One to three labels under the title: status tags, version, date.
public struct DSMeta: View {
    /// A status (dot and label) or plain text.
    public enum Item: Hashable, Sendable {
        case status(String, DSTone)
        case text(String)
    }

    let items: [Item]

    public init(_ items: [Item]) { self.items = items }

    public var body: some View {
        HStack(spacing: DSSpace.s5) {
            ForEach(Array(items.enumerated()), id: \.offset) { _, item in
                switch item {
                case let .status(title, tone): DSStatus(title, tone: tone)
                case let .text(title): DSText(title, variant: .label)
                }
            }
        }
        .padding(.top, DSSpace.s6)
        .frame(maxWidth: .infinity, alignment: .leading)
    }
}

/// A section: an optional mono index (`02 · Think`), a serif heading, an optional serif lead in
/// muted grey (its emphasis in ink), then the content.
public struct DSSection<Content: View>: View {
    let heading: String?
    let index: String?
    let lead: Text?
    let content: Content
    @Environment(\.dsDensity) private var density

    public init(_ heading: String? = nil, index: String? = nil, lead: Text? = nil, @ViewBuilder content: () -> Content) {
        self.heading = heading
        self.index = index
        self.lead = lead
        self.content = content()
    }

    public var body: some View {
        let metrics = density.metrics
        VStack(alignment: .leading, spacing: metrics.unit) {
            if let index { DSText(index, variant: .index) }
            if let heading {
                DSText(heading, variant: density == .regular ? .heading : .label, tone: density == .regular ? .ink : .muted)
                    .accessibilityAddTraits(.isHeader)
            }
            if let lead { DSText(lead, variant: .lead).padding(.bottom, DSSpace.s2) }
            VStack(alignment: .leading, spacing: metrics.stack) { content }
        }
        .padding(.top, metrics.section)
        .frame(maxWidth: .infinity, alignment: .leading)
    }
}

/// A 1px hairline between groups: across, or upright between columns.
public struct DSDivider: View {
    let axis: Axis

    public init(_ axis: Axis = .horizontal) { self.axis = axis }

    public var body: some View {
        Rectangle().fill(DSColor.rule)
            .frame(width: axis == .vertical ? 1 : nil, height: axis == .horizontal ? 1 : nil)
            .accessibilityHidden(true)
    }
}

/// Code or commands in mono on a square surface in a 1px rule, with a mono label and a copy
/// button at the top.
public struct DSCodeBlock: View {
    let code: String
    let label: String?
    @State private var copied = false
    @Environment(\.dsStaticRendering) private var staticRendering
    @Environment(\.dsDensity) private var density

    public init(_ code: String, label: String? = nil) {
        self.code = code
        self.label = label
    }

    public var body: some View {
        VStack(alignment: .leading, spacing: 0) {
            HStack(spacing: DSSpace.s2) {
                if let label { DSText(label, variant: .index) }
                Spacer(minLength: 0)
                #if os(iOS) || os(macOS) || os(visionOS)
                Button(action: copy) {
                    HStack(spacing: DSSpace.s1) {
                        DSIconImage(icon: copied ? StrokeIcon.check : StrokeIcon.copy, size: density.metrics.icon - 4)
                        Text(copied ? "Copied" : "Copy").font(DSTextVariant.index.font(density))
                    }
                    .foregroundColor(copied ? DSColor.ink : DSColor.muted)
                    .frame(height: density.metrics.control)
                    .contentShape(Rectangle())
                }
                .buttonStyle(.plain)
                .accessibilityLabel(Text(copied ? "Copied" : "Copy the code"))
                #endif
            }
            .padding(.horizontal, DSSpace.s4)
            .overlay(alignment: .bottom) { DSDivider() }
            if staticRendering {
                codeText
            } else {
                ScrollView(.horizontal, showsIndicators: false) { selectable(codeText) }
            }
        }
        .frame(maxWidth: .infinity, alignment: .leading)
        .dsCard()
    }

    private var codeText: some View {
        Text(code).font(DSFont.code(density)).lineSpacing(DSTextVariant.code.lineSpacing(density)).foregroundColor(DSColor.ink)
            .fixedSize(horizontal: true, vertical: true)
            .padding(DSSpace.s4)
    }

    @ViewBuilder private func selectable(_ text: some View) -> some View {
        #if os(iOS) || os(macOS) || os(visionOS)
        text.textSelection(.enabled)
        #else
        text
        #endif
    }

    private func copy() {
        DSPasteboard.copy(code)
        copied = true
        DispatchQueue.main.asyncAfter(deadline: .now() + 1.6) { copied = false }
    }
}

/// One row of a list.
public struct DSListItem: Identifiable {
    public let id = UUID()
    /// The row's number or short label, in mono, such as `3.1`.
    public let label: String?
    public let title: String
    public let description: String?
    /// A tag at the row's end: a dot and a muted label.
    public let trailing: String?
    public let action: (() -> Void)?

    public init(_ title: String, label: String? = nil, description: String? = nil, trailing: String? = nil, action: (() -> Void)? = nil) {
        self.label = label
        self.title = title
        self.description = description
        self.trailing = trailing
        self.action = action
    }
}

/// Numbered rows between 1px rules that people scan: a mono number, a serif name (with a `→`
/// when it goes somewhere), a muted sans description and a tag at the end.
public struct DSList: View {
    let items: [DSListItem]
    @Environment(\.dsDensity) private var density
    #if os(iOS)
    @Environment(\.horizontalSizeClass) private var sizeClass
    private var stacked: Bool { sizeClass == .compact }
    #else
    private let stacked = false
    #endif

    public init(_ items: [DSListItem]) { self.items = items }

    public var body: some View {
        let labels = items.contains { $0.label != nil }
        VStack(spacing: 0) {
            ForEach(items) { item in
                DSDivider()
                if let action = item.action {
                    Button(action: action) { row(item, labels: labels) }.buttonStyle(.plain)
                } else {
                    row(item, labels: labels)
                }
            }
            DSDivider()
        }
    }

    private func row(_ item: DSListItem, labels: Bool) -> some View {
        HStack(alignment: .firstTextBaseline, spacing: DSSpace.s5) {
            if labels && !stacked {
                DSText(item.label ?? "", variant: .index).frame(width: density == .regular ? 40 : 32, alignment: .leading)
            }
            VStack(alignment: .leading, spacing: DSSpace.s2) {
                if labels && stacked, let label = item.label { DSText(label, variant: .index) }
                DSText(item.action != nil ? Text(item.title) + Text(verbatim: " →").font(DSFont.of(.small, density)) : Text(item.title), variant: .heading)
                if let description = item.description { DSText(description, variant: .small, tone: .muted) }
            }
            .frame(maxWidth: .infinity, alignment: .leading)
            if let trailing = item.trailing { DSStatus(trailing, tone: .ink) }
        }
        .padding(.vertical, density == .regular ? DSSpace.s5 : DSSpace.s3)
        .contentShape(Rectangle())
        .accessibilityElement(children: .combine)
    }
}

/// One vector or screenshot on a square surface in a 1px rule at 3:2, with a mono Fig. caption.
public struct DSFigure: View {
    let image: Image
    let isVector: Bool
    let caption: String?
    let accessibilityTitle: String

    /// A vector from @hugocxl/vectors, in ink.
    public init(_ vector: any VectorResource, caption: String? = nil, title: String) {
        self.image = vector.image
        self.isVector = true
        self.caption = caption
        self.accessibilityTitle = title
    }

    /// A product screenshot, described for assistive technology.
    public init(image: Image, caption: String? = nil, alt: String) {
        self.image = image
        self.isVector = false
        self.caption = caption
        self.accessibilityTitle = alt
    }

    public var body: some View {
        VStack(alignment: .leading, spacing: DSSpace.s3) {
            ZStack {
                DSColor.surface
                if isVector {
                    GeometryReader { proxy in
                        image.resizable().scaledToFit()
                            .foregroundColor(DSColor.ink)
                            .frame(width: proxy.size.width * 0.92, height: proxy.size.height * 0.82)
                            .frame(maxWidth: .infinity, maxHeight: .infinity)
                    }
                } else {
                    image.resizable().scaledToFill()
                }
            }
            .aspectRatio(3 / 2, contentMode: .fit)
            .clipped()
            .overlay(Rectangle().strokeBorder(DSColor.rule, lineWidth: 1))
            .accessibilityElement()
            .accessibilityLabel(Text(accessibilityTitle))
            .accessibilityAddTraits(.isImage)
            if let caption { DSText(caption, variant: .index) }
        }
    }
}

/// One item of a figure grid.
public struct DSFigureGridItem: Identifiable {
    public let id = UUID()
    public let label: String?
    public let vector: any VectorResource
    public let title: String
    public let text: String?

    public init(_ title: String, vector: any VectorResource, label: String? = nil, text: String? = nil) {
        self.title = title
        self.vector = vector
        self.label = label
        self.text = text
    }
}

/// Two to four vectors in a cell grid with shared 1px borders and no gaps; stacked on compact
/// widths.
public struct DSFigureGrid: View {
    let items: [DSFigureGridItem]
    #if os(iOS)
    @Environment(\.horizontalSizeClass) private var sizeClass
    private var stacked: Bool { sizeClass == .compact }
    #else
    private let stacked = false
    #endif

    public init(_ items: [DSFigureGridItem]) { self.items = items }

    public var body: some View {
        Group {
            if stacked {
                VStack(alignment: .leading, spacing: 0) {
                    ForEach(Array(items.enumerated()), id: \.element.id) { index, item in
                        if index > 0 { DSDivider() }
                        cell(item, index: index)
                    }
                }
            } else {
                HStack(alignment: .top, spacing: 0) {
                    ForEach(Array(items.enumerated()), id: \.element.id) { index, item in
                        if index > 0 { DSDivider(.vertical) }
                        cell(item, index: index)
                    }
                }
                .fixedSize(horizontal: false, vertical: true)
            }
        }
        .background(DSColor.surface)
        .overlay(Rectangle().strokeBorder(DSColor.rule, lineWidth: 1))
    }

    private func cell(_ item: DSFigureGridItem, index: Int) -> some View {
        VStack(alignment: .leading, spacing: 0) {
            DSText(item.label ?? "Fig 0.\(index + 1)", variant: .index)
            item.vector.image.resizable().scaledToFit()
                .foregroundColor(DSColor.ink)
                .padding(.vertical, DSSpace.s5)
                .accessibilityLabel(Text(item.title))
            Spacer(minLength: 0)
            DSText(item.title, variant: .heading)
            if let text = item.text { DSText(text, variant: .small, tone: .muted).padding(.top, DSSpace.s2) }
        }
        .padding(DSSpace.s5)
        .frame(maxWidth: .infinity, alignment: .leading)
    }
}

/// A specification list, as on a product sheet: a muted sans label beside its value in mono, one
/// fact per row, between 1px rules. For details people check, not settings they change.
public struct DSSpecList: View {
    public struct Item: Identifiable {
        public let id = UUID()
        public let label: Text
        public let value: Text

        public init(_ label: LocalizedStringKey, value: String) {
            self.label = Text(label)
            self.value = Text(verbatim: value)
        }

        public init(label: Text, value: Text) {
            self.label = label
            self.value = value
        }
    }

    let items: [Item]
    @Environment(\.dsDensity) private var density

    public init(_ items: [Item]) { self.items = items }

    public var body: some View {
        VStack(spacing: 0) {
            ForEach(items) { item in
                HStack(alignment: .firstTextBaseline, spacing: density.metrics.gap) {
                    item.label
                        .font(DSFont.of(.label, density))
                        .foregroundColor(DSColor.muted)
                        .lineLimit(1)
                        .frame(maxWidth: .infinity, alignment: .leading)
                    item.value
                        .font(DSFont.of(.code, density))
                        .foregroundColor(DSColor.ink)
                        .multilineTextAlignment(.trailing)
                        .frame(maxWidth: .infinity, alignment: .trailing)
                }
                .padding(.vertical, density.metrics.unit)
                .frame(minHeight: density.metrics.control)
                .overlay(alignment: .bottom) { DSDivider() }
                .accessibilityElement(children: .combine)
            }
        }
    }
}
