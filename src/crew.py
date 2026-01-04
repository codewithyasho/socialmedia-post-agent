'''
USING PYTHON 3.11.9
'''

from crewai import Agent, Crew, Task, Process
from crewai.project import CrewBase, agent, task, crew
from crewai.agents.agent_builder.base_agent import BaseAgent
from dotenv import load_dotenv
load_dotenv()


# Define the class for the crew
@CrewBase
class ResearchAndBlogCrew():

    # define for the crew method
    agents: list[BaseAgent]
    tasks: list[Task]

    # define the paths of config files
    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    # =========== AGENTS ===========

    @agent
    def blog_writer(self) -> Agent:
        return Agent(
            config=self.agents_config["blog_writer"],
        )

    @agent
    def linkedin_post_writer(self) -> Agent:
        return Agent(
            config=self.agents_config["linkedin_post_writer"],
        )

    @agent
    def twitter_post_writer(self) -> Agent:
        return Agent(
            config=self.agents_config["twitter_post_writer"],
        )

    @agent
    def medium_article_writer(self) -> Agent:
        return Agent(
            config=self.agents_config["medium_article_writer"],
        )

    @agent
    def youtube_script_writer(self) -> Agent:
        return Agent(
            config=self.agents_config["youtube_script_writer"],
        )

    # =========== TASKS ===========
    # order of tasks matters

    @task
    def blog_writing_task(self) -> Task:
        return Task(
            config=self.tasks_config["blog_writing_task"],
            output_file="outputs/blog_post.md",
        )

    @task
    def linkedin_post_task(self) -> Task:
        return Task(
            config=self.tasks_config["linkedin_post_task"],
            output_file="outputs/linkedin_post.md",
        )

    @task
    def twitter_post_task(self) -> Task:
        return Task(
            config=self.tasks_config["twitter_post_task"],
            output_file="outputs/twitter_post.md",
        )

    @task
    def medium_article_task(self) -> Task:
        return Task(
            config=self.tasks_config["medium_article_task"],
            output_file="outputs/medium_article.md",
        )

    @task
    def youtube_script_task(self) -> Task:
        return Task(
            config=self.tasks_config["youtube_script_task"],
            output_file="outputs/youtube_script.md",
        )

    # =========== CREW ===========

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
