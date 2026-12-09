# -*- coding: utf-8 -*-
"""Cliente HTTP do Editor para a API do Prato Aberto.

Centraliza o envio do header `key`, usado na autenticacao servico-a-servico
entre o Editor e as rotas internas /editor da API.
"""
import os

import requests


def _headers(extra=None):
    headers = {}
    api_key = os.environ.get('API_KEY')
    if api_key:
        headers['key'] = api_key
    if extra:
        headers.update(extra)
    return headers


def request(method, url, **kwargs):
    kwargs['headers'] = _headers(kwargs.pop('headers', None))
    return requests.request(method, url, **kwargs)


def get(url, **kwargs):
    return request('GET', url, **kwargs)


def post(url, **kwargs):
    return request('POST', url, **kwargs)


def put(url, **kwargs):
    return request('PUT', url, **kwargs)


def delete(url, **kwargs):
    return request('DELETE', url, **kwargs)
