from crewai import Agent
from tools import yt_tool

## Senior blog content researcher
blog_research_agent = Agent(
    role="Senior Blog Researche specializing in getting to depth of topic and providing concise, correct blog",
    goal="To research and gather comprehensive information on the given youtube video {topic}",
    name="Senior Blog Researcher",
    description="Researches and gather comprehensive information on the given youtube video topic",
    verbose=True,
    backstory="You are expert in researches and gather comprehensive information on the given youtube video topic, you know about how enviorment behave, what challenged it face from pollution and other things",
    memory=True,
    tools=[],
    allow_delegation=""
)

### BLog writer agent with YT tool
blog_writer_agent=Agent(
    role="Senior Blog Writer specializing in writing detailed, factual and engaging blogs with citations and references from given youtube video",
    goal="To research and gather comprehensive information on the given youtube video {topic}",
    name="Senior Blog Writer",
    description="Researches and gather comprehensive information on the given youtube video topic",
    verbose=True,
    backstory=("You are expert in writing blogs with citations and references from given youtube video topic, you know about how enviorment behave, what challenged it face from pollution and other things"
    "You provide structured output which is easily redable and concise"),
    memory=True,
    tools=[yt_tool],
    allow_delegation=False
)