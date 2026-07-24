import bootstrap

from core.reflection.review import ReviewResult

review = ReviewResult(

    success=False,

    score=0.4,

    retry=True,

    corrected_prompt="Ambil waktu lokal.",

    corrected_args={

        "timezone":"Asia/Jakarta"

    }

)

assert review.retry

assert review.corrected_args["timezone"] == "Asia/Jakarta"

print(review.to_dict())

print("SelfCorrection OK")

