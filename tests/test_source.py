# -*- coding: utf-8 -*-
#
# Copyright (C) 2026 University of Münster.
#
# Invenio-Dnb-Urn is free software; you can redistribute it and/or modify
# it under the terms of the MIT License; see LICENSE file for more details.

"""Tests for the dc:source statements built from related items."""

from invenio_dnb_urn.source import source_statement, source_statements

FIELD = "related_item:related_item"

JOURNAL = {
    "relation_type": {"id": "ispublishedin"},
    "resource_type": {"id": "publication-journal"},
    "title": "Neurology and Therapy",
    "volume": "8",
    "publicationYear": "2019",
    "issue": "1",
    "firstPage": "5",
    "lastPage": "11",
    "identifier": "2193-8253",
    "scheme": "issn",
}


def test_journal_statement_follows_the_dnb_example():
    """The journal pattern matches the example of the DNB documentation."""
    assert source_statement(JOURNAL) == (
        "Neurology and Therapy ; 8 (2019), 1. - S. 5-11. - ISSN 2193-8253"
    )


def test_book_statement_names_editors_and_imprint():
    """Chapters name the editors, publisher, year and pages."""
    item = {
        "resource_type": {"id": "publication-book"},
        "title": "Das Capriccio als Kunstprinzip",
        "publisher": "Skira",
        "publicationYear": "1996",
        "firstPage": "55",
        "lastPage": "81",
        "contributors": [
            {
                "role": {"id": "editor"},
                "person_or_org": {
                    "type": "personal",
                    "family_name": "Mai",
                    "given_name": "Ekkehard",
                },
            },
            {
                "role": {"id": "translator"},
                "person_or_org": {"type": "organizational", "name": "Other"},
            },
        ],
    }
    assert source_statement(item) == (
        "Mai, Ekkehard (Hrsg.): Das Capriccio als Kunstprinzip. " "Skira 1996, S. 55-81"
    )


def test_only_publication_venues_with_title_are_statements():
    """Other relations and untitled items give no dc:source."""
    record = {
        "custom_fields": {
            FIELD: [
                JOURNAL,
                {**JOURNAL, "relation_type": {"id": "isidenticalto"}},
                {**JOURNAL, "title": ""},
            ]
        }
    }
    assert len(source_statements(record, FIELD)) == 1
    assert source_statements({}, FIELD) == []
