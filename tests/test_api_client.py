# -*- coding: utf-8 -*-
import os
import unittest
from unittest import mock

import api_client


class TestApiClient(unittest.TestCase):

    def test_envia_header_key_quando_configurada(self):
        with mock.patch.dict(os.environ, {'API_KEY': 'segredo'}):
            with mock.patch.object(api_client.requests, 'request') as request:
                api_client.get('http://api/editor/cardapios')
                args, kwargs = request.call_args
                self.assertEqual(args, ('GET', 'http://api/editor/cardapios'))
                self.assertEqual(kwargs['headers']['key'], 'segredo')

    def test_nao_envia_key_quando_nao_configurada(self):
        with mock.patch.dict(os.environ, {}, clear=True):
            with mock.patch.object(api_client.requests, 'request') as request:
                api_client.get('http://api/editor/cardapios')
                _, kwargs = request.call_args
                self.assertNotIn('key', kwargs['headers'])

    def test_preserva_headers_existentes(self):
        with mock.patch.dict(os.environ, {'API_KEY': 'segredo'}):
            with mock.patch.object(api_client.requests, 'request') as request:
                api_client.post(
                    'http://api/editor/cardapios',
                    data='{}',
                    headers={'Content-type': 'application/json'},
                )
                _, kwargs = request.call_args
                self.assertEqual(kwargs['headers']['key'], 'segredo')
                self.assertEqual(
                    kwargs['headers']['Content-type'], 'application/json')


if __name__ == '__main__':
    unittest.main()
