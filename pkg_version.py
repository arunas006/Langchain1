import importlib.metadata
packages = [
    "langchain",
"langchain-core",
"langchain-community",
"langchain-text-splitters",
"langchain-openai",
"openai",
"langchain-google-genai",
"langchain-huggingface",
"sentence-transformers",
"ipykernel",
"python-dotenv",
"faiss-cpu",
"pypdf"

    ]
for pkg in packages:
    try:
        version = importlib.metadata.version(pkg)
        print(f"{pkg}=={version}")
    except importlib.metadata.PackageNotFoundError:
        print(f"{pkg} (not installed)")