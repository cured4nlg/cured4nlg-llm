
# Path to raw texts in data/
V1_TEXTS_DIR="../data/v1/texts"

# Path where text references copied from raw texts will be saved
V1_GLOBAL_COUNTRIES_REFS_DIR="../gen/outputs/reference-texts/v1/global+countries"
V1_REGIONAL_REFS_DIR="../gen/outputs/reference-texts/v1/regional"

# Create the directories listed above
mkdir -p $V1_GLOBAL_COUNTRIES_REFS_DIR
mkdir -p $V1_REGIONAL_REFS_DIR

dates=(
  "2021-04-06"
  "2021-04-13"
  "2021-04-20"
  "2021-04-27"
  "2021-05-04"
  "2021-05-11"
  "2021-05-18"
)

regions=(
  "africa"
  "americas"
  "eastern-mediterranean"
  "europe"
  "south-east-asia"
  "western-pacific"
)

# Copy reference texts (global+countries and regional) for evaluation
for dt in ${dates[@]};
do
  # global+countries
  cat ${V1_TEXTS_DIR}/${dt}-global.txt \
    > ${V1_GLOBAL_COUNTRIES_REFS_DIR}/${dt}.txt

  # regional
  for region in ${regions[@]};
  do
    cat ${V1_TEXTS_DIR}/${dt}-${region}.txt \
      > ${V1_REGIONAL_REFS_DIR}/${dt}-${region}.txt
  done
done
