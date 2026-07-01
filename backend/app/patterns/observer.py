from ..interfaces import ISubject, IObserver


class AlertPublisher(ISubject):
    def __init__(self) -> None:
        self._observers: list[IObserver] = []

    def attach(self, observer: IObserver) -> None:
        if observer not in self._observers:
            self._observers.append(observer)

    def detach(self, observer: IObserver) -> None:
        if observer in self._observers:
            self._observers.remove(observer)

    def notify(self, event: dict) -> None:
        for observer in self._observers:
            observer.update(event)
