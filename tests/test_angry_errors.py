import importlib
import io
import sys
import unittest
from contextlib import redirect_stdout

class AngryErrorTests(unittest.TestCase):
    def setUp(self):
        importlib.invalidate_caches()
        import angry_error

    def test_name_error_hook(self):
        print("--------- Running test_name_error_hook ---------")
        buffer = io.StringIO()
        saved_exc = None
        with redirect_stdout(buffer):
            try:
                print(a)
            except NameError as exc:
                saved_exc = exc
                sys.excepthook(type(exc), exc, exc.__traceback__)

        output = buffer.getvalue()
        self._hook_output = output
        from angry_error.mappings import format_message
        expected = format_message(type(saved_exc), str(saved_exc))
        print(f"Error shown: \033[32m{output}\033[0m")
        self.assertIn(expected, output)

    def test_attribute_error_hook(self):
        print("--------- Running test_attribute_error_hook ---------")
        buffer = io.StringIO()
        saved_exc = None
        with redirect_stdout(buffer):
            try:
                getattr(None, "foo")
            except AttributeError as exc:
                saved_exc = exc
                sys.excepthook(type(exc), exc, exc.__traceback__)

        output = buffer.getvalue()
        self._hook_output = output
        from angry_error.mappings import format_message
        expected = format_message(type(saved_exc), str(saved_exc))
        print(f"Error shown: \033[32m{output}\033[0m")
        self.assertIn(expected, output)

    def test_type_error_hook(self):
        print("--------- Running test_type_error_hook ---------")
        buffer = io.StringIO()
        saved_exc = None
        with redirect_stdout(buffer):
            try:
                1 + "a"
            except TypeError as exc:
                saved_exc = exc
                sys.excepthook(type(exc), exc, exc.__traceback__)

        output = buffer.getvalue()
        self._hook_output = output
        from angry_error.mappings import format_message
        expected = format_message(type(saved_exc), str(saved_exc))
        print(f"Error shown: \033[32m{output}\033[0m")
        self.assertIn(expected, output)

    def test_value_error_hook(self):
        print("--------- Running test_value_error_hook ---------")
        buffer = io.StringIO()
        saved_exc = None
        with redirect_stdout(buffer):
            try:
                int("abc")
            except ValueError as exc:
                saved_exc = exc
                sys.excepthook(type(exc), exc, exc.__traceback__)

        output = buffer.getvalue()
        self._hook_output = output
        from angry_error.mappings import format_message
        expected = format_message(type(saved_exc), str(saved_exc))
        print(f"Error shown: \033[32m{output}\033[0m")
        self.assertIn(expected, output)
