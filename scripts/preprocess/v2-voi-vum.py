import os
import sys
import csv

sys.path.append('.')

from PATHS import *

# Load variants of interest / variants under monitoring (voi/vum) prompts
with open(os.path.join(V2_GEN_PROMPTS_DIR, 'voi-vum.txt')) as fp:
	voi_vum_prompt = fp.read()

with open(os.path.join(V2_GEN_PROMPTS_DIR, 'voi-vum+trends.txt')) as fp:
	voi_vum_trends_prompt = fp.read()

# Load variants of interest / variants under monitoring (voi/vum) metadata
with open(os.path.join(V2_METADATA_DIR, 'voi-vum.csv')) as fp:
	voi_vum_metadata = list(csv.DictReader(fp))

# Load variants of interest / variants under monitoring (voi/vum) notes
with open(os.path.join(V2_NOTES_DIR, 'voi-vum.txt')) as fp:
	voi_vum_notes = fp.read()


# Create directories to save output from this
# script i.e., input used for LLM generation
if not os.path.exists(os.path.join(V2_GEN_INPUTS_DIR, 'voi-vum')):
	os.makedirs(os.path.join(V2_GEN_INPUTS_DIR, 'voi-vum'), exist_ok=True)

if not os.path.exists(os.path.join(V2_GEN_INPUTS_DIR, 'voi-vum+trends')):
	os.makedirs(os.path.join(V2_GEN_INPUTS_DIR, 'voi-vum+trends'), exist_ok=True)


# Create input for variants of interest / variants under monitoring (voi/vum) data
for item in voi_vum_metadata[:13]:
	edition = item['Edition']
	start_week = item['Reporting Period Start']
	end_week = item['Reporting Period End']

	with open(os.path.join(V2_DATA_DIR, 'voi-vum', edition, edition + '-voi-vum-count.csv')) as fp:
		voi_vum_counts = fp.read()

	prompt = voi_vum_prompt.replace(r'{{START_WEEK}}', start_week) \
						.replace(r'{{END_WEEK}}', end_week) \
						.replace(r'{{VOI_VUM_CSV_COUNT}}', voi_vum_counts) \
						.replace(r'{{NOTES}}', voi_vum_notes)

	with open(os.path.join(V2_GEN_INPUTS_DIR, 'voi-vum', edition + '.txt'), 'w') as fp:
		fp.write(prompt)


# Create input for variants of interest / variants under monitoring (voi/vum) data with trends information
for item in voi_vum_metadata[13:23]:
	edition = item['Edition']
	start_week = item['Reporting Period Start']
	end_week = item['Reporting Period End']

	with open(os.path.join(V2_DATA_DIR, 'voi-vum', edition, edition + '-voi-vum-count.csv')) as fp:
		voi_vum_counts = fp.read()

	with open(os.path.join(V2_DATA_DIR, 'voi-vum', edition, edition + '-voi-vum-trend.csv')) as fp:
		voi_vum_trends = fp.read()

	prompt = voi_vum_trends_prompt.replace(r'{{START_WEEK}}', start_week) \
								.replace(r'{{END_WEEK}}', end_week) \
								.replace(r'{{VOI_VUM_CSV_COUNT}}', voi_vum_counts) \
								.replace(r'{{VOI_VUM_CSV_TREND}}', voi_vum_trends) \
								.replace(r'{{NOTES}}', voi_vum_notes)

	with open(os.path.join(V2_GEN_INPUTS_DIR, 'voi-vum+trends', edition + '.txt'), 'w') as fp:
		fp.write(prompt)
