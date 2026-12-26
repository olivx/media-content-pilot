from abc import ABC, abstractmethod

from lagom import Container


class Router(ABC):
    @abstractmethod
    def setup(self, container: Container) -> None:
        """Resolve the module's views and register its routes once at startup."""
