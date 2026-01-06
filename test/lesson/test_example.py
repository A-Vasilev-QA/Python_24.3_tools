import pytest


def test_first():
    @pytest.mark.first
    def test_first():
        assert "hello" in "hello world"

    def test_second():
        assert len("hello") == 5
