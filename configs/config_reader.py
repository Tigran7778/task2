import json
from typing import Dict


class ConfigReader:
    CONFIG_PATH = 'configs/config.json'
    _instances: Dict[str, "ConfigReader"] = {}

    def __new__(cls, config_path: str = CONFIG_PATH):
        if config_path in cls._instances:
            return cls._instances[config_path]
        # Создаем новый экземпляр
        instance = super().__new__(cls)
        # Сохраняем путь
        instance._config_path = config_path
        # Загружаем конфигурацию
        instance._load_config()
        # Сохраняем в словарь
        cls._instances[config_path] = instance
        return instance

    def __init__(self):
        # Инициализация происходит только один раз
        if not hasattr(self, '_initialized') or not self._initialized:
            self._initialized = True

    def _load_config(self):
        # Загружает конфигурацию из файла.
        with open(self._config_path, 'r', encoding='utf-8') as file:
            self._config = json.load(file)

    def get_url(self):
        return self._config.get('url', '')
