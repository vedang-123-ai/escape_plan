"""Compact, token-cheap text summaries of HomeModel / RoutePlan / Profile for
the S3.3 chat system prompt (pure functions, no I/O — mirrors the
`app.convert`/`app.routing` pattern of no side effects).

Deliberately NOT a full `model_dump_json()` dump: the chat system prompt is
rebuilt every turn (stateless server), so a full HomeModel dump would burn
tokens on geometry the model never needs to answer "is my kid's room safe?".
"""

from __future__ import annotations

from typing import Optional

from app.models import EXTERIOR_ID, HomeModel, OpeningKind, Profile
from app.routing.egress import EgressThresholds, check_egress
from app.routing.plan import RoutePlan


MAX_UNTRUSTED_LABEL_CHARS = 60
_STRIP_DELIMITERS_TRANS = str.maketrans("", "", "\"\n\r\t\x00`<>[]{}")


def sanitize_untrusted_label(val: str, max_length: int = MAX_UNTRUSTED_LABEL_CHARS) -> str:
    """Neutralize user-controlled labels (home/floor/room/profile names) for prompt interpolation.

    Strips control characters, newlines, and delimiter characters (quotes, backticks,
    angle/square/curly brackets) that could manipulate prompt structures or escape
    token boundaries, caps length, and collapses multiple whitespace characters.
    """
    if not val:
        return ""
    cleaned = "".join(ch for ch in val if ch.isprintable() and ord(ch) >= 32)
    cleaned = cleaned.translate(_STRIP_DELIMITERS_TRANS)
    cleaned = " ".join(cleaned.split())
    return cleaned[:max_length]


def summarize_home(home: HomeModel, thresholds: Optional[EgressThresholds] = None) -> str:
    """One line per floor, one line per room, exterior exits, stairs."""
    lines = [
        "[Untrusted User Home Data]",
        f'Home: "{sanitize_untrusted_label(home.name)}" (schema {home.schema_version}, {len(home.floors)} floor(s))',
    ]
    for floor in sorted(home.floors, key=lambda f: f.level):
        lines.append(f'Floor "{sanitize_untrusted_label(floor.name)}" (level {floor.level}):')
        for room in floor.rooms:
            lines.append(f'  - room "{sanitize_untrusted_label(room.name)}" ({room.type.value})')
        names = {r.id: sanitize_untrusted_label(r.name) for r in floor.rooms}
        exits = [op for op in floor.openings if op.is_exit]
        for op in exits:
            interior_room = next(r for r in op.room_ids if r != EXTERIOR_ID)
            where = names.get(interior_room, "a room")
            line = f"  exit: from room \"{where}\", {op.kind.value} to outside"
            # Every window to outside used to be listed as an "exit", so the assistant
            # told a family a 0.40 m window was their child's second way out (App Store
            # audit, 2027-01-01). Say what the engine says.
            if thresholds is not None:
                verdict = check_egress(op, thresholds, grade_floor=floor.level <= 0)
                if not verdict.viable:
                    line += (
                        " — NOT a way out: it fails the escape-opening minimums ("
                        + "; ".join(verdict.reasons)
                        + ")"
                    )
                elif op.kind == OpeningKind.window and floor.level > 0:
                    line += " — an upstairs window: a second way out, used with an escape ladder"
            lines.append(line)
    room_names = {r.id: sanitize_untrusted_label(r.name) for f in home.floors for r in f.rooms}
    floor_names = {f.id: sanitize_untrusted_label(f.name) for f in home.floors}
    for st in home.stairs:
        lines.append(
            f'Stairs: connect "{room_names.get(st.from_.room_id, "a room")}" '
            f'({floor_names.get(st.from_.floor_id, "a floor")}) to '
            f'"{room_names.get(st.to.room_id, "a room")}" '
            f'({floor_names.get(st.to.floor_id, "a floor")})'
        )
    return "\n".join(lines)


def _exit_words(exit_id: str, home: Optional[HomeModel]) -> str:
    """The exit in words ("the window in Master Bedroom"); ids are not for the user."""
    if home is None:
        return "an exit"
    names = {r.id: r.name for f in home.floors for r in f.rooms}
    for floor in home.floors:
        for op in floor.openings:
            if op.id == exit_id:
                room = names.get(op.wall_segment.room_id, "a room")
                kind = "window" if op.kind == OpeningKind.window else "door to outside"
                return f"the {kind} in {sanitize_untrusted_label(room)}"
    return "an exit"


def summarize_route_plan(plan: RoutePlan, home: Optional[HomeModel] = None) -> str:
    """Per-room primary/secondary route summary plus findings and bottlenecks."""
    lines = [f'Computed escape plan for "{sanitize_untrusted_label(plan.home_name)}":']
    for room in plan.rooms:
        parts = [f'  - "{sanitize_untrusted_label(room.room_name)}":']
        if room.primary:
            parts.append(
                f"primary route {room.primary.length_m:.1f}m via "
                f"{_exit_words(room.primary.exit_id, home)}"
                + (" (stairs)" if room.primary.uses_stairs else "")
                + (" (window)" if room.primary.uses_window else "")
            )
        else:
            parts.append("NO PRIMARY ROUTE")
        if room.secondary:
            parts.append(
                f"; secondary route {room.secondary.length_m:.1f}m via "
                f"{_exit_words(room.secondary.exit_id, home)}"
                + (" (stairs)" if room.secondary.uses_stairs else "")
                + (" (window)" if room.secondary.uses_window else "")
            )
        else:
            parts.append("; no secondary route")
        lines.append(" ".join(parts))
        for finding in room.findings:
            lines.append(f"    FINDING [{finding.kind}]: {finding.detail}")
    if plan.bottlenecks:
        lines.append("Bottlenecks (removing these strands rooms from every exit):")
        for b in plan.bottlenecks:
            stranded = ", ".join(
                sanitize_untrusted_label(r.room_name)
                for r in plan.rooms
                if r.room_id in b.disconnected_room_ids
            )
            lines.append(f"  - one doorway, if blocked, strands: {stranded}")
    return "\n".join(lines)


def summarize_profiles(profiles: list[Profile], home: HomeModel) -> str:
    """Profile name, tags, and bedroom location (floor + room name) per profile."""
    if not profiles:
        # Household members stay on the phone by design (the app sends none), so "no
        # profiles configured" was false, and the model told users "you mentioned no
        # family profiles" (App Store audit, 2027-01-01).
        return (
            "Household members are not shared with you, by design. Do not assume the "
            "home has none, and never tell the user they have none or that they said so. "
            "If a person's needs matter to the answer, ask."
        )
    room_by_id = {r.id: (r, floor) for floor in home.floors for r in floor.rooms}
    lines = ["Family profiles (untrusted user input):"]
    for p in profiles:
        located = room_by_id.get(p.bedroom_room_id)
        where = (
            f'bedroom "{sanitize_untrusted_label(located[0].name)}" on floor "{sanitize_untrusted_label(located[1].name)}"'
            if located
            else f"bedroom room id {p.bedroom_room_id} (not found in home)"
        )
        tags = ", ".join(t.value for t in p.tags) if p.tags else "none"
        lines.append(f'  - {sanitize_untrusted_label(p.name)}: tags=[{tags}], {where}')
    return "\n".join(lines)
