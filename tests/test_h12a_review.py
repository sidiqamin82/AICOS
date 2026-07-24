import bootstrap

from core.reflection.review import ReviewResult


review = ReviewResult(

    success=False,

    score=0.35,

    feedback="Tool gagal mengambil data.",

    retry=True,

    corrected_prompt="Coba gunakan tool time lagi."

)

assert review.success is False

assert review.retry is True

assert review.score == 0.35

print(review.to_dict())

print("ReviewResult OK")