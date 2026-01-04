from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai import LLM
from crewai_tools import SerperDevTool
from dotenv import load_dotenv
import os


# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators


# llm = LLM(
#     model="gpt-4.1",
#     api_key="eef206bac48d05a8e2935ec34b55e13c"
# )

load_dotenv()


OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL")
MODEL = os.getenv("MODEL")
tool = SerperDevTool(api_key=os.getenv("SERPER_API_KEY"))

llm = LLM(
    api_key=OPENAI_API_KEY,
    api_base=OPENAI_BASE_URL,
    model=MODEL
)

@CrewBase
class NewsAgent():
    """NewsAgent crew"""

    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'


    
    # Learn more about YAML configuration files here:
    # Agents: https://docs.crewai.com/concepts/agents#yaml-configuration-recommended
    # Tasks: https://docs.crewai.com/concepts/tasks#yaml-configuration-recommended
    
    # If you would like to add tools to your agents, you can learn more about it here:
    # https://docs.crewai.com/concepts/agents#agent-tools
    
    @agent
    def news_manager(self) -> Agent:
        manager = Agent(
            config=self.agents_config['news_manager'], # type: ignore[index]
            verbose=True,
            allow_delegation=True,
            llm=llm
        )
        return manager

    
    @agent
    def news_fetcher(self) -> Agent:
        return Agent(
            config=self.agents_config['news_fetcher'], # type: ignore[index]
            verbose=True,
            allow_tools=True,
            allow_delegation=True
        )
    @agent
    def news_researcher(self) -> Agent:
        return Agent(
            config=self.agents_config['news_researcher'], # type: ignore[index]
            verbose=True,
            allow_tools=True,
            allow_delegation=True
        )
    @agent
    def news_checker(self) -> Agent:
        return Agent(
            config=self.agents_config['news_checker'], # type: ignore[index]
            verbose=True,
            allow_tools=True,
            allow_delegation=True
        )
    
    @agent
    def content_writer(self) -> Agent:
        return Agent(
            config=self.agents_config['content_writer'], # type: ignore[index]
            verbose=True,
            allow_delegation=True
        )
    
    @agent
    def news_editor(self) -> Agent:
        return Agent(
            config=self.agents_config['news_editor'], # type: ignore[index]
            verbose=True,
            allow_delegation=True
        )
    @agent
    def news_reviewer(self) -> Agent:
        return Agent(
            config=self.agents_config['news_reviewer'], # type: ignore[index]
            verbose=True,
            allow_delegation=True
        )

    @agent
    def news_analyzer(self) -> Agent:
        return Agent(
            config=self.agents_config['news_analyzer'], # type: ignore[index]
            verbose=True,
            allow_tools=True,
            allow_delegation=True
        )
    @agent
    def newsletter_compiler(self) -> Agent:
        return Agent(
            config=self.agents_config['newsletter_compiler'], # type: ignore[index]
            verbose=True,
            allow_delegation=True
        )
   

    # To learn more about structured task outputs,
    # task dependencies, and task callbacks, check out the documentation:
    # https://docs.crewai.com/concepts/tasks#overview-of-a-task

    @task
    def news_management_task(self) -> Task:
        return Task(
            config=self.tasks_config['manage_newsletter'], # type: ignore[index]
        )
    
    @task
    def news_fetch_task(self) -> Task:
        return Task(
            config=self.tasks_config['fetch_news'], # type: ignore[index]
        )
    @task
    def news_research_task(self) -> Task:
        return Task(
            config=self.tasks_config['research_news'], # type: ignore[index]
        )
    
    @task
    def news_check_task(self) -> Task:
        return Task(
            config=self.tasks_config['check_news'], # type: ignore[index]
        )
    
    @task
    def content_writing_task(self) -> Task:
        return Task(
            config=self.tasks_config['writer_news'], # type: ignore[index]
            output_file='news_content.md'
        )
    @task
    def news_editing_task(self) -> Task:
        return Task(
            config=self.tasks_config['edit_news'], # type: ignore[index]
            output_file='edited_news.md'
        )
    
    @task
    def news_reviewing_task(self) -> Task:
        return Task(
            config=self.tasks_config['review_news'], # type: ignore[index]
            output_file='reviewed_news.md'
        )

    @task
    def news_analysis_task(self) -> Task:
        return Task(
            config=self.tasks_config['analyze_news'], # type: ignore[index]
            output_file='news_analysis.md'
        )
    @task
    def newsletter_compilation_task(self) -> Task:
        return Task(
            config=self.tasks_config['compile_newsletter'], # type: ignore[index]
            output_file='final_newsletter.md'
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the NewsAgent crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge
        manager = self.news_manager()
        agents = [
            self.news_editor(),
            self.news_fetcher(),
            self.news_researcher(),
            self.news_checker(),
            self.content_writer(),
            self.news_reviewer(),
            self.news_analyzer(),
            self.newsletter_compiler()
        ]

       

        tasks = [
            self.news_management_task(),
            self.news_fetch_task(),
            self.news_research_task(),
            self.news_check_task(),
            self.content_writing_task(),
            self.news_editing_task(),
            self.news_reviewing_task(),
            self.news_analysis_task(),
            self.newsletter_compilation_task()
        ]
        return Crew(
            agents=agents, # Automatically created by the @agent decorator
            tasks=tasks, # Automatically created by the @task decorator
            manager_agent=manager,
            process=Process.hierarchical,# In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
            #process=Process.sequential,
            verbose=True,
             
        )
