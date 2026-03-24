import os
import sys
import csv

sys.path.append('.')

from PATHS import *


# Load variants-of-concern (voc) prompts
with open(os.path.join(V2_GEN_PROMPTS_DIR, 'voc.txt')) as fp:
	voc_prompt = fp.read()

# Load variants-of-concern (voc) metadata
with open(os.path.join(V2_METADATA_DIR, 'voc.csv')) as fp:
	voc_metadata = list(csv.DictReader(fp))

# Load variants-of-concern (voc) notes
with open(os.path.join(V2_NOTES_DIR, 'voc.txt')) as fp:
	voc_notes = fp.read()

# Create directories to save output from this
# script i.e., input used for LLM generation
if not os.path.exists(os.path.join(V2_GEN_INPUTS_DIR, 'voc')):
	os.makedirs(os.path.join(V2_GEN_INPUTS_DIR, 'voc'), exist_ok=True)


# Create input for variants-of-concern (voc) data
for item in voc_metadata:
	edition = item['Edition'].zfill(3)
	start_date = item['Reporting Period Start']
	end_date = item['Reporting Period End']

	with open(os.path.join(V2_DATA_DIR, 'voc', edition, edition + '-voc.csv')) as fp:
		voc_csv_data = fp.read()

	prompt = voc_prompt.replace(r'{{START_DATE}}', start_date) \
						.replace(r'{{END_DATE}}', end_date) \
						.replace(r'{{VOC_CSV_DATA}}', voc_csv_data) \
						.replace(r'{{NOTES}}', voc_notes)

	with open(os.path.join(V2_GEN_INPUTS_DIR, 'voc', edition + '.txt'), 'w') as fp:
		fp.write(prompt)
