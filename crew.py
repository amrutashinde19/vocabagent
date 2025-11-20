from crewai import Crew, Task
from agents.vocab_agent import get_vocab_agent
from agents.meaning_agent import get_meaning_agent

def create_crew():
    vocab_agent = get_vocab_agent()
    meaning_agent = get_meaning_agent()

    task1 = Task(
        description="Simplify this word meaning: '{{word}}'",
        agent=vocab_agent
    )

    task2 = Task(
        description="Give dictionary meaning for: '{{word}}'",
        agent=meaning_agent
    )

    return Crew(
        agents=[vocab_agent, meaning_agent],
        tasks=[task1, task2]
    )
