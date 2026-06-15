from crewai import Task
from tools import yt_tool
from agents import blog_research_agent,blog_writer_agent

## Research Task
research_task=Task(
    description=("Indentify the video{topic}"
    "Get all information on the topic {topic} from channel using tools"
    "make sure you get as much as information"),
    expected_output="A concise, accurate, logical 2 paragraphs report based on {topic} of video content",
    agent=blog_research_agent,
    tools=[yt_tool],
    async_execution=False
)

write_blog_task=Task(
    description=("Get  information on the topic {topic} from channel using tools"
    ),
    expected_output="A well structured, factually correct, engaging blog based on {topic} of video content and create content for blog under 500 words",
    agent=blog_writer_agent,
    tools=[yt_tool],
    async_execution=False,
    output_file='new-blog-post.md'
)