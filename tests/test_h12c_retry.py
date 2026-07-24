import bootstrap

from core.reflection.retry import RetryPolicy
from core.reflection.review import ReviewResult


policy = RetryPolicy(

    max_retry=3,

    min_score=0.8

)

review = ReviewResult(

    success=False,

    score=0.45,

    retry=False

)

assert policy.should_retry(

    review,

    0

)

assert policy.should_retry(

    review,

    1

)

assert policy.should_retry(

    review,

    2

)

assert not policy.should_retry(

    review,

    3

)

print("RetryPolicy OK")