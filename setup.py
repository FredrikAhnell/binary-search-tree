from setuptools import setup, find_packages

setup(
    name="binary_search_tree",
    version="0.1",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
)
