# -*- coding: utf-8 -*-
import unittest

from helpers.api_response import DEFAULT_ERROR_MESSAGE, error_message, is_success


class FakeResponse(object):

    def __init__(self, status_code, payload=None, raise_error=False):
        self.status_code = status_code
        self.payload = payload
        self.raise_error = raise_error

    def json(self):
        if self.raise_error:
            raise ValueError('JSON invalido')
        return self.payload


class TestApiResponse(unittest.TestCase):

    def test_is_success(self):
        self.assertTrue(is_success(FakeResponse(200)))
        self.assertTrue(is_success(FakeResponse(204)))
        self.assertFalse(is_success(FakeResponse(400)))
        self.assertFalse(is_success(FakeResponse(500)))

    def test_error_message_de_json_da_api(self):
        response = FakeResponse(400, {'erro': 'payload.nome: tag HTML/XML nao permitida'})
        self.assertEqual(
            error_message(response),
            'payload.nome: tag HTML/XML nao permitida'
        )

    def test_error_message_de_outros_campos(self):
        response = FakeResponse(400, {'message': 'Campo invalido'})
        self.assertEqual(error_message(response), 'Campo invalido')

    def test_error_message_com_resposta_nao_json(self):
        response = FakeResponse(400, raise_error=True)
        self.assertEqual(error_message(response), DEFAULT_ERROR_MESSAGE)

    def test_error_message_com_json_sem_mensagem(self):
        response = FakeResponse(400, {'outro': 'valor'})
        self.assertEqual(error_message(response), DEFAULT_ERROR_MESSAGE)


if __name__ == "__main__":
    unittest.main()
