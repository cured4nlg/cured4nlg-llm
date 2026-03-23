import os
import sys
import csv

sys.path.append('.')

from PATHS import *

REGION_NAMES = {
	'africa': 'African Region',
	'americas': 'Region of the Americas',
	'eastern-mediterranean': 'Eastern Mediterranean Region',
	'europe': 'European Region',
	'south-east-asia': 'South-East Asia Region',
	'western-pacific': 'Western Pacific Region'
}

v1_dates = [
	"2021-04-06",
	"2021-04-13",
	"2021-04-20",
	"2021-04-27",
	"2021-05-04",
	"2021-05-11",
	"2021-05-18"
]

v1_metadata = [{
		"Report Published": "6 April 2021 ",
		"Reporting Period Start": "28 March 2021",
		"Reporting Period End": "4 April 2021"
	},
	{
		"Report Published": "13 April 2021 ",
		"Reporting Period Start": "4 April 2021",
		"Reporting Period End": "11 April 2021"
	},
	{
		"Report Published": "20 April 2021 ",
		"Reporting Period Start": "11 April 2021",
		"Reporting Period End": "18 April 2021"
	},
	{
		"Report Published": "27 April 2021 ",
		"Reporting Period Start": "18 April 2021",
		"Reporting Period End": "25 April 2021"
	},
	{
		"Report Published": "4 May 2021 ",
		"Reporting Period Start": "25 April 2021",
		"Reporting Period End": "2 May 2021"
	},
	{
		"Report Published": "11 May 2021 ",
		"Reporting Period Start": "2 May 2021",
		"Reporting Period End": "9 May 2021"
	},
	{
		"Report Published": "18 May 2021",
		"Reporting Period Start": "9 May 2021",
		"Reporting Period End": "16 May 2021"
	}
]


with open(os.path.join(V1_GEN_PROMPTS_DIR, 'global+countries.txt')) as fp:
	global_prompt = fp.read()

with open(os.path.join(V1_GEN_PROMPTS_DIR, 'regional.txt')) as fp:
	regional_prompt = fp.read()


if not os.path.exists(os.path.join(V1_GEN_INPUTS_DIR, 'regional')):
	os.makedirs(os.path.join(V1_GEN_INPUTS_DIR, 'regional'), exist_ok=True)

if not os.path.exists(os.path.join(V1_GEN_INPUTS_DIR, 'global+countries')):
	os.makedirs(os.path.join(V1_GEN_INPUTS_DIR, 'global+countries'), exist_ok=True)


for date, meta in zip(v1_dates, v1_metadata):
	start_date = meta['Reporting Period Start']
	end_date = meta['Reporting Period End']

	for region in REGION_NAMES:
		with open(os.path.join(V1_DATA_DIR, 'tables', date + '-' + region + '.tsv')) as fp:
			regional_tsv_data = fp.read()

		prompt = regional_prompt.replace(r'{{START_DATE}}', start_date) \
								.replace(r'{{END_DATE}}', end_date) \
								.replace(r'{{DAY_COUNT}}', '7') \
								.replace(r'{{REGION}}', REGION_NAMES[region]) \
								.replace(r'{{REGIONAL_TSV_DATA}}', regional_tsv_data)

		with open(os.path.join(V1_GEN_INPUTS_DIR, 'regional', date + '-' + region + '.txt'), 'w') as fp:
			fp.write(prompt)

	with open(os.path.join(V1_DATA_DIR, 'tables', date + '-global.tsv')) as fp:
		global_tsv_data = fp.read()

	with open(os.path.join(V1_DATA_DIR, 'tables', date + '-countries.tsv')) as fp:
		country_tsv_data = fp.read()

	prompt = global_prompt.replace(r'{{START_DATE}}', start_date) \
						.replace(r'{{END_DATE}}', end_date) \
						.replace(r'{{DAY_COUNT}}', '7') \
						.replace(r'{{GLOBAL_TSV_DATA}}', global_tsv_data) \
						.replace(r'{{COUNTRY_TSV_DATA}}', country_tsv_data)

	with open(os.path.join(V1_GEN_INPUTS_DIR, 'global+countries', date + '.txt'), 'w') as fp:
		fp.write(prompt)
