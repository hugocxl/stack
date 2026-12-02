import SwiftUI

// Displays: what an instrument shows, as opposed to what you touch. A screen is a square of the
// surface in a 1px rule, its type in mono and its marks in ink, with the one signal for what is
// live; a data table is rows of mono figures between 1px rules.

/// The colors of a screen: the surface and, for unlit marks, the edge.
public enum DSScreenTokens {
    /// The glass of the screen: the surface role.
    public static let glass = DSColorTokens.surface
    /// Unlit segments and dim marks: the edge role.
    public static let unlit = DSColorTokens.edge
}

extension DSColor {
    public static var screen: Color { DSScreenTokens.glass.color }
    public static var unlit: Color { DSScreenTokens.unlit.color }
}

/// Lit type is ink; unlit type is muted.
struct DSLit: ViewModifier {
    let lit: Bool

    func body(content: Content) -> some View {
        content.foregroundColor(lit ? DSColor.ink : DSColor.muted)
    }
}

extension View {
    /// Light this view's type or marks as on a screen.
    public func dsLit(_ lit: Bool = true) -> some View { modifier(DSLit(lit: lit)) }
}

/// A screen: a square of the surface in a 1px rule, readouts in mono and marks in ink. Use it for
/// live readouts, levels and status, never for forms.
public struct DSScreen<Content: View>: View {
    let content: Content
    @Environment(\.dsDensity) private var density

    public init(@ViewBuilder content: () -> Content) {
        self.content = content()
    }

    public var body: some View {
        VStack(alignment: .leading, spacing: density.metrics.unit) { content }
            .padding(density.metrics.unit)
            .frame(maxWidth: .infinity, alignment: .topLeading)
            .dsCard()
    }
}

/// The mode tabs along the top of a screen: the picked one in ink over a 1px ink underline, the
/// rest muted, over a 1px rule.
public struct DSScreenTabs<Value: Hashable>: View {
    let label: Text
    @Binding var selection: Value
    let options: [DSOption<Value>]
    @Environment(\.dsDensity) private var density
    @Environment(\.dsSounds) private var sounds

    public init(_ label: LocalizedStringKey, selection: Binding<Value>, options: [DSOption<Value>]) {
        self.label = Text(label)
        self._selection = selection
        self.options = options
    }

    public var body: some View {
        HStack(spacing: DSSpace.s4) {
            ForEach(options) { option in
                let picked = option.value == selection
                Button {
                    if sounds && !picked { DSSounds.shared.play(.mxMaster3) }
                    selection = option.value
                } label: {
                    option.title
                        .font(DSFont.of(.small, density))
                        .dsLit(picked)
                        .frame(height: density.metrics.control)
                        .overlay(alignment: .bottom) { if picked { Rectangle().fill(DSColor.ink).frame(height: 1) } }
                        .contentShape(Rectangle())
                }
                .buttonStyle(.plain)
                .accessibilityAddTraits(picked ? [.isButton, .isSelected] : .isButton)
            }
            Spacer(minLength: 0)
        }
        .overlay(alignment: .bottom) {
            Rectangle().fill(DSColor.rule).frame(height: 1)
        }
        .accessibilityElement(children: .contain)
        .accessibilityLabel(label)
    }
}

/// One live value on a screen: a muted sans label over the figure in mono.
public struct DSScreenReadout: View {
    let label: Text
    let value: String
    let unit: String?
    @Environment(\.dsDensity) private var density

    public init(_ label: LocalizedStringKey, value: String, unit: String? = nil) {
        self.label = Text(label)
        self.value = value
        self.unit = unit
    }

    public var body: some View {
        VStack(alignment: .leading, spacing: DSSpace.s1) {
            label.font(DSFont.of(.label, density)).foregroundColor(DSColor.muted)
            HStack(alignment: .firstTextBaseline, spacing: 2) {
                Text(value)
                    .font(DSFont.figure(density))
                    .monospacedDigit()
                    .lineLimit(1)
                    .minimumScaleFactor(0.6)
                if let unit {
                    Text(unit).font(DSFont.of(.index, density)).foregroundColor(DSColor.muted)
                }
            }
            .foregroundColor(DSColor.ink)
        }
        .frame(maxWidth: .infinity, alignment: .leading)
        .accessibilityElement(children: .combine)
    }
}

