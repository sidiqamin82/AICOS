import bootstrap

from core.runtime.runtime import Runtime


runtime = Runtime()


print()
print("========== CONTEXT ==========")

runtime.memory.working.add(

    "Current task: Research TikTok trends"

)

runtime.memory.session.add(

    "User prefers Indonesian language"

)

runtime.memory.project.add(

    "Project: AICOS"

)

runtime.memory.knowledge.add(

    "TikTok hooks under 3 seconds improve retention"

)

context = runtime.context.build(

    agent="research",

    user="Sidiq",

    project="AICOS",

    task="Find viral TikTok content"

)

print(context)


print()
print("========== PROMPT ==========")

prompt = runtime.prompt.builder.build(

    agent="research",

    context=context

)

print(prompt)


print()
print("========== AI ==========")

result = runtime.ai.ask(

    prompt

)

print(result)