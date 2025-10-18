
from setuptools import setup,find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name="flipkart_recommender",
    version="0.1",
    author="arash",
    packages=find_packages(),
    install_requires = requirements,
)