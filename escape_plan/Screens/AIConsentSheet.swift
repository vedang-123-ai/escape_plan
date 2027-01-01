//  AIConsentSheet.swift
//  escape_plan — App Store audit (2027-01-01)
//
//  Asks once, before the first assistant message or the first Import Plan, whether the person
//  agrees to what is sent to Anthropic (App Review Guideline 5.1.2(i)). The words come from
//  `AIConsent` and `AccountPrivacy`, so this sheet and Settings → Privacy cannot disagree.

import SwiftUI

struct AIConsentSheet: View {
    @Environment(\.dismiss) private var dismiss
    let feature: AIConsent.Feature
    let onAllow: () -> Void

    var body: some View {
        NavigationStack {
            ScrollView {
                VStack(alignment: .leading, spacing: 20) {
                    Text(feature.title)
                        .font(.largeTitle.weight(.bold))
                        .foregroundStyle(DS.ink)
                        .accessibilityAddTraits(.isHeader)

                    Text(AIConsent.intro)
                        .font(.body)
                        .foregroundStyle(DS.bodyInk)

                    Text(feature.whatIsSent)
                        .font(.body)
                        .foregroundStyle(DS.bodyInk)
                        .padding(14)
                        .frame(maxWidth: .infinity, alignment: .leading)
                        .dsCard(radius: Theme.radius, padding: nil)

                    Text(AIConsent.handling)
                        .font(.subheadline)
                        .foregroundStyle(DS.supporting)

                    Text(AIConsent.change)
                        .font(.subheadline)
                        .foregroundStyle(DS.supporting)

                    VStack(spacing: 10) {
                        DSPrimaryButton(title: "Allow") {
                            AIConsent.grant()
                            dismiss()
                            onAllow()
                        }
                        .accessibilityHint("Agrees to send this to Anthropic, now and for later questions.")
                        DSSecondaryButton(title: "Not now") { dismiss() }
                            .accessibilityHint("Nothing is sent. You can ask again later.")
                    }
                    .padding(.top, 8)
                }
                .padding(DS.pagePadding)
            }
            .background(Theme.canvas)
        }
        .presentationDetents([.large])
    }
}
