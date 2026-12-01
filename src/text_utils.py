"""Utilities for cleaning text."""


def clean_name(raw):
    """Remove extra spaces and convert a name to title case."""
    return " ".join(raw.split()).title()
