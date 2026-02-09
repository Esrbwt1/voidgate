from setuptools import setup, find_packages

setup(
    name="voidgate",
    version="0.1.0",
    description="The Kill Switch for Agentic AI. Remote blocking and semantic firewalls.",
    long_description=open("README.md", "r").read() if open("README.md", "r") else "Secure your AI Agents.",
    long_description_content_type="text/markdown",
    author="VoidGate Systems",
    author_email="security@voidgate.systems",
    url="https://github.com/voidgate-systems/voidgate",
    packages=find_packages(),
    install_requires=[
        "upstash-redis>=1.0.0",
        "requests>=2.0.0",
        "pydantic>=2.0.0"
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Security",
    ],
    python_requires='>=3.8',
)