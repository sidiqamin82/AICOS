from dataclasses import dataclass


@dataclass
class ReviewResult:

    success: bool

    score: float = 1.0

    feedback: str = ""

    retry: bool = False

    corrected_prompt: str | None = None

    corrected_args: dict | None = None

    def to_dict(self):

        return {

            "success": self.success,

            "score": self.score,

            "feedback": self.feedback,

            "retry": self.retry,

            "corrected_prompt": self.corrected_prompt,

            "corrected_args": self.corrected_args

        }
