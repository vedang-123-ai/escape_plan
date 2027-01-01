//  SourceCatalogTests.swift
//  escape_planTests — App Store audit (2027-01-01)
//
//  Source ids reached the screen verbatim ("Source: nfpa-escape-planning"). These pin the
//  names that replace them, against the real bundled file.

import XCTest
#if SWIFT_PACKAGE
@testable import EditorCore
#else
@testable import escape_plan
#endif

final class SourceCatalogTests: XCTestCase {
    private func bundled() throws -> SourceCatalog {
        let url = Fixtures.repoRoot.appendingPathComponent("escape_plan/Resources/sources.json")
        return try SourceCatalog.decode(from: Data(contentsOf: url))
    }

    func testKnownIdBecomesOrgAndTitle() throws {
        XCTAssertEqual(try bundled().label(for: "nfpa-escape-planning"),
                       "NFPA: How to make a home fire escape plan")
    }

    func testEveryTipCitationHasAName() throws {
        let catalog = try bundled()
        let url = Fixtures.repoRoot.appendingPathComponent("escape_plan/Resources/prevention_tips.json")
        let tips = try PreventionTips.decode(from: Data(contentsOf: url))
        for tip in tips {
            XCTAssertNotEqual(catalog.label(for: tip.cite), SourceCatalog.readable(tip.cite),
                              "\(tip.cite) is not in the bundled sources.json")
        }
    }

    func testUnknownIdIsStillReadable() {
        XCTAssertEqual(SourceCatalog.empty.label(for: "usfa-smoke-alarms"), "USFA smoke alarms")
    }

    func testShortOrgDropsTheParenthesis() {
        XCTAssertEqual(SourceCatalog.shortOrg("NFPA (National Fire Protection Association)"), "NFPA")
        XCTAssertEqual(SourceCatalog.shortOrg("American Red Cross"), "American Red Cross")
    }

    func testCitationTagsAreStrippedFromReadableText() {
        let reply = "Test alarms monthly [cite: usfa-smoke-alarms]. Close doors [cite: a, b] [cite: c]."
        XCTAssertEqual(SourceCatalog.strippingCitationTags(reply), "Test alarms monthly. Close doors.")
    }
}
