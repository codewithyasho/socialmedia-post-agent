'''
USING PYTHON 3.11.9
'''

from src.crew import ResearchAndBlogCrew


"""Run the Crew"""

inputs = {
    "topic": "The Future of Renewable Energy Technologies",
}

ResearchAndBlogCrew().crew().kickoff(inputs=inputs)
