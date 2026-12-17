import pytest

from src.generator import generate_image


def test_mock_backend_returns_requested_size():
    image, path, backend = generate_image(
        "a red bus at sunset", backend="mock", width=256, height=192, save=False
    )
    assert backend == "mock"
    assert path is None
    assert image.size == (256, 192)


def test_same_prompt_and_seed_is_reproducible():
    a, _, _ = generate_image("mountain lake", backend="mock", seed=42, width=128, height=128, save=False)
    b, _, _ = generate_image("mountain lake", backend="mock", seed=42, width=128, height=128, save=False)
    assert list(a.getdata()) == list(b.getdata())


def test_empty_prompt_is_rejected():
    with pytest.raises(ValueError):
        generate_image("   ", backend="mock", save=False)


def test_unknown_backend_is_rejected():
    with pytest.raises(ValueError):
        generate_image("anything", backend="not-a-backend", save=False)
