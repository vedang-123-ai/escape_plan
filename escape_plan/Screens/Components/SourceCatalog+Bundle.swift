//  SourceCatalog+Bundle.swift
//  escape_plan — the app's one copy of the source names (App Store audit, 2027-01-01).
//
//  Kept out of Readiness/SourceCatalog.swift, which is symlinked into the Foundation-only
//  EditorCore package and has no app bundle to read from.

import Foundation

extension SourceCatalog {
    /// Loaded once from `Resources/sources.json`. A missing or unreadable file degrades to
    /// readable ids (`SourceCatalog.readable`), never to a blank source.
    static let bundled: SourceCatalog = {
        guard let url = Bundle.main.url(forResource: "sources", withExtension: "json"),
              let data = try? Data(contentsOf: url),
              let catalog = try? SourceCatalog.decode(from: data)
        else { return .empty }
        return catalog
    }()
}
