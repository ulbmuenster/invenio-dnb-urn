# -*- coding: utf-8 -*-
#
# Copyright (C) 2026 University of Münster.
#
# Invenio-Dnb-Urn is free software; you can redistribute it and/or modify
# it under the terms of the MIT License; see LICENSE file for more details.

"""Publication types allowed by the XMetaDissPlus schema.

The functions work on vocabulary props and have no Invenio imports.
"""

# eu-repo types which the DINI vocabulary of the DNB schema knows
DINI_BY_EUREPO = {
    "annotation": "annotation",
    "article": "article",
    "bachelorThesis": "bachelorThesis",
    "book": "book",
    "bookPart": "bookPart",
    "conferenceObject": "conferenceObject",
    "conferencePaper": "ConferencePaper",
    "conferencePoster": "ConferencePoster",
    "conferenceProceedings": "ConferenceProceedings",
    "contributionToPeriodical": "contributionToPeriodical",
    "doctoralThesis": "doctoralThesis",
    "lecture": "lecture",
    "masterThesis": "masterThesis",
    "patent": "patent",
    "preprint": "preprint",
    "report": "report",
    "review": "review",
    "workingPaper": "workingPaper",
}

# Fallback by DataCite resourceTypeGeneral for types without eu-repo match
DINI_BY_DATACITE = {
    "Audiovisual": "MovingImage",
    "Dataset": "ResearchData",
    "Image": "Image",
    "Software": "Software",
    "Sound": "Sound",
}

DCMI_BY_DATACITE = {
    "Audiovisual": "MovingImage",
    "Dataset": "Dataset",
    "Event": "Event",
    "Image": "Image",
    "InteractiveResource": "InteractiveResource",
    "PhysicalObject": "PhysicalObject",
    "Service": "Service",
    "Software": "Software",
    "Sound": "Sound",
}


def dini_publication_type(resource_type, props, overrides):
    """Return the dini:PublType of a resource type.

    ``overrides`` maps resource type ids to DINI types, for types the
    vocabulary props cannot express.
    """
    if resource_type in overrides:
        return overrides[resource_type]
    eurepo = (props.get("eurepo") or "").rsplit("/", 1)[-1]
    return DINI_BY_EUREPO.get(eurepo) or DINI_BY_DATACITE.get(
        props.get("datacite_general"), "Other"
    )


def dcmi_type(props):
    """Return the DCMI type of a resource type, "Text" for textual ones."""
    return DCMI_BY_DATACITE.get(props.get("datacite_general"), "Text")
