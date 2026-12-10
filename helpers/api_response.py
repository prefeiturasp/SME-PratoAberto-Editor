# -*- coding: utf-8 -*-
"""Utilitarios para interpretar respostas da API do Prato Aberto."""

DEFAULT_ERROR_MESSAGE = 'Ocorreu um erro ao salvar as informações'


def is_success(response):
    """Considera sucesso qualquer resposta 2xx."""
    return 200 <= response.status_code < 300


def error_message(response, default=DEFAULT_ERROR_MESSAGE):
    """Extrai a mensagem de erro retornada pela API.

    A API responde erros de validacao como {"erro": "..."}. Caso a resposta
    nao seja JSON ou nao tenha mensagem, devolve o texto padrao.
    """
    payload = None
    try:
        payload = response.json()
    except (TypeError, ValueError):
        payload = None

    if isinstance(payload, dict):
        for field in ('erro', 'error', 'mensagem', 'message'):
            value = payload.get(field)
            if value:
                return str(value)

    return default
