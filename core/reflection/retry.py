from core.reflection.review import ReviewResult


class RetryPolicy:

    def __init__(

        self,

        max_retry=2,

        min_score=0.7

    ):

        self.max_retry = max_retry

        self.min_score = min_score

    def should_retry(

        self,

        review: ReviewResult,

        attempt

    ):

        if attempt >= self.max_retry:

            return False

        if review.retry:

            return True

        if review.score < self.min_score:

            return True

        return False