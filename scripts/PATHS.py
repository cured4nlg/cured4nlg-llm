import os

BASE_DIR = '..'


DATA_DIR    = os.path.join(BASE_DIR, 'data')
V1_DATA_DIR = os.path.join(DATA_DIR, 'v1')
V2_DATA_DIR = os.path.join(DATA_DIR, 'v2')

V2_NOTES_DIR    = os.path.join(V2_DATA_DIR, 'notes')
V2_METADATA_DIR = os.path.join(V2_DATA_DIR, 'metadata')

GEN_DIR  = os.path.join(BASE_DIR, 'gen')

GEN_INPUTS_DIR  = os.path.join(GEN_DIR, 'inputs')
GEN_OUTPUTS_DIR = os.path.join(GEN_DIR, 'outputs')
GEN_PROMPTS_DIR = os.path.join(GEN_DIR, 'prompts')

V1_GEN_INPUTS_DIR  = os.path.join(GEN_INPUTS_DIR, 'v1')
V1_GEN_PROMPTS_DIR = os.path.join(GEN_PROMPTS_DIR, 'v1')

V2_GEN_INPUTS_DIR  = os.path.join(GEN_INPUTS_DIR, 'v2')
V2_GEN_PROMPTS_DIR = os.path.join(GEN_PROMPTS_DIR, 'v2')
