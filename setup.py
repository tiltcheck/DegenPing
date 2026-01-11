# Copyright (c) 2025 jmenichole
# All rights reserved.

from setuptools import setup, find_packages

setup(
    name="degenping",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        "PyQt6>=6.0",
        "requests>=2.28",
        "pytesseract>=0.3",
        "Pillow>=9.0",
    ],
    entry_points={
        "console_scripts": [
            "degenping=degenping.__main__:main",
        ],
    },
    author="jmenichole",
    description="Degen balance + keyword alerts",
    license="Proprietary",
)