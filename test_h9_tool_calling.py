import bootstrap

from core.runtime.runtime import Runtime

runtime = Runtime()

response = runtime.ask(

"""
Hari ini tanggal berapa?

JANGAN menebak.

WAJIB memakai tool yang tersedia.

Kalau tidak memakai tool berarti jawaban salah.
"""

)

print("=" * 80)

print(response.answer)

print("=" * 80)