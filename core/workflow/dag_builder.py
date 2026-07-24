class DAGBuilder:

    def __init__(self):

        self.dep_rules = {

            "Research": [],

            "Creative": ["Research"],

            "Thumbnail": [],

            "Caption": ["Creative"],

            "QA": ["Creative"],

            "Publish": ["QA"]

        }

    def build(

        self,

        tasks

    ):

        agent_to_ids = {}

        for task in tasks:

            if task.agent:

                agent_to_ids.setdefault(

                    task.agent,

                    []

                ).append(task.id)

        for task in tasks:

            agent = task.agent

            if agent and agent in self.dep_rules:

                deps = []

                for dep_agent in self.dep_rules[agent]:

                    if dep_agent in agent_to_ids:

                        deps.extend(

                            agent_to_ids[dep_agent]

                        )

                task.depends = deps

        return tasks

