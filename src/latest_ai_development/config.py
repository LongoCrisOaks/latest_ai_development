import os

azure_config = dict(
    llm=dict(
        provider="azure_openai",
        config=dict(
            model=os.environ["AZURE_LLM_MODEL"],
            api_key=os.environ["AZURE_API_KEY"],
            base_url=os.environ["AZURE_API_BASE"],
            api_version=os.environ["AZURE_API_VERSION"],
            temperature=0.2,
        ),
    ),
    embedder=dict(
        provider="azure_openai",
        config=dict(
            deployment_name=os.environ["AZURE_EMBEDDING_MODEL"],
            api_key=os.environ["AZURE_API_KEY"],
            api_base=os.environ["AZURE_API_BASE"],
        )
    )
)