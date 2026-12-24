import pytest
from pydantic import ValidationError

from apps.libs.database.settings import DatabaseSettings


def test_database_settings_require_only_database_fields(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("DB_NAME", "test")
    monkeypatch.setenv("DB_USER", "local")
    monkeypatch.setenv("DB_PORT", "55433")
    monkeypatch.delenv("DB_PASSWORD", raising=False)
    with pytest.raises(ValidationError):
        DatabaseSettings()
    monkeypatch.setenv("DB_PASSWORD", "test-only")
    settings = DatabaseSettings()
    assert settings.port == 55433
    assert "test-only" not in repr(settings)
    monkeypatch.setenv("DB_PORT", "65536")
    with pytest.raises(ValidationError):
        DatabaseSettings()
