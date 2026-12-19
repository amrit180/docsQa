from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env",extra="ignore")
        # Database (docker-compose.yml starts this)
    database_url: str = "postgresql://docsqa:docsqa@localhost:5432/docsqa"

    # Embeddings: "local" runs sentence-transformers on your laptop (free).
    # "hash" is a toy embedder for tests only.
    embedding_provider: str = "local"
    embedding_model: str = "BAAI/bge-small-en-v1.5"
    embedding_dim: int = 384

    # Optional cross-encoder re-ranker (Day 3). Off by default: it is slower.
    rerank_enabled: bool = False
    rerank_model: str = "cross-encoder/ms-marco-MiniLM-L-6-v2"
        # LLM provider: "bedrock" (your AWS account) or "anthropic" (an Anthropic API key).
    llm_provider: str = "bedrock"
    aws_region: str = "ap-south-1"
    # Use ONE way to sign in. Values here are read from .env and passed to the client,
    # because .env is loaded into settings, not into the process environment.
    aws_bearer_token_bedrock: str = ""  # Option A: a Bedrock API key
    aws_access_key_id: str = ""  # Option B: IAM access keys
    aws_secret_access_key: str = ""
    aws_profile: str = ""  # Option C: a named or SSO profile from ~/.aws/config
    # Only for llm_provider=anthropic. Put it in your own .env file. Never commit it.
    anthropic_api_key: str = ""
    # Bedrock needs inference-profile IDs (the "global." prefix); the Anthropic API uses plain names.
    cheap_model: str = "global.anthropic.claude-haiku-5-5"
    strong_model: str = "global.anthropic.claude-sonnet-5-5"
    max_output_tokens: int = 800

    # Prices in USD per million tokens, for the cost view (Day 6).
    # Left at 0 on purpose: copy the current numbers from the Amazon Bedrock pricing page.
    cheap_input_price: float = 0.0
    cheap_output_price: float = 0.0
    strong_input_price: float = 0.0
    strong_output_price: float = 0.0
        # Chunking (Day 1)
    chunk_max_chars: int = 1200
    chunk_overlap_chars: int = 150

    # Retrieval (Day 2-3)
    top_k: int = 5
    candidate_k: int = 20  # how many each retriever returns before fusion
    rrf_k: int = 60  # Reciprocal Rank Fusion constant

    # Semantic cache (Day 6)
    cache_enabled: bool = True
    cache_similarity_threshold: float = 0.93
    cache_ttl_hours: int = 24

    # Agent (Day 5)
    agent_max_steps: int = 5

@lru_cache
def get_settings() -> Settings:
    return Settings()

