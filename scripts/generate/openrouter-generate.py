import os
import sys
import json
import time
import requests

sys.path.append('.')

from PATHS import *
from MODELS import *
from KEYS import OPENROUTER_API_KEY

model = sys.argv[1]
input_file = sys.argv[2]
system_prompt_file = os.path.join(GEN_PROMPTS_DIR, 'system.txt')

with open(input_file) as fp:
	content = fp.read()

with open(system_prompt_file) as fp:
	system_prompt = fp.read()

model_dir = 'openrouter-' + model.replace(':', '-')
report_dir = input_file.split('/')[-2]
version = input_file.split('/')[-3]

response = requests.post(
	url="https://openrouter.ai/api/v1/chat/completions",
	headers={
		"Authorization": "Bearer %s" % OPENROUTER_API_KEY,
	},
	data=json.dumps({
		"model": model,
		"messages": [
			{
				"role": "system",
				"content": system_prompt
			},
			{
				"role": "user",
				"content": content
			}
		],
		"logprobs": True,
		"top_logprobs": 20,
		"reasoning": {
			"enabled": True,
			"max_tokens": 20000
		},
		"max_tokens": 32000
	})
)

result = response.json()

if not os.path.exists(os.path.join(GEN_OUTPUTS_DIR, model_dir, version, report_dir)):
	os.makedirs(os.path.join(GEN_OUTPUTS_DIR, model_dir, version, report_dir), exist_ok=True)

output_file = os.path.join(GEN_OUTPUTS_DIR, model_dir, version, *input_file.replace('.txt', '.json').split('/')[-2:])

with open(output_file, 'w') as fp:
	json.dump(result, fp)
