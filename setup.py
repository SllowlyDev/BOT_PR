from setuptools import setup, Extension
from Cython.Build import cythonize

extensions = [
    Extension(
        name="pr3",
        sources=["pr3.py"]
    )
]

setup(
    name="pr3",
    ext_modules=cythonize(
        extensions,
        compiler_directives={
            "language_level": "3"
        }
    )
)
