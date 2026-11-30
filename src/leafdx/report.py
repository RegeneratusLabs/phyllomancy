"""Text rendering for a diagnosis payload.

Kept separate from the engine so the CLI, the web API and the tests all speak
the same language.
"""

from __future__ import annotations

from .taxonomy import TYPES, crop_name


def render_markdown(payload: dict, image_name: str | None = None) -> str:
    crop = crop_name(payload.get("crop"))
    lines = [f"# Leaf diagnosis — {crop}", ""]
    if image_name:
        lines.append(f"*Image: `{image_name}`*")
    lines.append(f"*Evidence tier {payload.get('tier', 'A')}: {payload.get('tier_note', '')}*")
    lines.append("")

    top = (payload.get("hypotheses") or [None])[0]
    if top:
        lines += [
            f"## Most consistent with: {top['name']}",
            f"**{top['type_label']}** · {top['confidence_label']} "
            f"({top['confidence'] * 100:.0f}% relative) · {top['summary']}",
            "",
        ]

    if payload.get("observations"):
        obs = payload["observations"]
        seen = obs.get("from_photo") or []
        said = obs.get("from_you") or []
        if seen or said:
            lines.append("## What the evidence shows")
            if seen:
                lines.append("- From the photo: " + ", ".join(t.replace("_", " ") for t in seen))
            if said:
                lines.append("- From your answers: " + ", ".join(t.replace("_", " ") for t in said))
            lines.append("")

    lines.append("## Ranked differential")
    lines.append("")
    for i, h in enumerate(payload.get("hypotheses") or [], 1):
        lines.append(f"{i}. **{h['name']}** — {h['type_label']} — {h['confidence_label']} ({h['confidence'] * 100:.0f}%)")
        lines.append(f"   - {h['summary']}")
        if h.get("matched"):
            lines.append(f"   - Supports: {'; '.join(h['matched'])}")
        if h.get("missing"):
            lines.append(f"   - Not seen (would strengthen): {'; '.join(h['missing'])}")
    lines.append("")

    minerals = payload.get("minerals") or {}
    lines.append("## Mineral / soil angle")
    lines.append("")
    if minerals.get("nutrients"):
        for n in minerals["nutrients"][:3]:
            lines.append(f"### {n['name']} ({n['nutrient']})")
            lines.append(n["role"])
            for link in n["links"][:3]:
                grade = f" (evidence {link['grade']})" if link.get("grade") else ""
                lines.append(f"- {link['relation']}{grade} — linked via {link['condition']}")
            lines.append(f"- **Test:** {n['test']}")
            lines.append("")
    else:
        lines.append("No mineral link graded M or S in the leading hypotheses. Do not add nutrients blindly; "
                     "a soil test is cheaper than a guess.")
        weak = minerals.get("weak") or []
        if weak:
            lines.append("Weak or indirect signals worth checking, not treating: " + ", ".join(n["name"] for n in weak) + ".")
        lines.append("")

    if payload.get("confirm"):
        lines.append("## Confirm before you treat")
        for c in payload["confirm"]:
            lines.append(f"- {c}")
        lines.append("")

    if payload.get("hard_blocks"):
        lines.append("## Hard stops")
        for b in payload["hard_blocks"]:
            lines.append(f"- **{b}**")
        lines.append("")

    lines.append("## Organic / regenerative plan")
    for i, a in enumerate(payload.get("actions") or [], 1):
        lines.append(f"{i}. {a}")
    lines.append("")

    if payload.get("avoid"):
        lines.append("## Do not")
        for a in payload["avoid"]:
            lines.append(f"- {a}")
        lines.append("")

    lines.append("## Safe anyway")
    for a in payload.get("safe_anyway") or []:
        lines.append(f"- {a}")
    lines.append("")

    if payload.get("sources"):
        lines.append("## Sources")
        for s in payload["sources"]:
            lines.append(f"- {s}")
        lines.append("")

    lines.append("---")
    lines.append(
        "This is a local, offline decision aid. A photograph shows a pattern, not a cause. "
        "Confirm with a soil/tissue test, a hand lens, or your local extension service before "
        "spending money or using any input. Organic rules differ by jurisdiction."
    )
    return "\n".join(lines)
