"""Mapping of exception types to message templates used by the angry hook.

Templates contain a single placeholder `{msg}` replaced with the original
exception message.
"""
from typing import Dict, Type

mappings: Dict[Type[BaseException], str] = {
    NameError: "Do you have dementia? NameError: {msg} Are you dumb?",
    AttributeError: "Bro??? AttributeError: {msg} ... you fool.",
    TypeError: "Are you blind? TypeError: {msg}",
    ValueError: "GO BACK TO KINDERGARTEN! ValueError: {msg} go back to primary school.",
}


def format_message(exc_type: Type[BaseException], original_msg: str) -> str:
    tmpl = mappings.get(exc_type)
    if tmpl is None:
        return original_msg
    return tmpl.format(msg=original_msg)