/// Levels over time as columns of square segments, in ink up to each value. The latest column
/// carries the signal.
public struct DSScreenBars: View {
    let values: [Double]
    let segments: Int
    let height: CGFloat?
    @Environment(\.dsDensity) private var density

    public init(values: [Double], segments: Int = 12, height: CGFloat? = nil) {
        self.values = values.map { min(1, max(0, $0)) }
        self.segments = max(2, segments)
        self.height = height
    }

    public var body: some View {
        HStack(alignment: .bottom, spacing: density == .regular ? 4 : 3) {
            ForEach(Array(values.enumerated()), id: \.offset) { column, value in
                let lit = Int((value * Double(segments)).rounded())
                let latest = column == values.count - 1
                VStack(spacing: 2) {
                    ForEach((0..<segments).reversed(), id: \.self) { index in
                        Rectangle()
                            .fill(index < lit ? (latest ? DSColor.accent : DSColor.ink) : DSColor.rule)
                    }
                }
            }
        }
        .frame(height: height ?? (density == .regular ? 96 : 64))
        .accessibilityElement(children: .ignore)
        .accessibilityLabel(Text("Levels"))
        .accessibilityValue(Text(values.map { "\(Int(($0 * 100).rounded()))%" }.joined(separator: ", ")))
    }
}

// MARK: - Data table

/// Rows people scan: a muted sans header, cells in mono, 1px rules between rows, and the active
/// row in ink with the signal's small tick before it, like a cursor.
public struct DSDataTable: View {
    let columns: [Text]
    let rows: [[String]]
    let active: Int?
    let onSelect: ((Int) -> Void)?
    @Environment(\.dsDensity) private var density

    /// - Parameters:
    ///   - active: the row the instrument is on (playing, rendering, focused). Its words light.
    public init(columns: [LocalizedStringKey], rows: [[String]], active: Int? = nil, onSelect: ((Int) -> Void)? = nil) {
        self.columns = columns.map { Text($0) }
        self.rows = rows
        self.active = active
        self.onSelect = onSelect
    }

    public var body: some View {
        let metrics = density.metrics
        let mark: CGFloat = density == .regular ? 16 : 12
        VStack(alignment: .leading, spacing: 0) {
            HStack(spacing: DSSpace.s3) {
                ForEach(Array(columns.enumerated()), id: \.offset) { index, column in
                    column.font(DSFont.of(.label, density)).foregroundColor(DSColor.muted)
                        .frame(maxWidth: .infinity, alignment: index == columns.count - 1 && columns.count > 2 ? .trailing : .leading)
                }
            }
            .padding(.horizontal, mark + DSSpace.s1)
            .frame(height: metrics.control)
            .overlay(alignment: .bottom) { DSDivider() }
            ForEach(Array(rows.enumerated()), id: \.offset) { index, row in
                let isActive = index == active
                let line = HStack(spacing: DSSpace.s3) {
                    ForEach(Array(row.enumerated()), id: \.offset) { cell, value in
                        Text(value).font(DSFont.of(.code, density)).monospacedDigit().lineLimit(1)
                            .frame(maxWidth: .infinity, alignment: cell == row.count - 1 && row.count > 2 ? .trailing : .leading)
                    }
                }
                .foregroundColor(isActive || active == nil ? DSColor.ink : DSColor.muted)
                .padding(.horizontal, mark + DSSpace.s1)
                .frame(height: metrics.control)
                .background(isActive ? DSColor.raised : .clear)
                .overlay(alignment: .leading) {
                    if isActive { Rectangle().fill(DSColor.accent).frame(width: density.metrics.dot, height: density.metrics.dot).padding(.leading, (mark - density.metrics.dot) / 2 + DSSpace.s1 / 2) }
                }
                .overlay(alignment: .bottom) { if index < rows.count - 1 { DSDivider() } }
                .contentShape(Rectangle())
                .accessibilityElement(children: .combine)
                .accessibilityAddTraits(isActive ? .isSelected : [])
                if let onSelect {
                    Button { onSelect(index) } label: { line }.buttonStyle(.plain)
                } else {
                    line
                }
            }
        }
        .overlay(Rectangle().strokeBorder(DSColor.rule, lineWidth: 1))
    }
}

