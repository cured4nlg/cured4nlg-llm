import os
import sys
import csv

sys.path.append('.')

from PATHS import *

GLOBAL_EDITION = ['045', '055', '066', '068', '076', 
	'082', '093', '101', '113', '117', '123', '124', 
	'125', '126', '127', '128', '137', '146', '159',
	'160', '163', '166', '169', '171', '174', '177']

REGION_NAMES = {
	'africa': 'African Region',
	'americas': 'Region of the Americas',
	'eastern-mediterranean': 'Eastern Mediterranean Region',
	'europe': 'European Region',
	'south-east-asia': 'South-East Asia Region',
	'western-pacific': 'Western Pacific Region'
}


# Load global and regional prompts
with open(os.path.join(V2_GEN_PROMPTS_DIR, 'global.txt')) as fp:
	global_prompt = fp.read()

with open(os.path.join(V2_GEN_PROMPTS_DIR, 'global+countries.txt')) as fp:
	global_countries_prompt = fp.read()

with open(os.path.join(V2_GEN_PROMPTS_DIR, 'regional.txt')) as fp:
	regional_prompt = fp.read()


# Load global and regional metadata
with open(os.path.join(V2_METADATA_DIR, 'global.csv')) as fp:
	global_metadata = list(csv.DictReader(fp))

with open(os.path.join(V2_METADATA_DIR, 'regional.csv')) as fp:
	regional_metadata = list(csv.DictReader(fp))

# Load global notes
with open(os.path.join(V2_NOTES_DIR, 'global-07-days.txt')) as fp:
	global_notes_07_days = fp.read()

with open(os.path.join(V2_NOTES_DIR, 'global-28-days.txt')) as fp:
	global_notes_28_days = fp.read()


# Create directories to save output from this
# script i.e., input used for LLM generation
if not os.path.exists(os.path.join(V2_GEN_INPUTS_DIR, 'regional')):
	os.makedirs(os.path.join(V2_GEN_INPUTS_DIR, 'regional'), exist_ok=True)

if not os.path.exists(os.path.join(V2_GEN_INPUTS_DIR, 'global')):
	os.makedirs(os.path.join(V2_GEN_INPUTS_DIR, 'global'), exist_ok=True)

if not os.path.exists(os.path.join(V2_GEN_INPUTS_DIR, 'global+countries')):
	os.makedirs(os.path.join(V2_GEN_INPUTS_DIR, 'global+countries'), exist_ok=True)

# Create input for CURED4NLG-v2 global data
for item in global_metadata[4:]:
	edition = item['Edition'].zfill(3)
	
	# create the data for just the 26 global editions specified above
	if edition not in GLOBAL_EDITION:
		continue
	
	start_date = item['Reporting Period Start']
	end_date = item['Reporting Period End']
	day_count = '7' if edition < '087' else '28'
	global_notes = global_notes_07_days if edition < '087' else global_notes_28_days

	with open(os.path.join(V2_DATA_DIR, 'global', edition, edition + '-global.csv')) as fp:
		global_csv_data = fp.read()

	prompt = global_prompt.replace(r'{{START_DATE}}', start_date) \
						.replace(r'{{END_DATE}}', end_date) \
						.replace(r'{{DAY_COUNT}}', day_count) \
						.replace(r'{{GLOBAL_CSV_DATA}}', global_csv_data) \
						.replace(r'{{NOTES}}', global_notes)

	with open(os.path.join(V2_GEN_INPUTS_DIR, 'global', edition + '.txt'), 'w') as fp:
		fp.write(prompt)


# Create input for CURED4NLG-v2 global+countries data
for item in global_metadata[:4]:
	edition = item['Edition'].zfill(3)
	start_date = item['Reporting Period Start']
	end_date = item['Reporting Period End']

	with open(os.path.join(V2_DATA_DIR, 'global', edition, edition + '-global.csv')) as fp:
		global_csv_data = fp.read()

	with open(os.path.join(V2_DATA_DIR, 'global', edition, edition + '-countries.csv')) as fp:
		country_csv_data = fp.read()

	prompt = global_countries_prompt.replace(r'{{START_DATE}}', start_date) \
						.replace(r'{{END_DATE}}', end_date) \
						.replace(r'{{DAY_COUNT}}', '7') \
						.replace(r'{{GLOBAL_CSV_DATA}}', global_csv_data) \
						.replace(r'{{NOTES}}', global_notes_07_days) \
						.replace(r'{{COUNTRY_CSV_DATA}}', country_csv_data)

	with open(os.path.join(V2_GEN_INPUTS_DIR, 'global+countries', edition + '.txt'), 'w') as fp:
		fp.write(prompt)


# Create input for CURED4NLG-v2 regional data
for item in regional_metadata:
	edition = item['Edition'].zfill(3)
	start_date = item['Reporting Period Start']
	end_date = item['Reporting Period End']
	day_count = '7'

	for region in REGION_NAMES:
		with open(os.path.join(V2_DATA_DIR, 'regional', edition, edition + '-' + region + '.csv')) as fp:
			regional_csv_data = fp.read()

		prompt = regional_prompt.replace(r'{{START_DATE}}', start_date) \
								.replace(r'{{END_DATE}}', end_date) \
								.replace(r'{{DAY_COUNT}}', day_count) \
								.replace(r'{{REGION}}', REGION_NAMES[region]) \
								.replace(r'{{REGIONAL_CSV_DATA}}', regional_csv_data)

		with open(os.path.join(V2_GEN_INPUTS_DIR, 'regional', edition + '-' + region + '.txt'), 'w') as fp:
			fp.write(prompt)
