from django import forms

from .sanitize import clean_quill_html
from .widgets import QuillWidget

__all__ = ("QuillFormField",)


class QuillFormField(forms.fields.CharField):
    def __init__(self, *args, **kwargs):
        # Keep a QuillWidget given by Meta.widgets (its config_name matters).
        # Anything else, including the Textarea that TextField.formfield
        # passes by default, is replaced.
        if not isinstance(kwargs.get("widget"), QuillWidget):
            kwargs["widget"] = QuillWidget()
        super().__init__(*args, **kwargs)

    def clean(self, value):
        value = super().clean(value)
        return clean_quill_html(value)