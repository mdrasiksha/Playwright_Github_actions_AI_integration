import pytest

@pytest.fixture
def sample_data():
    print("\nSetup: Preparing test data")
    yield {"username": "standard_user"}
    print("\nTeardown: Cleaning up test data")
def test_user_data(sample_data):
    assert sample_data["username"] == "standard_user"
    print("Test executed successfully")