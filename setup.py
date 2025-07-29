from setuptools import setup, find_packages

setup(
    name="generation",
    version="0.1.0",
    description="Unified LLM client interface for OpenAI, Anthropic, and Ollama",
    author="Your Name",
    author_email="your.email@example.com",
    packages=find_packages(),
    install_requires=[
        "openai",
        "anthropic",
        "requests",
        "pyyaml",
        "python-dotenv"
    ],
    python_requires=">=3.8",
    include_package_data=True,
)