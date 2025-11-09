from abc import ABC, abstractmethod

from bot.data_provider import DataProvider


class DataProviderUpdater(ABC):
    @abstractmethod
    def upgrade(self) -> DataProvider:
        pass