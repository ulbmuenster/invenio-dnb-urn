# -*- coding: utf-8 -*-
#
# Copyright (C) 2026 University of Münster.
#
# Invenio-Dnb-Urn is free software; you can redistribute it and/or modify
# it under the terms of the MIT License; see LICENSE file for more details.

"""Tests for the publication type mapping."""

from invenio_dnb_urn.types import dcmi_type, dini_publication_type


def test_dini_type_uses_override_eurepo_then_datacite():
    """The most specific information wins, unknown types are "Other"."""
    article = {"eurepo": "info:eu-repo/semantics/article"}
    other = {"eurepo": "info:eu-repo/semantics/other"}
    assert dini_publication_type("publication-article", article, {}) == "article"
    assert (
        dini_publication_type("journal", article, {"journal": "Periodical"})
        == "Periodical"
    )
    assert (
        dini_publication_type("dataset", {**other, "datacite_general": "Dataset"}, {})
        == "ResearchData"
    )
    assert dini_publication_type("x", other, {}) == "Other"


def test_dcmi_type_defaults_to_text():
    """Textual resource types are "Text"."""
    assert dcmi_type({"datacite_general": "JournalArticle"}) == "Text"
    assert dcmi_type({"datacite_general": "Dataset"}) == "Dataset"
