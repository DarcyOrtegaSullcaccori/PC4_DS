from abc import ABC, abstractmethod


class IObserver(ABC):
    @abstractmethod
    def update(self, event: dict) -> None: ...


class ISubject(ABC):
    @abstractmethod
    def attach(self, observer: "IObserver") -> None: ...

    @abstractmethod
    def detach(self, observer: "IObserver") -> None: ...

    @abstractmethod
    def notify(self, event: dict) -> None: ...


class ISearchStrategy(ABC):
    @abstractmethod
    def search(self, metadata: dict) -> list[dict]: ...


class ICaregiverState(ABC):
    @abstractmethod
    def name(self) -> str: ...

    @abstractmethod
    def toggle_alerts(self, caregiver: "object") -> None: ...
