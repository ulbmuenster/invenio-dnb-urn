# -*- coding: utf-8 -*-
#
# Copyright (C) 2026 University of Münster.
#
# Invenio-Dnb-Urn is free software; you can redistribute it and/or modify
# it under the terms of the MIT License; see LICENSE file for more details.

"""Textual source statements (``dc:source``) from related items.

For a secondary publication the DNB expects the place of first publication as
text in ``dc:source`` (XMetaDissPlus documentation, chapter 0.8). The statement
is built from the related items with the relation "is published in", which
follow the DataCite ``relatedItem`` property.

The functions work on plain record dictionaries and have no Invenio imports.
"""

SOURCE_RELATION = "ispublishedin"
"""Relation of the record to the work it was published in."""

JOURNAL_TYPES = ("publication-journal", "publication-periodical")
"""Resource types written in the journal pattern."""

ISSN_LABELS = {"issn": "ISSN", "eissn": "eISSN", "lissn": "ISSN-L"}
"""Labels of the identifier schemes added to a statement."""


def _text(entry, key):
    """Return a stripped value, or an empty string."""
    return str(entry.get(key) or "").strip()


def _name(contributor):
    """Return "family, given" for persons and the name of organisations."""
    person = contributor.get("person_or_org") or {}
    if person.get("type") == "organizational":
        return _text(person, "name")
    parts = (_text(person, "family_name"), _text(person, "given_name"))
    return ", ".join(part for part in parts if part)


def _editors(item, editor_roles):
    """Return the editors of a related item, joined as the DNB examples do."""
    names = [
        _name(contributor)
        for contributor in item.get("contributors") or []
        if (contributor.get("role") or {}).get("id") in editor_roles
    ]
    return "; ".join(name for name in names if name)


def _pages(item):
    """Return the page range, e.g. "S. 5-11"."""
    first, last = _text(item, "firstPage"), _text(item, "lastPage")
    if first and last:
        return f"S. {first}-{last}"
    return f"S. {first or last}" if first or last else ""


def _identifier(item):
    """Return the ISSN or ISBN of a related item with its label."""
    scheme = _text(item, "scheme").lower()
    identifier = _text(item, "identifier")
    if not identifier:
        return ""
    if scheme == "isbn":
        return f"ISBN {identifier}"
    label = ISSN_LABELS.get(scheme)
    return f"{label} {identifier}" if label else ""


def _sentences(parts, separator):
    """Join the parts with the separator without doubling full stops."""
    parts = [part for part in parts if part]
    return separator.join([part.rstrip(".") for part in parts[:-1]] + parts[-1:])


def _journal_statement(item):
    """Build "Title ; 8 (2019), 1. - S. 5-11. - ISSN 2193-8253"."""
    volume, year = _text(item, "volume"), _text(item, "publicationYear")
    issue, number = _text(item, "issue"), _text(item, "number")
    counting = " ".join(part for part in (volume, f"({year})" if year else "") if part)
    counting = ", ".join(part for part in (counting, issue) if part)
    head = " ; ".join(part for part in (_text(item, "title"), counting) if part)
    article = f"Art.-Nr. {number}" if number else ""
    return _sentences([head, article, _pages(item), _identifier(item)], ". - ")


def _book_statement(item, editor_roles):
    """Build "Name, Given (Hrsg.): Title. Publisher 2019, S. 55-81"."""
    title = _text(item, "title")
    editors = _editors(item, editor_roles)
    head = f"{editors} (Hrsg.): {title}" if editors else title
    volume = _text(item, "volume")
    edition = _text(item, "edition")
    imprint = " ".join(
        part
        for part in (_text(item, "publisher"), _text(item, "publicationYear"))
        if part
    )
    imprint = ", ".join(part for part in (imprint, _pages(item)) if part)
    parts = [head, f"Bd. {volume}" if volume else "", edition, imprint]
    return _sentences(parts + [_identifier(item)], ". ")


def source_statement(item, editor_roles=("editor",)):
    """Return the statement for one related item, or None without title."""
    if not _text(item, "title"):
        return None
    if (item.get("resource_type") or {}).get("id") in JOURNAL_TYPES:
        return _journal_statement(item)
    return _book_statement(item, editor_roles)


def source_statements(record, field, editor_roles=("editor",)):
    """Return the statements for all works the record was published in."""
    items = (record.get("custom_fields") or {}).get(field) or []
    statements = (
        source_statement(item, editor_roles)
        for item in items
        if (item.get("relation_type") or {}).get("id") == SOURCE_RELATION
    )
    return [statement for statement in statements if statement]