// MARK: - Drum

/// A drum select, like a hardware roller: the options in a short mono column, the picked one in
/// ink between two small ticks, the others fading away from it. Drag or scroll to turn it, click a
/// neighbour to pick it, or use the arrow keys.
public struct DSDrum<Value: Hashable>: View {
    let label: Text
    @Binding var selection: Value
    let options: [DSOption<Value>]
    let visible: Int
    @State private var dragStart: Int?
    @Environment(\.dsDensity) private var density
    @Environment(\.dsSounds) private var sounds
    @Environment(\.isEnabled) private var isEnabled

    /// `visible` is the rows on show, odd: 3 or 5.
    public init(_ label: LocalizedStringKey, selection: Binding<Value>, options: [DSOption<Value>], visible: Int = 5) {
        self.label = Text(label)
        self._selection = selection
        self.options = options
        self.visible = max(3, visible | 1)
    }

    private var index: Int { options.firstIndex { $0.value == selection } ?? 0 }

    private func pick(_ next: Int) {
        let clamped = min(options.count - 1, max(0, next))
        guard clamped != index, options.indices.contains(clamped) else { return }
        if sounds { DSSounds.shared.play(.hi75Knob) }
        selection = options[clamped].value
    }

    public var body: some View {
        let row = density == .regular ? density.metrics.control * 0.7 : 20
        let half = visible / 2
        let markWidth: CGFloat = density == .regular ? 16 : 12
        VStack(spacing: 0) {
            ForEach(-half...half, id: \.self) { offset in
                let position = index + offset
                Group {
                    if options.indices.contains(position) {
                        let picked = offset == 0
                        Button { pick(position) } label: {
                            options[position].title
                                .font(DSFont.of(.code, density)).monospacedDigit()
                                .foregroundColor(picked ? DSColor.ink : DSColor.muted)
                                .opacity(picked ? 1 : max(0.25, 1 - Double(abs(offset)) * 0.35))
                                .scaleEffect(picked ? 1 : 1 - CGFloat(abs(offset)) * 0.06)
                                .frame(maxWidth: .infinity)
                                .frame(height: row)
                                .contentShape(Rectangle())
                        }
                        .buttonStyle(.plain)
                    } else {
                        Color.clear.frame(height: row)
                    }
                }
            }
        }
        .overlay {
            HStack {
                Rectangle().fill(DSColor.ink).frame(width: markWidth, height: 1)
                Spacer()
                Rectangle().fill(DSColor.ink).frame(width: markWidth, height: 1)
            }
            .padding(.horizontal, DSSpace.s2)
            .allowsHitTesting(false)
        }
        .padding(.vertical, DSSpace.s1)
        .dsInset(Rectangle())
        .clipped()
        .contentShape(Rectangle())
        .gesture(
            DragGesture(minimumDistance: 4)
                .onChanged { drag in
                    let start = dragStart ?? index
                    if dragStart == nil { dragStart = start }
                    pick(start - Int((drag.translation.height / row).rounded()))
                }
                .onEnded { _ in dragStart = nil }
        )
        .opacity(isEnabled ? 1 : 0.4)
        .animation(.easeOut(duration: 0.12), value: index)
        #if os(macOS)
        .focusable()
        .onMoveCommand { direction in
            if direction == .up { pick(index - 1) }
            if direction == .down { pick(index + 1) }
        }
        #endif
        .accessibilityElement(children: .ignore)
        .accessibilityLabel(label)
        .accessibilityValue(options.indices.contains(index) ? options[index].title : Text(""))
        .accessibilityAdjustableAction { direction in
            switch direction {
            case .increment: pick(index + 1)
            case .decrement: pick(index - 1)
            @unknown default: break
            }
        }
    }
}
