from crewai import Task

class NicheMinerTasks:

    def discovery_task(self, agent, target_segment):
        return Task(
            description=f"""
            1. FOCUS EXCLUSIVELY on this Market Segment: "{target_segment}".
            2. SEARCH GOAL: Stop searching for "forms" or "paperwork." Start searching for "manual data entry," 
               "repetitive click work," "missing software integrations," and "workflow bottlenecks."
            3. THE FILTER: IF the solution is a static file (PDF/Excel), IGNORE IT. Only return ideas that require CODE execution.
            4. IGNORE: Content, Courses, Coaching, and Templates.
            5. IDENTIFY 10 specific problems that can be solved with a single-feature Micro-Tool (Scripts, Browser Extensions, Bots, API Wrappers, or Micro-SaaS).
            6. OUTPUT: A numbered list of 10 Micro-Tool ideas.
            """,
            expected_output=f"A list of 10 specific Micro-Tool ideas for {target_segment} that require code execution.",
            agent=agent
        )

    def research_task(self, agent, niche_selection):
        return Task(
            description=(
                f"1. ANALYZE the specific tool idea: '{niche_selection}'.\n"
                "2. NEW FOCUS: Hunt for 'Technical Friction.' Look for forum posts where users say: "
                "'I wish X software talked to Y,' 'I hate copy-pasting this data,' or 'Why isn't there an API for this?'\n"
                "3. FIND EVIDENCE: Locate technical forums (Reddit, StackOverflow, niche dev communities) where people are asking for this automation.\n"
                "4. OUTPUT: 5 specific technical automation gaps with source evidence."
            ),
            expected_output="5 detailed technical friction points with direct source quotes or URLs.",
            agent=agent
        )

    def evaluation_task(self, agent, context_task):
        return Task(
            description=(
                "1. THE 'BUILDABILITY' TEST: Replace the 'Noun Test' with a 'Code Test.' "
                "Ask: 'Can a single developer build this MVP in 2 weeks?' (e.g., Python script, Chrome Extension, Zapier App).\n"
                "2. REJECT: Complex platforms (Social Networks, Marketplaces).\n"
                "3. ACCEPT: Single-feature tools (Calculators, Scrapers, Converters, Bots).\n"
                "4. DECIDE: Select the single best winning Micro-Tool opportunity.\n"
                "5. DEFINE THE TOOL TYPE: Is it a CLI tool? A Browser Extension? A Bot? A Micro-SaaS?"
            ),
            expected_output="The Single Winning Micro-Tool Idea defined by its technical feasibility.",
            agent=agent,
            context=[context_task]
        )

    def plan_task(self, agent, context_task):
        return Task(
            description=(
                "1. READ the Winning Micro-Tool defined by The Judge.\n"
                "2. MVP DEFINITION: The output must describe the Logic Flow (Input -> Script Process -> Output), not a document structure.\n"
                "3. WRITE the 'Fake Door' Script: A technical teaser for a forum (e.g., 'I wrote a Python script that automates X, who wants the repo?').\n"
                "4. FORMAT: Clear, copy-pasteable execution plan."
            ),
            expected_output="A technical validation plan for a Micro-SaaS/Tool based on logic flow.",
            agent=agent,
            context=[context_task]
        )