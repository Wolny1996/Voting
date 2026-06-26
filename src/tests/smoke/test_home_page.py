import pytest


@pytest.mark.smoke
@pytest.mark.ui
def test_should_load_home_page(
    home_page,
) -> None:
    home_page.open()

    assert home_page.is_loaded()