
# Path to raw texts in data/
V2_GLOBAL_TEXTS_DIR="../data/v2/global"
V2_REGIONAL_TEXTS_DIR="../data/v2/regional"
V2_HOS_ICU_TEXTS_DIR="../data/v2/hos-icu"
V2_TPR_TEXTS_DIR="../data/v2/tpr"
V2_VAC_TEXTS_DIR="../data/v2/vac"
V2_VOC_TEXTS_DIR="../data/v2/voc"
V2_VOI_VUM_TEXTS_DIR="../data/v2/voi-vum"

# Path where text references copied from raw texts will be saved
V2_REGIONAL_REFS_DIR="../gen/outputs/reference-texts/v2/regional"
V2_GLOBAL_REFS_DIR="../gen/outputs/reference-texts/v2/global"
V2_GLOBAL_COUNTRIES_REFS_DIR="../gen/outputs/reference-texts/v2/global+countries"
V2_HOS_ICU_REFS_DIR="../gen/outputs/reference-texts/v2/hos-icu"
V2_HOS_ICU_COUNTRIES_REFS_DIR="../gen/outputs/reference-texts/v2/hos-icu+countries"
V2_TPR_REFS_DIR="../gen/outputs/reference-texts/v2/tpr"
V2_VAC_REFS_DIR="../gen/outputs/reference-texts/v2/vac"
V2_VOC_REFS_DIR="../gen/outputs/reference-texts/v2/voc"
V2_VOI_VUM_REFS_DIR="../gen/outputs/reference-texts/v2/voi-vum"
V2_VOI_VUM_TRENDS_REFS_DIR="../gen/outputs/reference-texts/v2/voi-vum+trends"

# Create the directories listed above
mkdir -p $V2_REGIONAL_REFS_DIR
mkdir -p $V2_GLOBAL_REFS_DIR
mkdir -p $V2_GLOBAL_COUNTRIES_REFS_DIR
mkdir -p $V2_HOS_ICU_REFS_DIR
mkdir -p $V2_HOS_ICU_COUNTRIES_REFS_DIR
mkdir -p $V2_TPR_REFS_DIR
mkdir -p $V2_VAC_REFS_DIR
mkdir -p $V2_VOC_REFS_DIR
mkdir -p $V2_VOI_VUM_REFS_DIR
mkdir -p $V2_VOI_VUM_TRENDS_REFS_DIR

regions=(
  "africa"
  "americas"
  "eastern-mediterranean"
  "europe"
  "south-east-asia"
  "western-pacific"
)

# editions used for evaluating global reports
editions=(
  "045" "055" "066" "068" "076" "082" "093" "101" "113" "117"
  "123" "124" "125" "126" "127"
  "128" "137" "146"
  "159" "160" "163" "166" "169" "171" "174" "177"
)

# Copy reference texts (global+countries and regional) for evaluation
for edition in `seq -f '%03g' 041 044`;
do
  # global+countries
  cat ${V2_GLOBAL_TEXTS_DIR}/${edition}/${edition}-global.txt \
    > ${V2_GLOBAL_COUNTRIES_REFS_DIR}/${edition}.txt

  # regional
  for region in ${regions[@]};
  do
    cat ${V2_REGIONAL_TEXTS_DIR}/${edition}/${edition}-${region}.txt \
      > ${V2_REGIONAL_REFS_DIR}/${edition}-${region}.txt
  done
done

# Copy reference texts (global) for evaluation
for edition in ${editions[@]};
do
  cat ${V2_GLOBAL_TEXTS_DIR}/${edition}/${edition}-global.txt \
    > ${V2_GLOBAL_REFS_DIR}/${edition}.txt
done

# Copy reference texts (hos-icu+countries) for evaluation
for edition in `seq -f '%03g' 159 164`;
do
	cat ${V2_HOS_ICU_TEXTS_DIR}/${edition}/${edition}-hos-icu.txt \
	  > ${V2_HOS_ICU_COUNTRIES_REFS_DIR}/${edition}.txt
done

# Copy reference texts (hos-icu) for evaluation
for edition in `seq -f '%03g' 165 177`;
do
	cat ${V2_HOS_ICU_TEXTS_DIR}/${edition}/${edition}-hos-icu.txt \
	  > ${V2_HOS_ICU_REFS_DIR}/${edition}.txt
done

# Copy reference texts (tpr) for evaluation
for edition in `seq -f '%03g' 169 177`;
do
	cat ${V2_TPR_TEXTS_DIR}/${edition}/${edition}-tpr.txt \
	  > ${V2_TPR_REFS_DIR}/${edition}.txt
done

# Copy reference texts (vac) for evaluation
for edition in "168" "172" "175";
do
	cat ${V2_VAC_TEXTS_DIR}/${edition}/${edition}-vac.txt \
	  > ${V2_VAC_REFS_DIR}/${edition}.txt
done

# Copy reference texts (voc) for evaluation
for edition in `seq -f '%03g' 045 062`;
do
	cat ${V2_VOC_TEXTS_DIR}/${edition}/${edition}-voc.txt \
	  > ${V2_VOC_REFS_DIR}/${edition}.txt
done

# Copy reference texts (voi-vum) for evaluation
for edition in `seq -f '%03g' 146 158`;
do
	cat ${V2_VOI_VUM_TEXTS_DIR}/${edition}/${edition}-voi-vum.txt \
	  > ${V2_VOI_VUM_REFS_DIR}/${edition}.txt
done

# Copy reference texts (voi-vum+trends) for evaluation
for edition in `seq -f '%03g' 159 168`;
do
	cat ${V2_VOI_VUM_TEXTS_DIR}/${edition}/${edition}-voi-vum.txt \
	  > ${V2_VOI_VUM_TRENDS_REFS_DIR}/${edition}.txt
done
