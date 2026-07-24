import bootstrap

from core.runtime.runtime import Runtime
from core.reflection.reflection import ReflectionEngine


runtime = Runtime()

reflection = ReflectionEngine(

    runtime.ai

)

review = reflection.review(

    prompt="Jam berapa sekarang?",

    task="Gunakan tool time",

    result="Saat ini pukul 08:15"

)

print(

    review.to_dict()

)

assert review.score >= 0

print("ReflectionEngine OK")