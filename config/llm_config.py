from langchain_openai import ChatOpenAI,OpenAIEmbeddings
from pydantic import SecretStr
from environment_config import settings

embedding_generator = OpenAIEmbeddings(
    model=settings.OPENAI_DEFAULT_EMBEDDING_MODEL,
    base_url=settings.AI_API_BASE_URL,
    api_key=SecretStr(settings.AI_API_KEY)
)

llm = ChatOpenAI(
    model=settings.OPENAI_DEFAULT_MODEL,
    base_url=settings.AI_API_BASE_URL,
    api_key=SecretStr(settings.AI_API_KEY)
)
