"""
Unit tests for the counter service
"""
from unittest import TestCase
from service import app
from service import routes
from service.common import status


class CounterTest(TestCase):
    """Counter service tests"""

    def setUp(self):
        """Reset state and create a test client before each test"""
        routes.COUNTERS.clear()
        self.client = app.test_client()

    def test_index(self):
        """It should return the service name"""
        resp = self.client.get("/")
        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.get_json()["name"], "Counter REST API Service")

    def test_health(self):
        """It should report healthy"""
        resp = self.client.get("/health")
        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.get_json()["status"], "OK")

    def test_create_counter(self):
        """It should create a counter starting at zero"""
        resp = self.client.post("/counters/foo")
        self.assertEqual(resp.status_code, status.HTTP_201_CREATED)
        self.assertEqual(resp.get_json()["counter"], 0)
        self.assertIn("/counters/foo", resp.headers["Location"])

    def test_create_duplicate_counter(self):
        """It should not create a counter that already exists"""
        self.client.post("/counters/foo")
        resp = self.client.post("/counters/foo")
        self.assertEqual(resp.status_code, status.HTTP_409_CONFLICT)

    def test_read_counter(self):
        """It should read an existing counter"""
        self.client.post("/counters/foo")
        resp = self.client.get("/counters/foo")
        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.get_json()["counter"], 0)

    def test_read_missing_counter(self):
        """It should return 404 for a missing counter"""
        resp = self.client.get("/counters/missing")
        self.assertEqual(resp.status_code, status.HTTP_404_NOT_FOUND)

    def test_list_counters(self):
        """It should list all counters"""
        self.client.post("/counters/foo")
        self.client.post("/counters/bar")
        resp = self.client.get("/counters")
        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.get_json(), {"foo": 0, "bar": 0})

    def test_update_counter(self):
        """It should increment a counter"""
        self.client.post("/counters/foo")
        resp = self.client.put("/counters/foo")
        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.get_json()["counter"], 1)

    def test_update_missing_counter(self):
        """It should return 404 when updating a missing counter"""
        resp = self.client.put("/counters/missing")
        self.assertEqual(resp.status_code, status.HTTP_404_NOT_FOUND)

    def test_delete_counter(self):
        """It should delete a counter"""
        self.client.post("/counters/foo")
        resp = self.client.delete("/counters/foo")
        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)
        resp = self.client.get("/counters/foo")
        self.assertEqual(resp.status_code, status.HTTP_404_NOT_FOUND)
