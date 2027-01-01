//  SourceCatalog.swift
//  escape_plan — Readiness (App Store audit, 2027-01-01)
//
//  Turns a corpus source id ("nfpa-escape-planning") into the name a person can read
//  ("NFPA: How to make a home fire escape plan"). The ids reached the Home tip, every task's
//  Source row and the assistant's citation chips verbatim, which read as a broken build.
//
//  Reads `escape_plan/Resources/sources.json`, a byte-identical copy of
//  `backend/corpus/sources.json` (`backend/tests/test_bundled_sources.py` fails if they drift).
//  Foundation-only: symlinked into `tools/editorcore` so the decode and the label rules run
//  under `swift test`. The bundle lookup lives in the screens.

import Foundation

struct SourceCatalog: Sendable {
    struct Source: Codable, Hashable, Sendable {
        var id: String
        var org: String
        var doc_title: String
        var url: String
    }

    private struct Payload: Codable {
        var sources: [Source]
    }

    private let byID: [String: Source]

    init(sources: [Source]) {
        byID = Dictionary(sources.map { ($0.id, $0) }, uniquingKeysWith: { first, _ in first })
    }

    static func decode(from data: Data) throws -> SourceCatalog {
        SourceCatalog(sources: try JSONDecoder().decode(Payload.self, from: data).sources)
    }

    static let empty = SourceCatalog(sources: [])

    /// "NFPA: How to make a home fire escape plan". An id the catalog does not know (a newer
    /// server, a missing file) falls back to a readable form of the id rather than nothing,
    /// because a claim shown without any source is worse than an unpolished one.
    func label(for id: String) -> String {
        guard let source = byID[id] else { return Self.readable(id) }
        return "\(Self.shortOrg(source.org)): \(source.doc_title)"
    }

    /// "NFPA (National Fire Protection Association)" → "NFPA"; a name with no parenthesis stays.
    static func shortOrg(_ org: String) -> String {
        let head = org.split(separator: "(", maxSplits: 1).first.map(String.init) ?? org
        let trimmed = head.trimmingCharacters(in: .whitespaces)
        return trimmed.isEmpty ? org : trimmed
    }

    /// "usfa-smoke-alarms" → "USFA smoke alarms": the first word upper-cased when it is a short
    /// organisation prefix, the rest spaced.
    static func readable(_ id: String) -> String {
        var words = id.split(separator: "-").map(String.init)
        guard let first = words.first else { return id }
        if first.count <= 7 { words[0] = first.uppercased() }
        return words.joined(separator: " ")
    }

    /// Removes inline `[cite: a, b]` tags from text meant for reading. The server keeps them
    /// so it can validate every claim; the chips under a reply carry the same sources as names.
    static func strippingCitationTags(_ text: String) -> String {
        let pattern = #"\s*\[cite:[^\]]*\]"#
        guard let regex = try? NSRegularExpression(pattern: pattern) else { return text }
        let range = NSRange(text.startIndex..., in: text)
        return regex.stringByReplacingMatches(in: text, range: range, withTemplate: "")
    }
}
