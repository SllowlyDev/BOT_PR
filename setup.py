from setuptools import setup, Extension
from Cython.Build import cythonize

extensions = [
    Extension(
        name="pr2",
        sources=["pr2.py"]
    )
]

setup(
    name="pr2",
    ext_modules=cythonize(
        extensions,
        compiler_directives={
            "language_level": "3"
        }
    )
)
