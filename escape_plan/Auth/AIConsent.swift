//  AIConsent.swift
//  escape_plan — App Store audit (2027-01-01)
//
//  App Review Guideline 5.1.2(i) (November 2025): personal data may go to a third-party AI
//  only after the app says so clearly and the person explicitly agrees. The assistant and
//  Import Plan send to Anthropic, and until this file the only disclosure was inside
//  Settings → Privacy. `AIConsentSheet` asks once, before the first of either; this is the
//  stored answer and the words the sheet shows.
//
//  Foundation-only and in Auth/ beside AccountPrivacy, whose lines it reuses: symlinked into
//  tools/editorcore, so the gate and the copy are tested without a simulator.

import Foundation

enum AIConsent {
    /// Versioned: if what is sent to Anthropic changes materially, bump it and everyone is
    /// asked again.
    static let defaultsKey = "ai.anthropicConsent.v1"

    static func isGranted(_ defaults: UserDefaults = .standard) -> Bool {
        defaults.bool(forKey: defaultsKey)
    }

    static func grant(_ defaults: UserDefaults = .standard) {
        defaults.set(true, forKey: defaultsKey)
    }

    static func withdraw(_ defaults: UserDefaults = .standard) {
        defaults.removeObject(forKey: defaultsKey)
    }

    enum Feature: Sendable {
        case assistant
        case importPlan

        var title: String {
            switch self {
            case .assistant: return "Before you ask the assistant"
            case .importPlan: return "Before you import a plan"
            }
        }

        /// The AccountPrivacy line for this feature, so the sheet and Settings → Privacy can
        /// never describe the same data differently.
        var whatIsSent: String {
            switch self {
            case .assistant: return AccountPrivacy.sentToAnthropic[0]
            case .importPlan: return AccountPrivacy.sentToAnthropic[1]
            }
        }
    }

    static let intro =
        "To answer, Escape Plan sends the following to Anthropic, the company that runs the "
        + "Claude AI service:"

    static let handling = AccountPrivacy.sentToAnthropic[2]

    static let change =
        "Your escape routes and score never depend on this: they come from our own engine. "
        + "You can withdraw this in Settings."
}
