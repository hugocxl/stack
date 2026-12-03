import CoreText
import Foundation
import SwiftUI
import XCTest
@testable import Components

final class ComponentsTests: XCTestCase {
    private var recipesDirectory: URL {
        URL(fileURLWithPath: #filePath).deletingLastPathComponent().appendingPathComponent("../../recipes").standardized
    }

    func testFontsRegister() throws {
        XCTAssertTrue(DSFonts.register())
        #if canImport(UIKit)
        XCTAssertEqual(UIFont(name: DSFonts.postScriptName, size: 17)?.familyName, DSFonts.familyName)
        #elseif canImport(AppKit)
        XCTAssertEqual(NSFont(name: DSFonts.postScriptName, size: 17)?.familyName, DSFonts.familyName)
        #endif
        XCTAssertEqual(DSFonts.familyName, "Hedvig Letters Sans")
        for face in DSFace.allCases {
            XCTAssertEqual(CTFontCopyFamilyName(DSFonts.ctFont(face, size: 16)) as String, face.familyName, face.rawValue)
        }
        XCTAssertEqual(CTFontCopyFamilyName(DSFonts.ctFont(.mono, size: 16, italic: true)) as String, "JetBrains Mono")
        XCTAssertTrue(CTFontGetSymbolicTraits(DSFonts.ctFont(.mono, size: 16, italic: true)).contains(.traitItalic))
        XCTAssertEqual([DSFontTokens.serif, DSFontTokens.sans, DSFontTokens.mono], ["Hedvig Letters Serif", "Hedvig Letters Sans", "JetBrains Mono"])
    }

    /// Serif speaks, sans explains, mono labels; every style is the one weight, 400.
    func testStylesUseTheirFacesAtOneWeight() {
        let faces: [DSTextVariant: DSFace] = [
            .display: .serif, .title: .serif, .lead: .serif, .heading: .serif, .quote: .serif,
            .reading: .sans, .small: .sans, .label: .sans, .control: .sans,
            .code: .mono, .index: .mono,
        ]
        for variant in DSTextVariant.allCases {
            XCTAssertEqual(variant.face, faces[variant], variant.rawValue)
            XCTAssertEqual(variant.weight, 400, variant.rawValue)
            let font = DSFonts.ctFont(variant.face, size: variant.size, weight: variant.weight)
            XCTAssertEqual(CTFontCopyFamilyName(font) as String, variant.face.familyName, variant.rawValue)
            XCTAssertFalse(CTFontGetSymbolicTraits(font).contains(.traitBold), variant.rawValue)
        }
        // The serif's optical size follows the point size, within its 12–24 axis.
        let opsz = 0x6F70_737A
        XCTAssertEqual((CTFontCopyVariation(DSFonts.ctFont(.serif, size: 52)) as? [Int: Double])?[opsz] ?? 24, 24)
        XCTAssertEqual((CTFontCopyVariation(DSFonts.ctFont(.serif, size: 14)) as? [Int: Double])?[opsz], 14)
        // Mono alone goes heavier, for a command people copy.
        let wght = 0x7767_6874
        XCTAssertEqual((CTFontCopyVariation(DSFonts.ctFont(.mono, size: 14, weight: 500)) as? [Int: Double])?[wght], 500)
    }

    /// Labels are sentence case without tracking; mono is the code style.
    func testLabelsAreSentenceCaseAndMonoIsCode() {
        XCTAssertEqual(DSTextVariant.label.tracking(.regular), 0)
        XCTAssertEqual(DSTextVariant.mono, .code)
        XCTAssertFalse(DSTextVariant.allCases.map(\.rawValue).contains("mono"))
        XCTAssertEqual(DSTextVariant.label.defaultTone, .muted)
        XCTAssertEqual(DSTextVariant.index.defaultTone, .muted)
        XCTAssertEqual(DSTextVariant.lead.defaultTone, .muted)
    }

    /// Night is the default: `dsTheme()` asks for the dark appearance unless the app says otherwise.
    @MainActor
    func testNightIsTheDefaultAppearance() {
        XCTAssertEqual(DSTheme().appearance, .dark)
        XCTAssertEqual(DSAppearance.night, .dark)
        XCTAssertEqual(DSAppearance.paper, .light)
        XCTAssertNil(DSAppearance.system.colorScheme)
    }

    /// Night (dark) and Paper (light) come from the design system's :root and
    /// :root[data-theme=light] blocks; everything is square.
    func testTokensDecode() {
        XCTAssertEqual(DSColorTokens.canvas.dark, 0x0D0D0DFF)
        XCTAssertEqual(DSColorTokens.canvas.light, 0xFAFAFAFF)
        XCTAssertEqual(DSColorTokens.ink.dark, 0xFAFAFAFF)
        XCTAssertEqual(DSColorTokens.rule.dark, 0x1D1D1DFF)
        XCTAssertEqual(DSColorTokens.accent.dark, 0xF5C518FF)
        XCTAssertEqual(DSColorTokens.action.dark, 0xFAFAFAFF)
        XCTAssertEqual(DSColorTokens.onAction.dark, 0x171717FF)
        XCTAssertEqual(DSColorTokens.action.light, 0x0D0D0DFF)
        XCTAssertEqual(DSSpace.s5, 24)
        XCTAssertEqual(DSRadius.control, 0)
        XCTAssertEqual(DSRadius.field, 0)
        XCTAssertEqual(DSRadius.media, 0)
        XCTAssertEqual(DSRadius.pill, 999)
        XCTAssertEqual(DSLayout.target, 36)
        XCTAssertEqual(DSLayout.index, 208)
        XCTAssertEqual(DSTypeSize.display.max, 148)
        XCTAssertEqual(DSLeading.display, 0.98)
        XCTAssertEqual(DSTracking.title, -0.015)
    }

    /// Compact keeps every role and face and only steps sizes down.
    func testCompactDensityScalesTypeAndTargets() {
        XCTAssertEqual(DSTextVariant.reading.size(.regular), 16)
        XCTAssertEqual(DSTextVariant.reading.size(.compact), 13)
        XCTAssertEqual(DSTextVariant.title.size(.regular), 36)
        XCTAssertEqual(DSTextVariant.heading.size(.regular), 24)
        XCTAssertEqual(DSTextVariant.label.size(.regular), 12)
        XCTAssertEqual(DSTextVariant.reading.size, DSTextVariant.reading.size(.regular))
        XCTAssertEqual(DSDensity.regular.metrics.target, 44)
        XCTAssertEqual(DSDensity.compact.metrics.target, 28)
        for variant in DSTextVariant.allCases {
            XCTAssertLessThanOrEqual(variant.size(.compact), variant.size(.regular), variant.rawValue)
            for density in DSDensity.allCases {
                XCTAssertLessThanOrEqual(variant.size(density), DSTextVariant.display.size(density), "nothing is larger than the display")
            }
        }
        XCTAssertEqual(DSTextVariant.label.tracking(.compact), 0)
        XCTAssertLessThan(DSTextVariant.display.tracking, 0)
    }

    /// Spacing in compact comes from the token scale, never free numbers.
    /// One spacing unit lays out everything: padding, gaps and the space between sections.
    func testEveryLayoutSpacingIsTheUnit() {
        let steps: Set<CGFloat> = [DSSpace.s1, DSSpace.s2, DSSpace.s3, DSSpace.s4, DSSpace.s5, DSSpace.s6, DSSpace.s7]
        for density in DSDensity.allCases {
            let m = density.metrics
            XCTAssertTrue(steps.contains(m.unit), "\(m.unit) at \(density) is not a spacing token")
            for value in [m.gap, m.inset, m.labelGap, m.stack, m.section] {
                XCTAssertEqual(value, m.unit, "a layout spacing at \(density) is not the unit")
            }
            // Rows meet on a hairline; they never add space between them.
            XCTAssertEqual(m.row, 0)
        }
        XCTAssertEqual(DSDensity.compact.metrics.unit, 12)
        XCTAssertEqual(DSDensity.regular.metrics.unit, 16)
    }

    /// The bar holds at most three items; more go in its menu. The statement still compiles as
    /// a deprecated alias of the hero's headline.
    @MainActor @available(*, deprecated)
    func testMastheadHoldsThreeItemsAndStatementStillCompiles() {
        let items = (1...4).map { DSNavItem("Item \($0)") {} }
        XCTAssertEqual(DSMasthead("Fieldwork", items: items).items.count, 3)
        _ = DSStatement("Field notes for teams that ship", accent: "every day.").body
        XCTAssertGreaterThan(DSFont.displaySize(.regular), DSTextVariant.title.size(.regular), "the hero's headline is the one text larger than the title")
    }

    func testOptionsAcceptLocalizedAndVerbatimLabels() {
        let localized = DSOption("a", label: "Day")
        let verbatim = DSOption("b", label: String("Week"))
        XCTAssertEqual([localized.id, verbatim.id], ["a", "b"])
    }

    func testSoundsAreOffUnlessTheAppTurnsThemOn() {
        XCTAssertFalse(EnvironmentValues().dsSounds)
        XCTAssertEqual(EnvironmentValues().dsDensity, .regular)
    }

    /// Every single-line control is exactly the control height at both densities, so a row of
    /// mixed controls lines up.
    @MainActor
    func testEveryControlIsTheControlHeight() throws {
        #if os(macOS)
        func height(_ view: some View, _ density: DSDensity) -> CGFloat {
            let host = NSHostingController(rootView: view.dsTheme().dsDensity(density).environment(\.dsStaticRendering, true))
            return host.sizeThatFits(in: CGSize(width: 320, height: 400)).height
        }
        let controls: [(String, AnyView)] = [
            ("button", AnyView(DSButton("Export") {})),
            ("secondary button", AnyView(DSButton("Cancel", variant: .secondary) {})),
            ("icon button", AnyView(DSIconButton(StrokeIcon.close, label: "Close") {})),
            ("select", AnyView(DSSelect("Rate", selection: .constant(1), options: [DSOption(1, label: "48 kHz")], labelPlacement: .hidden))),
            ("text field", AnyView(DSTextField("Name", text: .constant("Sunrise"), labelPlacement: .hidden))),
            ("search field", AnyView(DSSearchField("Search", text: .constant("")))),
            ("segmented control", AnyView(DSSegmentedControl("Mode", selection: .constant(0), options: [DSOption(0, label: "A"), DSOption(1, label: "B")]))),
            ("slider", AnyView(DSSlider(value: .constant(40), ticks: 0))),
            ("switch", AnyView(DSSwitch("Sounds", isOn: .constant(true)))),
            ("checkbox", AnyView(DSCheckbox("Loop", isOn: .constant(false)))),
            ("menu", AnyView(DSMenu("Sort") { Button("Name") {} })),
            ("command", AnyView(DSCommand("pnpm add @hugocxl/components"))),
        ]
        for density in DSDensity.allCases {
            for (name, view) in controls {
                XCTAssertEqual(height(view, density), density.metrics.control, accuracy: 0.5, "\(name) at \(density)")
            }
        }
        #endif
    }

    /// Every recipe with a Swift implementation has a specimen in the gallery, in the same set.
    func testGalleryCoversEverySwiftRecipe() throws {
        let files = try FileManager.default.contentsOfDirectory(at: recipesDirectory, includingPropertiesForKeys: nil)
            .filter { $0.pathExtension == "json" }
        var swiftRecipes: Set<String> = []
        for file in files {
            let json = try JSONSerialization.jsonObject(with: Data(contentsOf: file)) as! [String: Any]
            let platforms = json["platforms"] as! [String: Any]
            if platforms["swift"] is String { swiftRecipes.insert(json["name"] as! String) }
        }
        XCTAssertFalse(swiftRecipes.isEmpty)
        XCTAssertEqual(Set(DSGallery.recipes), swiftRecipes)
    }

    @MainActor
    func testSpecimensRender() throws {
        guard #available(macOS 13, iOS 16, *) else { throw XCTSkip("ImageRenderer needs macOS 13 or iOS 16") }
        for recipe in DSGallery.recipes {
            let renderer = ImageRenderer(content: DSGallery.specimen(recipe))
            XCTAssertNotNil(renderer.cgImage, recipe)
        }
    }
}
