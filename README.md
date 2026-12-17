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
```

## Preprocess for LLM generation

```sh
cd scripts/

# global and regional data (v1)
bash preprocess/v1-countries-concat.sh
python preprocess/v1-global-regional.py

# global and regional data (v2)
python preprocess/v2-global-regional.py

# hospitalisations and icu data (v2)
python preprocess/v2-hos-icu.py

# test positivity rate (tpr) data (v2)
python preprocess/v2-tpr.py

# vaccination uptake data (v2)
python preprocess/v2-vac.py

# variants-of-concern (voc) data (v2)
python preprocess/v2-voc.py

# variants of interest / variants under monitoring (voi/vum) data (v2)
python preprocess/v2-voi-vum.py
```

## Generate outputs using LLM APIs

```sh
cd scripts/

# ollama
bash generate/ollama-run.sh $model

# openrouter
bash generate/openrouter-run.sh $model

# z.ai
bash generate/zai-run.sh $model
```

## Copy reference texts from `data` to `gen/outputs`

```sh
bash preprocess/v1-create-references.sh
bash preprocess/v2-create-references.sh
```

---

All model inputs, prompts and outputs are available [here](https://www.dropbox.com/scl/fo/woyoenu9bqdja961orsvg/AINQyfBOm0UzTFEUaSe8H6w?rlkey=fuimgg30lt29qyy6w6nhsuw3l).
