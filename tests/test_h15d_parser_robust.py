import bootstrap

from core.planner.parser import TaskParser

parser = TaskParser()

# Test 1: Clean JSON
tasks = parser.parse("""{"description": "test", "tool": "time"}""")
assert len(tasks) == 1
assert tasks[0].description == "test"
print("Test 1 OK — clean JSON")

# Test 2: Noisy LLM output with leading text
tasks = parser.parse("""Berikut hasilnya:

{"description": "test2", "tool": "time"}
""")
assert len(tasks) == 1
assert tasks[0].description == "test2"
print("Test 2 OK — leading text")

# Test 3: Noisy with trailing text
tasks = parser.parse("""{"description": "test3", "tool": "time"}

OK done!
""")
assert len(tasks) == 1
assert tasks[0].description == "test3"
print("Test 3 OK — trailing text")

# Test 4: Array JSON
tasks = parser.parse("""[
    {"description": "a", "tool": "time"},
    {"description": "b", "tool": "time"}
]""")
assert len(tasks) == 2
print("Test 4 OK — array JSON")

# Test 5: Garbled prefix
tasks = parser.parse("""linik

{"description": "test5", "tool": "time"}
""")
assert len(tasks) == 1
assert tasks[0].description == "test5"
print("Test 5 OK — garbled prefix")

# Test 6: No JSON should raise
try:
    parser.parse("Halo apa kabar?")
    assert False, "Should have raised"
except ValueError:
    print("Test 6 OK — no JSON raises ValueError")

print("All parser robustness tests passed!")

