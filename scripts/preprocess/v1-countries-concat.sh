# create a tsv file with data from all countries in v1

V1_TABLES_DIR="../data/v1/tables"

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

for dt in ${dates[@]};
do
  head -n1 ${V1_TABLES_DIR}/${dt}-africa.tsv > ${V1_TABLES_DIR}/${dt}-tmp.tsv
  
  for region in ${regions[@]};
  do
  	tail -n +3 ${V1_TABLES_DIR}/${dt}-${region}.tsv >> ${V1_TABLES_DIR}/${dt}-tmp.tsv
  done

  qsv sort -s 2 -d '\t' -N -R -o ${V1_TABLES_DIR}/${dt}-countries.tsv < ${V1_TABLES_DIR}/${dt}-tmp.tsv
  rm ${V1_TABLES_DIR}/${dt}-tmp.tsv	
done
