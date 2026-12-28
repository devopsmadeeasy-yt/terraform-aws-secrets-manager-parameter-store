import unittest
from unittest.mock import Mock
from retrieve import fetch_token, fetch_environment

class RetrievalTests(unittest.TestCase):
    def test_secret(self):
        client = Mock()
        client.get_secret_value.return_value = {
            "SecretString": "synthetic-test-placeholder",
        }
        self.assertEqual(fetch_token(client), "synthetic-test-placeholder")
        client.get_secret_value.assert_called_once_with(SecretId="dme/dev/app-token")

    def test_parameter(self):
        client = Mock()
        client.get_parameter.return_value = {"Parameter": {"Value": "dev"}}
        self.assertEqual(fetch_environment(client), "dev")
        client.get_parameter.assert_called_once_with(Name="/dme/dev/environment")
