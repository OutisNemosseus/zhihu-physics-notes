"""Display an ICA-to-HW comparison as an executable Python script."""
from difflib import SequenceMatcher
from io import StringIO
import re
from tokenize import NEWLINE, NL, generate_tokens


def statements(source):
    """Keep multiline strings, expressions and explicit continuations intact."""
    lines = source.splitlines(keepends=True)
    parts = []
    start = 0
    for token in generate_tokens(StringIO(source).readline):
        end = token.end[0]
        if token.type == NEWLINE or (
            token.type == NL and start == end - 1
            and lines[start].lstrip().startswith("#")
        ):
            parts.append("".join(lines[start:end]))
            start = end
        elif token.type == NL and start == end - 1 and not lines[start].strip():
            parts.append(lines[start])
            start = end
    if start < len(lines):
        parts.append("".join(lines[start:]))
    return parts


def annotated_answer(ica, hw):
    old, new = statements(ica), statements(hw)
    # Blank lines carry no code and make poor alignment points.
    old_units = [part for part in old if part.strip()]
    new_units = [part for part in new if part.strip()]
    positions = [i for i, part in enumerate(new) if part.strip()] + [len(new)]
    matcher = SequenceMatcher(None, old_units, new_units, autojunk=False)
    insertions = {}
    def mark(parts, position):
        comments = []
        for unit in parts:
            indent = unit[:len(unit) - len(unit.lstrip())]
            for line in unit.splitlines():
                comments.append(indent + "# " + line[len(indent):] + "\n")
        index = positions[position]
        insertions[index] = insertions.get(index, "") + "".join(comments)

    def role(unit):
        # Align changed statements by their role inside an unmatched block.
        stripped = unit.lstrip()
        if stripped.startswith(("\"\"\"", "'''")):
            return ("docstring",)
        if stripped.startswith("#"):
            return ("comment", unit)
        head = re.match(r"(?:async )?def |(?:from|import|return|if|elif|else|for|while|case|match)\b|[\w.]+", stripped)
        return (len(unit) - len(stripped), head[0] if head else stripped)

    for tag, i, j, k, end in matcher.get_opcodes():
        if tag == "delete":
            mark(old_units[i:j], k)
        elif tag == "replace":
            before = old_units[i:j]
            after = new_units[k:end]
            roles = SequenceMatcher(None, list(map(role, before)), list(map(role, after)), autojunk=False)
            for change, a, b, c, _ in roles.get_opcodes():
                if change == "equal":
                    for offset in range(b - a):
                        mark([before[a + offset]], k + c + offset)
                elif change in ("replace", "delete"):
                    mark(before[a:b], k + c)
    return "".join(insertions.get(i, "") + part for i, part in enumerate(new + [""]))
