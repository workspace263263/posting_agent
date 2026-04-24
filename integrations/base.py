from abc import ABC, abstractmethod


class BaseJobBoardIntegration(ABC):
    platform_name: str

    @abstractmethod
    def build_payload(self, job) -> dict:
        raise NotImplementedError

    @abstractmethod
    def post(self, job) -> dict:
        raise NotImplementedError
