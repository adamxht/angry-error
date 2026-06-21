import sys
from .mappings import format_message, mappings as MAPPINGS


def angry_hook(exc_type, exc_value, tb):
    original_message = str(exc_value)

    if exc_type in MAPPINGS:
        print(format_message(exc_type, original_message))
    else:
        print(f"{exc_type.__name__}: {original_message} you imbecile")


def install():
    sys.excepthook = angry_hook
