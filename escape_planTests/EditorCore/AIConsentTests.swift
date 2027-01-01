//  AIConsentTests.swift
//  escape_planTests — App Store audit (2027-01-01), Guideline 5.1.2(i)
//
//  Nothing goes to Anthropic until the person allows it, and the sheet's words are the same
//  lines Settings → Privacy shows.

import XCTest
#if SWIFT_PACKAGE
@testable import EditorCore
#else
@testable import escape_plan
#endif

final class AIConsentTests: XCTestCase {
    private var defaults: UserDefaults!
    private var suite: String!

    override func setUp() {
        super.setUp()
        suite = "AIConsentTests-\(UUID().uuidString)"
        defaults = UserDefaults(suiteName: suite)
    }

    override func tearDown() {
        defaults.removePersistentDomain(forName: suite)
        super.tearDown()
    }

    func testNotGrantedOnAFreshInstall() {
        XCTAssertFalse(AIConsent.isGranted(defaults))
    }

    func testGrantThenWithdraw() {
        AIConsent.grant(defaults)
        XCTAssertTrue(AIConsent.isGranted(defaults))
        AIConsent.withdraw(defaults)
        XCTAssertFalse(AIConsent.isGranted(defaults))
    }

    func testTheSheetNamesAnthropicAndReusesThePrivacyLines() {
        XCTAssertTrue(AIConsent.intro.contains("Anthropic"))
        XCTAssertEqual(AIConsent.Feature.assistant.whatIsSent, AccountPrivacy.sentToAnthropic[0])
        XCTAssertEqual(AIConsent.Feature.importPlan.whatIsSent, AccountPrivacy.sentToAnthropic[1])
        XCTAssertTrue(AIConsent.Feature.assistant.whatIsSent.hasPrefix("The assistant"))
        XCTAssertTrue(AIConsent.Feature.importPlan.whatIsSent.hasPrefix("Import Plan"))
    }
}
