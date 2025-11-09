from setuptools import setup, find_packages

setup(
    name="cortex-cli",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "typer",
        "textual",
        "rich",
    ],
    entry_points={
        "console_scripts": [
            "ctx=cortex.main:app",
        ],
    },
    python_requires=">=3.10",
    author="Cortex Team",
    description="A context-aware command-line utility for managing project-specific commands",
    long_description=open("README.md").read() if open("README.md", "r") else "",
    long_description_content_type="text/markdown",
)