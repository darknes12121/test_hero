from handlers import get_about_me_text


def test_get_about_me_text():
    result = get_about_me_text()
    assert isinstance(result, str)
    assert "Привіт!" in result
    assert "[Ваше ім'я]" in result