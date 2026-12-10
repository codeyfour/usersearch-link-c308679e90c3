def _format_remedy_dict_html(rem: dict[str, Any]) -> str:
    r_type = html.escape(str(rem.get("type", "")).strip())
    title = html.escape(str(rem.get("remedy") or rem.get("title") or rem.get("name") or "").strip())
    head = f"<strong>[{r_type}]</strong> {title}" if (r_type and title) else (title or r_type)
    fields = [
        ("Mantra", rem.get("mantra")),
        ("Deity", rem.get("deity")),
        ("Day", rem.get("day")),
        ("Gem", rem.get("gem")),
        ("Daan", rem.get("daan")),
        ("Count", rem.get("count")),
        ("Notes", rem.get("notes")),
    ]
    details = [
        f"<strong>{lbl}:</strong> {html.escape(str(val).strip())}"
        for lbl, val in fields
        if val is not None and str(val).strip() not in ("", "-", "None", "N/A")
    ]
    return f"{head} — {' | '.join(details)}" if details else head


def _clean_raw_remedy_dicts_in_html(doc: str) -> str:
    """Unpack stringified V14 Dosha/Lal Kitab remedy dicts even when HTML-escaped (&#x27;)."""
    if not doc or ("remedy" not in doc and "&#x27;type&#x27;" not in doc and "'type'" not in doc):
        return doc

    def _try_parse_dict(raw_fragment: str) -> dict[str, Any] | None:
        txt = html.unescape(raw_fragment).strip()
        if not (txt.startswith("{") and txt.endswith("}")):
            return None
        try:
            obj = ast.literal_eval(txt)
            return obj if isinstance(obj, dict) and ("remedy" in obj or "type" in obj) else None
        except Exception:
            return None

    def _repl_li(m: re.Match) -> str:
        open_tag, inner = m.group(1), m.group(2)
        rem = _try_parse_dict(inner)
        if rem is None:
            return m.group(0)
        return f"{open_tag}{_format_remedy_dict_html(rem)}</li>"

    def _repl_td(m: re.Match) -> str:
        open_tag, cell_inner = m.group(1), m.group(2)
        unesc = html.unescape(cell_inner)
        if "{" not in unesc or "remedy" not in unesc:
            return m.group(0)
        parts = [p.strip() for p in re.split(r";\s*(?=\{)", unesc) if p.strip()]
        formatted_parts = []
        changed = False
        for part in parts:
            rem = _try_parse_dict(part)
            if rem is not None:
                formatted_parts.append(_format_remedy_dict_html(rem))
                changed = True
            else:
                formatted_parts.append(html.escape(part))
        if not changed:
            return m.group(0)
        return f"{open_tag}{'<br/>'.join(formatted_parts)}</td>"

    doc = re.sub(r"(<li\b[^>]*>)(.*?)</li>", _repl_li, doc, flags=re.DOTALL | re.IGNORECASE)
    doc = re.sub(r"(<td\b[^>]*>)(.*?)</td>", _repl_td, doc, flags=re.DOTALL | re.IGNORECASE)
    return doc