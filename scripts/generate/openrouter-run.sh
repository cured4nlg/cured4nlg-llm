
model=$1

find ../gen/inputs -name '*.txt' -type f -print | sort -r | \
while read input_file;
do
  version=$(echo ${input_file} | cut -d "/" -f 4)
  output_path=$(echo ${input_file/"inputs"/"outputs"} | rev | cut -d "/" -f 4- | rev)
  json_file=$(echo ${input_file/".txt"/".json"} | cut -d "/" -f 5-)
  json_file=${output_path}/openrouter-${model/":"/"-"}/${version}/${json_file}
  if [ ! -f ${json_file} ]; then
    echo ${input_file}
    python generate/openrouter-generate.py ${model} ${input_file}
    sleep 26        # to avoid rate limits
  fi
  text_file=${json_file/".json"/".txt"}    # extract text response from JSON
  if [ ! -f ${text_file} ]; then
    cat ${json_file} | jq '.choices | .[] | .message | .content' | jq -r > ${text_file}
  fi
done
