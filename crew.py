from crewai import Process, Crew
from agents import blog_research_agent,blog_writer_agent
from tasks import research_task,write_blog_task

## making crew with config

crew= Crew(
    agents=[blog_research_agent,blog_writer_agent],
    tasks=[research_task,write_blog_task],
    process=Process.sequential,
    verbose=True,
    memory=False,
    cache=True,
    max_rpm=100,
    share_crew=True
)

## start task execution process with feedback

if __name__ == "__main__":
    result=crew.kickoff(inputs={'topic':'Global Warming'})
    print(result)