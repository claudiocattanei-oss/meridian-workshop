"""
Tests for the restocking recommendations API endpoint (R2).
"""
import pytest


class TestRestockingEndpoints:
    """Test suite for restocking recommendation endpoints."""

    def test_get_restocking_recommendations(self, client):
        """Test getting restocking recommendations returns a list."""
        response = client.get("/api/restocking")
        assert response.status_code == 200

        data = response.json()
        assert isinstance(data, list)
        assert len(data) > 0

    def test_restocking_item_structure(self, client):
        """Test that each recommendation has all required fields."""
        response = client.get("/api/restocking")
        data = response.json()

        required_fields = [
            "sku", "name", "category", "warehouse",
            "quantity_on_hand", "forecasted_demand", "days_remaining",
            "restock_quantity", "unit_cost", "estimated_cost", "urgency"
        ]

        for item in data:
            for field in required_fields:
                assert field in item, f"Missing field '{field}' in restocking item"

    def test_restocking_data_types(self, client):
        """Test that numeric fields have correct types."""
        response = client.get("/api/restocking")
        data = response.json()

        for item in data:
            assert isinstance(item["quantity_on_hand"], int)
            assert isinstance(item["forecasted_demand"], int)
            assert isinstance(item["days_remaining"], (int, float))
            assert isinstance(item["restock_quantity"], int)
            assert isinstance(item["unit_cost"], (int, float))
            assert isinstance(item["estimated_cost"], (int, float))

    def test_restocking_non_negative_values(self, client):
        """Test that all numeric fields are non-negative."""
        response = client.get("/api/restocking")
        data = response.json()

        for item in data:
            assert item["quantity_on_hand"] >= 0
            assert item["forecasted_demand"] > 0
            assert item["days_remaining"] >= 0
            assert item["restock_quantity"] > 0
            assert item["unit_cost"] >= 0
            assert item["estimated_cost"] >= 0

    def test_restocking_urgency_values(self, client):
        """Test that urgency field has valid values."""
        response = client.get("/api/restocking")
        data = response.json()

        valid_urgencies = ["critical", "high", "medium", "low"]

        for item in data:
            assert item["urgency"] in valid_urgencies, \
                f"Invalid urgency '{item['urgency']}' for {item['sku']}"

    def test_restocking_estimated_cost_calculation(self, client):
        """Test that estimated_cost equals restock_quantity * unit_cost."""
        response = client.get("/api/restocking")
        data = response.json()

        for item in data:
            expected_cost = round(item["restock_quantity"] * item["unit_cost"], 2)
            assert abs(item["estimated_cost"] - expected_cost) < 0.01, \
                f"Cost mismatch for {item['sku']}: {item['estimated_cost']} != {expected_cost}"

    def test_restocking_sorted_by_days_remaining(self, client):
        """Test that results are sorted ascending by days_remaining (most urgent first)."""
        response = client.get("/api/restocking")
        data = response.json()

        days = [item["days_remaining"] for item in data]
        assert days == sorted(days), "Restocking results should be sorted by days_remaining ascending"

    def test_restocking_critical_urgency_threshold(self, client):
        """Test that items with <= 15 days remaining are marked critical."""
        response = client.get("/api/restocking")
        data = response.json()

        for item in data:
            if item["days_remaining"] <= 15:
                assert item["urgency"] == "critical", \
                    f"{item['sku']} has {item['days_remaining']} days remaining but urgency is {item['urgency']}"

    def test_restocking_filter_by_warehouse(self, client):
        """Test filtering restocking recommendations by warehouse."""
        response = client.get("/api/restocking?warehouse=Tokyo")
        assert response.status_code == 200

        data = response.json()
        for item in data:
            assert item["warehouse"] == "Tokyo"

    def test_restocking_filter_by_category(self, client):
        """Test filtering restocking recommendations by category."""
        response = client.get("/api/restocking?category=Sensors")
        assert response.status_code == 200

        data = response.json()
        for item in data:
            assert item["category"].lower() == "sensors"

    def test_restocking_filter_combined(self, client):
        """Test filtering by both warehouse and category."""
        response = client.get("/api/restocking?warehouse=London&category=Sensors")
        assert response.status_code == 200

        data = response.json()
        for item in data:
            assert item["warehouse"] == "London"
            assert item["category"].lower() == "sensors"

    def test_restocking_all_filter_returns_full_list(self, client):
        """Test that warehouse=all and category=all returns same as no filter."""
        response_no_filter = client.get("/api/restocking")
        response_all_filter = client.get("/api/restocking?warehouse=all&category=all")

        assert response_no_filter.status_code == 200
        assert response_all_filter.status_code == 200

        assert response_no_filter.json() == response_all_filter.json()
