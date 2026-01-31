"""
FILE: setup.py
MÔ TẢ: Setup script cho package V6.0
"""

from setuptools import setup, find_packages

setup(
    name="v6-zero-cost",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        'numpy>=1.21.0',
        'pandas>=1.3.0',
        'flask>=2.0.0'
    ]
)
