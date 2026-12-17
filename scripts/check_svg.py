"""Offline preflight for this library's static SVG subset, not a sanitizer."""
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
NS = "{http://www.w3.org/2000/svg}"
ELEMENTS = {NS + tag for tag in (
    "svg title desc defs g rect circle ellipse line polyline polygon path text "
    "tspan marker linearGradient radialGradient stop style clipPath mask"
).split()}
INLINE = re.compile(r"<svg\b.*?</svg\s*>", re.S | re.I)
LOCAL = re.compile(r"""url\(\s*(['"]?)#([\w.-]+)\1\s*\)""", re.I)


def check_svg(source):
    if re.search(r"<!DOCTYPE|<!ENTITY|<\?", source, re.I):
        raise ValueError("use plain SVG without declarations or processing instructions")
    root = ET.fromstring(source)
    if root.tag != NS + "svg":
        raise ValueError("expected an SVG root with its namespace")
    for name in ("title", "desc"):
        if not root.findtext(NS + name, "").strip():
            raise ValueError(f"missing or empty {name}")

    ids = set()
    refs = set()
    for node in root.iter():
        if node.tag not in ELEMENTS:
            raise ValueError(f"unsupported drawing element: {node.tag}")
        if "id" in node.attrib:
            key = node.get("id")
            if not key or key in ids:
                raise ValueError(f"empty or duplicate id: {key}")
            ids.add(key)
        for key, value in node.items():
            attr = key.rsplit("}", 1)[-1].lower()
            if attr.startswith("on") or attr in {"href", "src", "base"}:
                raise ValueError(f"unsupported attribute: {key}")
            if attr in {"aria-labelledby", "aria-describedby"}:
                refs.update(value.split())
        values = list(node.attrib.values())
        if node.tag == NS + "style":
            values.append("".join(node.itertext()))
        for value in values:
            refs.update(match[2] for match in LOCAL.finditer(value))
            if re.search(r"@|\\|/\*|url\s*\(|image-set\s*\(", LOCAL.sub("", value), re.I):
                raise ValueError("use simple styles and local url(#id) references only")
    if refs - ids:
        raise ValueError(f"unresolved references: {sorted(refs - ids)}")
    return ids


def check_page(path, source):
    diagrams = INLINE.findall(source)
    if len(diagrams) != len(re.findall(r"<svg\b", source, re.I)):
        raise ValueError("expected separate, complete inline SVGs")
    seen = set()
    for diagram in diagrams:
        ids = check_svg(diagram)
        if ids & seen:
            raise ValueError(f"repeated inline IDs: {sorted(ids & seen)}")
        seen.update(ids)
        if path.parent.name != "_template":
            raw = diagram.encode("utf-8")
            if not any(p.read_bytes() in (raw, raw + b"\n")
                       for p in (path.parent / "assets").glob("*.svg")):
                raise ValueError("inline SVG needs an identical export in assets/")
    return len(diagrams)


def main():
    files = inline = 0
    failed = False
    for folder in ("assets", "editions"):
        for path in sorted((ROOT / folder).rglob("*")):
            if path.suffix.lower() not in {".svg", ".html"}:
                continue
            try:
                source = path.read_bytes().decode("utf-8")
                if path.suffix.lower() == ".svg":
                    check_svg(source)
                    files += 1
                else:
                    inline += check_page(path, source)
            except (OSError, ValueError, ET.ParseError) as exc:
                print(f"{path.relative_to(ROOT)}: {exc}", file=sys.stderr)
                failed = True
    print(f"Static check: {files} standalone, {inline} inline SVGs passed (includes templates)")
    return int(failed or not files)


if __name__ == "__main__":
    sys.exit(main())
