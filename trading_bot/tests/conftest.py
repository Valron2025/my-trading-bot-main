from unittest.mock import Mock

import pytest

from t_tech.invest.grpc.base_service import BaseService


@pytest.fixture
def patch_base_service_init(mocker):
    """Фикстура подменяет __init__ BaseService для тестов.

    Использует pytest-mock для патчинга конструктора базового
    сервиса T-Invest API, чтобы не создавать реальное gRPC-соединение.

    Args:
        mocker: Фикстура pytest-mock для создания моков.

    Yields:
        None: Управление тестом после применения патча.
    """
    def fake_base_init(self, channel, metadata):
        self._metadata = metadata
        self._stub = Mock()

    mocker.patch.object(BaseService, "__init__", new=fake_base_init)
