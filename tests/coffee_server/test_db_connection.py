from unittest.mock import patch


def test_mock_function_v0():
    with patch("src.coffee_server.db_connection.get_data_from_api", return_value={"value": 999}):
        from src.coffee_server.db_connection import get_data_from_api
        result = get_data_from_api()
        assert result["value"] == 999


@patch("src.coffee_server.db_connection.get_data_from_api", return_value={"value": 999})
def test_mock_function_v1(mock_get_data):
    from src.coffee_server.db_connection import get_data_from_api
    result = get_data_from_api()
    assert result["value"] == 999


@patch("src.coffee_server.db_connection.get_data_from_api")
def test_mock_function_v2(mock_get_data):
    mock_get_data.return_value = {"value": 995}
    from src.coffee_server.db_connection import get_data_from_api
    result = get_data_from_api()
    assert result["value"] == 995


def test_mock_function_v3(mocker):
    mocker.patch("src.coffee_server.db_connection.get_data_from_api", return_value={"value": 999})
    from src.coffee_server.db_connection import get_data_from_api
    result = get_data_from_api()
    assert result["value"] == 999
