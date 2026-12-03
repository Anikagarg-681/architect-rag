
import importlib.util


def test_architect_rag_package_is_available():
    """Verify that the architect_rag package is importable."""
    spec = importlib.util.find_spec("architect_rag")

    assert spec is not None
