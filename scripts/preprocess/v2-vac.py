import os
import sys
import csv

sys.path.append('.')

from PATHS import *

QUARTERS = {
	'168': 'the first quarter of 2024',
	'172': 'quarters 1 and 2 of 2024',
	'175': 'quarters 1, 2, and 3 of 2024'
}

# Load vaccination prompts
with open(os.path.join(V2_GEN_PROMPTS_DIR, 'vac.txt')) as fp:
	vac_prompt = fp.read()

# Load vaccination metadata
with open(os.path.join(V2_METADATA_DIR, 'vac.csv')) as fp:
	vac_metadata = list(csv.DictReader(fp))


# Create directories to save output from this
# script i.e., input used for LLM generation
if not os.path.exists(os.path.join(V2_GEN_INPUTS_DIR, 'vac')):
	os.makedirs(os.path.join(V2_GEN_INPUTS_DIR, 'vac'), exist_ok=True)


# Create input for vaccination data
for item in vac_metadata:
	edition = item['Edition']

	with open(os.path.join(V2_DATA_DIR, 'vac', edition, edition + '-vac-uptake.csv')) as fp:
		vac_uptake_data = fp.read()

	with open(os.path.join(V2_DATA_DIR, 'vac', edition, edition + '-vac-region-groups.csv')) as fp:
		vac_region_groups = fp.read()

	with open(os.path.join(V2_DATA_DIR, 'vac', edition, edition + '-vac-income-groups.csv')) as fp:
		vac_income_groups = fp.read()

	prompt = vac_prompt.replace(r'{{QUARTERS}}', QUARTERS[item['Edition']]) \
					.replace(r'{{VAC_UPTAKE_DATA}}', vac_uptake_data) \
					.replace(r'{{VAC_REGION_GROUPS}}', vac_region_groups) \
					.replace(r'{{VAC_INCOME_GROUPS}}', vac_income_groups) \

	with open(os.path.join(V2_GEN_INPUTS_DIR, 'vac', edition + '.txt'), 'w') as fp:
		fp.write(prompt)
