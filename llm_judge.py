from pydantic_ai import Agent
from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.providers.openai import OpenAIProvider
from pydantic_evals import Case, Dataset
from pydantic_evals.evaluators import LLMJudge

ollama_judge = OpenAIChatModel(
    model_name='gemma4:latest',
    provider=OpenAIProvider(
        base_url='http://localhost:11434/v1',
        api_key='ollama',
    ),
)

ollama_subject = OpenAIChatModel(
    model_name='gemma4:latest',
    provider=OpenAIProvider(
        base_url='http://localhost:11434/v1',
        api_key='ollama',
    ),
)


ai_agent = Agent(
    ollama_subject,
    instructions='Answer the user question concisely.',
)

dataset = Dataset(
    name='llm_judge_test',
    cases=[
        Case(
            inputs='What is the capital of France? Answer as a sentence',
            # expected_output='Paris',
        ),
        Case(
            inputs='What 1 + 1, answer as a word',
            # expected_output='2',
        ),
    ],
    evaluators=[
        LLMJudge(
            rubric='Response is accurate and helpful',
            include_input=True,
            include_expected_output=True,
            model=ollama_judge,
        )
    ],
)


def task_fn(input: str) -> str:
    return ai_agent.run_sync(input).output


report = dataset.evaluate_sync(task_fn)

report.print(
    include_input=True,
    include_output=True,
    include_expected_output=True,
)