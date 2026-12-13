from password import validate_password
import pytest

@pytest.mark.parametrize("passwords, right", [

    (True, TypeError),
    (False, TypeError),
    (None, TypeError),
    (123, TypeError),
    (134.25, TypeError),
    (['asdhjgS5re', 'syyut6'], TypeError),

    ("", False),
    ("576", False),
    ("Alf1", False),
    ("rteqw", False),

    ("hgdjsfgfdas5746", False),
    ("fghfhgf54", False),
    ("1562", False),

    ("Aiadgjhsf", False),
    ("aifjhfdvsgasfg", False),

    ('Aytg98jh', True),
    ('jhgjHghg67', True),
    ('DTuyijhgsa76', True),
    ('jhgGFT5438jh', True)
])
def test_validate_password(passwords, right):
    if right is TypeError:
        with pytest.raises(TypeError):
            validate_password(passwords)
    else:
        assert validate_password(passwords) == right, f"Входной пароль {passwords} ожидалось {right}"
