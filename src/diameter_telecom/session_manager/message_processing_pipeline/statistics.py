from .base import ProcessingStage
from .constants import STAGE_STATISTICS
from ..message_processing_context import MessageProcessingContext


class StatisticsStage(ProcessingStage):
    """Collects per-message statistics (e.g. result code counts)."""

    def __init__(self):
        super().__init__(STAGE_STATISTICS)

    def execute(self, context: MessageProcessingContext) -> None:
        """Increment result_code_count for this message's result code."""
        if context.statistics is None:
            return
        result_code_count = context.statistics.get("result_code_count")
        if result_code_count is None:
            return
        if context.result_code is not None:
            code = context.result_code
            result_code_count[code] = result_code_count.get(code, 0) + 1
            self.log_stage(context, "debug", f"result_code_count[{code}] = {result_code_count[code]}")
