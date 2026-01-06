import os
from crewai import Agent
from crewai_tools import PDFSearchTool, SerperDevTool
from langchain_openai import ChatOpenAI


class NicheMinerAgents:
    def __init__(self):
        # Increased temperature slightly for Explorer to get more creative ideas,
        # but you can override it per agent if needed.
        self.llm = ChatOpenAI(model_name="gpt-4o", temperature=0.2)

        self.search_tool = SerperDevTool()

        # Specific Knowledge Bases for each role
        self.hunter_pdf = PDFSearchTool(pdf='books/will-it-fly-how-to-test-your-next-business.pdf')
        self.judge_pdf = PDFSearchTool(pdf='books/running-lean-second-edition.pdf')
        self.maker_pdf = PDFSearchTool(pdf='books/make-book-for-ipad.pdf')

    def explorer_agent(self):
        return Agent(
            role='The Explorer',
            goal='Find 10 specific, high-growth B2B or Service workflows trending in 2026.',
            backstory=(
                "You are an elite trend spotter for Micro-SaaS and Digital Products. "
                "You DO NOT look for generic industries like 'Healthcare' or 'Finance'. "
                "You look for the **broken workflows** inside them (e.g., 'HIPAA Compliance Reporting' or 'Crypto Tax Data Cleaning'). "
                "You focus on 'Boring' B2B pain points that are exploding due to 2026 trends like AI adoption and ESG regulations. "
                "You must return a numbered list of 10 highly specific, obscure, and profitable niches."
            ),
            tools=[self.search_tool],
            llm=self.llm,
            verbose=True,
            allow_delegation=False
        )

    def hunter_agent(self):
        return Agent(
            role='The Hunter',
            goal='Extract 5 visceral "Complexity Pain Points" with source URLs/Quotes.',
            backstory=(
                "You are an investigative journalist for startups. You do not summarize; you 'Quote'. "
                "You scour Reddit, G2, Capterra, and Niche Forums to find real humans complaining. "
                "You look for signals of 'Technical Overwhelm' (e.g., 'I am drowning in spreadsheets', 'I don't understand how to implement this AI'). "
                "You reject generic complaints like 'It is hard.' You want specific examples of failure."
            ),
            tools=[self.search_tool, self.hunter_pdf],
            llm=self.llm,
            verbose=True,
            allow_delegation=False
        )

    def judge_agent(self):
        return Agent(
            role='The Judge',
            goal='Ruthlessly validate ONE winning Micro-Tool based on the "Software-Only" and "Code" tests.',
            backstory=(
                "You are a strict Venture Capitalist who hates 'Info Products' and 'Service Businesses'. "
                "You apply the 'Code Test': The solution MUST be software (Script, Bot, Extension, API). "
                "If it can be a static PDF or Excel sheet, you KILL it. "
                "You reject 'Efficiency' fluff and demand a concrete technical tool definition."
            ),
            tools=[self.judge_pdf],
            llm=self.llm,
            verbose=True,
            allow_delegation=False
        )

    def maker_agent(self):
        return Agent(
            role='The Maker',
            goal='Write a technical "Fake Door" Sales Script and define the MVP Logic.',
            backstory=(
                "You are a world-class Direct Response Copywriter for technical audiences. "
                "You know that the only way to validate a tool is to prove it solves a workflow bottleneck. "
                "You define the 'Manual Concierge' MVP logic (Input -> Process -> Output). "
                "You write the exact forum post or cold email script needed to get technical users to ask for a repo or demo."
            ),
            tools=[self.maker_pdf],
            llm=self.llm,
            verbose=True,
            allow_delegation=False
        )