import os
import sys
import csv

sys.path.append('.')

from PATHS import *

# Load test positivity rate (tpr) prompts
with open(os.path.join(V2_GEN_PROMPTS_DIR, 'tpr.txt')) as fp:
	tpr_prompt = fp.read()

# Load test positivity rate (tpr) metadata
with open(os.path.join(V2_METADATA_DIR, 'tpr.csv')) as fp:
	tpr_metadata = list(csv.DictReader(fp))

# Load test positivity rate (tpr) notes
with open(os.path.join(V2_NOTES_DIR, 'tpr.txt')) as fp:
	tpr_notes = fp.read()


# Create directories to save output from this
# script i.e., input used for LLM generation
if not os.path.exists(os.path.join(V2_GEN_INPUTS_DIR, 'tpr')):
	os.makedirs(os.path.join(V2_GEN_INPUTS_DIR, 'tpr'), exist_ok=True)

# Create input for tpr data
for item in tpr_metadata:
	edition = item['Edition']
	start_date = item['Reporting Period Start']
	end_date = item['Reporting Period End']

	with open(os.path.join(V2_DATA_DIR, 'tpr', edition, edition + '-tpr.csv')) as fp:
		tpr_csv_data = fp.read()

	prompt = tpr_prompt.replace(r'{{START_DATE}}', start_date) \
						.replace(r'{{END_DATE}}', end_date) \
						.replace(r'{{TPR_CSV_DATA}}', tpr_csv_data) \
						.replace(r'{{NOTES}}', tpr_notes)

	with open(os.path.join(V2_GEN_INPUTS_DIR, 'tpr', edition + '.txt'), 'w') as fp:
		fp.write(prompt)
