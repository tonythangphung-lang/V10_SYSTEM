from setuptools import setup, find_packages
import pathlib

HERE = pathlib.Path(__file__).parent
README = (HERE / "README.md").read_text(encoding="utf-8")

setup(
    name="gemini-arsenal",
    version="1.0.0",
    author="Gemini Team",
    author_email="contact@gemini-team.com",
    description="AI-powered mathematics assessment system with context-aware OCR correction",
    long_description=README,
    long_description_content_type="text/markdown",
    url="https://github.com/your-username/gemini-arsenal",
    project_urls={
        "Bug Tracker": "https://github.com/your-username/gemini-arsenal/issues",
        "Documentation": "https://github.com/your-username/gemini-arsenal/wiki",
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Education",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Education :: Computer Aided Instruction (CAI)",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    python_requires=">=3.8",
    install_requires=[
        "opencv-python>=4.8.0",
        "numpy>=1.24.0",
        "easyocr>=1.6.2",
        "python-Levenshtein>=0.21.0",
        "sympy>=1.12",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
            "black>=23.0.0",
            "flake8>=6.0.0",
            "isort>=5.12.0",
            "mypy>=1.0.0",
            "pre-commit>=3.0.0",
        ],
        "docs": [
            "sphinx>=7.0.0",
            "sphinx-rtd-theme>=1.0.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "gemini-arsenal=gemini_arsenal.cli:main",
        ],
    },
    include_package_data=True,
    package_data={
        "gemini_arsenal": [
            "data/*.json",
            "data/student_profiles/*.json",
        ],
    },
)
