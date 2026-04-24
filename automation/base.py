from abc import ABC, abstractmethod


class BasePlatformPoster(ABC):
    @abstractmethod
    def post_job(self, payload: dict) -> dict:
        raise NotImplementedError
