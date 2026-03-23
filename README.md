# CURED4NLG-LLM

Generate and evaluate outputs with large language models and reasoning models for the task of table-to-text generation using the CURED4NLG dataset.

## Set up Python environment

```sh
conda create -n llm-data2text python=3.12
conda activate llm-data2text

# install requirements
pip install llm
pip install ollama
pip install openai
```

## Create data directory

Create a directory called `data/` and copy the table and text data for [CURED4NLG-v1](https://github.com/cured4nlg/cured4nlg-v1) and [CURED4NLG-v2](https://github.com/cured4nlg/cured4nlg-v2).

```sh
mkdir -p data/v{1,2}
```

## Create directories for inputs, outputs and prompts for LLM generation

```sh
mkdir -p gen/inputs/v{1,2}
mkdir -p gen/outputs/v{1,2}
mkdir -p gen/prompts/v{1,2}
