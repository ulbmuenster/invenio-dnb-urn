# -*- coding: utf-8 -*-
#
# Copyright (C) 2022, 2023 University of Münster.
#
# Invenio-Dnb-Urn is free software; you can redistribute it and/or modify
# it under the terms of the MIT License; see LICENSE file for more details.

"""Invenio Serializer to create xepicur serialization for DNB harvesting."""

__version__ = '0.2.0'

__all__ = (
    '__version__',
    'DnbUrnProvider',
)


def __getattr__(name):
    """Load the URN provider on demand, it has further dependencies."""
    if name == 'DnbUrnProvider':
        from .provider import DnbUrnProvider

        return DnbUrnProvider
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

