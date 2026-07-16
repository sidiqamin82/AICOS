import bootstrap

from core.parser.json_parser import JSONParser


text = """

Halo.

{
    "trend":"Storytelling",
    "hook":"3 Detik Pertama",
    "confidence":95
}

Terima kasih.

"""

parser = JSONParser()

result = parser.parse(

    text

)

print()

print("========== JSON ==========")

print(result)