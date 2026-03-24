import os
import sys
import csv

sys.path.append('.')

from PATHS import *

# Load hospitalisations and icu prompts
with open(os.path.join(V2_GEN_PROMPTS_DIR, 'hos-icu.txt')) as fp:
	hos_icu_prompt = fp.read()

with open(os.path.join(V2_GEN_PROMPTS_DIR, 'hos-icu+countries.txt')) as fp:
	hos_icu_countries_prompt = fp.read()

# Load hospitalisations and icu metadata
with open(os.path.join(V2_METADATA_DIR, 'hos-icu.csv')) as fp:
	hos_icu_metadata = list(csv.DictReader(fp))

# Load hospitalisations and icu notes
with open(os.path.join(V2_NOTES_DIR, 'hos-icu.txt')) as fp:
	hos_icu_notes = fp.read()


# Create directories to save output from this
# script i.e., input used for LLM generation
if not os.path.exists(os.path.join(V2_GEN_INPUTS_DIR, 'hos-icu')):
	os.makedirs(os.path.join(V2_GEN_INPUTS_DIR, 'hos-icu'), exist_ok=True)

if not os.path.exists(os.path.join(V2_GEN_INPUTS_DIR, 'hos-icu+countries')):
	os.makedirs(os.path.join(V2_GEN_INPUTS_DIR, 'hos-icu+countries'), exist_ok=True)


# Create input for hospitalisations and icu data at global level
for item in hos_icu_metadata[6:]:
	edition = item['Edition']
	start_date = item['Reporting Period Start']
	end_date = item['Reporting Period End']

	with open(os.path.join(V2_DATA_DIR, 'hos-icu', edition, edition + '-hos.csv')) as fp:
		hos_csv_data = fp.read()

	with open(os.path.join(V2_DATA_DIR, 'hos-icu', edition, edition + '-icu.csv')) as fp:
		icu_csv_data = fp.read()

	prompt = hos_icu_prompt.replace(r'{{START_DATE}}', start_date) \
						.replace(r'{{END_DATE}}', end_date) \
						.replace(r'{{HOS_CSV_DATA}}', hos_csv_data) \
						.replace(r'{{ICU_CSV_DATA}}', icu_csv_data) \
						.replace(r'{{NOTES}}', hos_icu_notes)

	with open(os.path.join(V2_GEN_INPUTS_DIR, 'hos-icu', edition + '.txt'), 'w') as fp:
		fp.write(prompt)

# Create input for hospitalisations and icu data at global and country level
for item in hos_icu_metadata[:6]:
	edition = item['Edition']
	start_date = item['Reporting Period Start']
	end_date = item['Reporting Period End']

	with open(os.path.join(V2_DATA_DIR, 'hos-icu', edition, edition + '-hos.csv')) as fp:
		hos_csv_data = fp.read()

	with open(os.path.join(V2_DATA_DIR, 'hos-icu', edition, edition + '-hos-countries.csv')) as fp:
		country_hos_csv_data = fp.read()

	with open(os.path.join(V2_DATA_DIR, 'hos-icu', edition, edition + '-icu.csv')) as fp:
		icu_csv_data = fp.read()

	with open(os.path.join(V2_DATA_DIR, 'hos-icu', edition, edition + '-icu-countries.csv')) as fp:
		country_icu_csv_data = fp.read()

	prompt = hos_icu_countries_prompt.replace(r'{{START_DATE}}', start_date) \
								.replace(r'{{END_DATE}}', end_date) \
								.replace(r'{{HOS_CSV_DATA}}', hos_csv_data) \
								.replace(r'{{COUNTRY_HOS_CSV_DATA}}', country_hos_csv_data) \
								.replace(r'{{ICU_CSV_DATA}}', icu_csv_data) \
								.replace(r'{{COUNTRY_ICU_CSV_DATA}}', country_icu_csv_data) \
								.replace(r'{{NOTES}}', hos_icu_notes)

	with open(os.path.join(V2_GEN_INPUTS_DIR, 'hos-icu+countries', edition + '.txt'), 'w') as fp:
		fp.write(prompt)
