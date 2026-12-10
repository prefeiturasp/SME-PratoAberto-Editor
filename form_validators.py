# -*- coding: utf-8 -*-
"""Validadores WTForms reutilizaveis para campos de texto."""
from wtforms import validators as wtforms_validators

from safe_text import has_control_chars, has_html_tag, is_valid_name


class NomeSeguro(object):
    """Allowlist para nomes, enderecos, bairros e nomes de unidades."""

    def __init__(self, message=None):
        self.message = message or (
            "Use apenas letras, numeros, espacos e pontuacao simples."
        )

    def __call__(self, form, field):
        if field.data and not is_valid_name(field.data):
            raise wtforms_validators.ValidationError(self.message)


class SemTags(object):
    """Rejeita tags HTML/XML e caracteres de controle em texto livre."""

    def __init__(self, message=None):
        self.message = message or "O campo nao pode conter tags HTML/XML."

    def __call__(self, form, field):
        if field.data and (
            has_control_chars(field.data) or has_html_tag(field.data)
        ):
            raise wtforms_validators.ValidationError(self.message)
