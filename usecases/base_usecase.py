import abc
import logging
from typing import Any, Generic, TypeVar

InputSchema = TypeVar("InputSchema")
OutputSchema = TypeVar("OutputSchema")


class BaseUsecase(abc.ABC, Generic[InputSchema, OutputSchema]):
    def __init__(self):
        self.usecase_name = self.__class__.__name__
        self.logger: logging.Logger = logging.getLogger(self.usecase_name)

    def getCustomLogger(self, logs: logging.Logger):
        self.logger = logging.getLogger(self.usecase_name)

    @abc.abstractmethod
    async def _run(self, request: InputSchema, **kwargs: Any) -> OutputSchema:
        pass

    async def execute(self, request: InputSchema, **kwargs: Any) -> OutputSchema:
        return await self._run(request, **kwargs)
