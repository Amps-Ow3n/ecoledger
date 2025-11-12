from setuptools import setup, find_packages

setup(
    name="ecoledger",
    version="0.1.0",
    author="Ampaire Owen",
    author_email="ampaireowen234@gmail.com",
    description="A CLI tool to track and manage personal carbon footprint.",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/Amps-Ow3n/ecoledger",
    packages=find_packages(),
    install_requires=[
        "typer>=0.9.0",
    ],
    entry_points={
        "console_scripts": [
            "ecoledger=ecoledger.main:app",
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "Operating System :: OS Independent",
        "Environment :: Console",
        "Topic :: Utilities",
    ],
    python_requires=">=3.8",
)
