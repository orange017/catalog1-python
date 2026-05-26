from setuptools import setup, find_packages

setup(
    name="catalog1",
    version="0.1.0",
    description="Python bindings for catalog1",
    author="",
    packages=find_packages(),
    include_package_data=True,
    package_data={
        "catalog1": [
            "bin/*.so",
            "bin/*.dll",
        ],
    },
    zip_safe=False,
)