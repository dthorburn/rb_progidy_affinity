## Use the af2_processing conda environment for analysis until this is pushed to production
## conda activate af2_processing

## Parameters
DIST=3
INPUT_DIR=/home/dthorbur/Resurrect_Bio/Projects/08_platform_development/prodigy_affinity/predicitons
OUT_DIR=/home/dthorbur/Resurrect_Bio/Projects/08_platform_development/prodigy_affinity/affinity_est/dist_${DIST}

mkdir -p ${OUT_DIR}

for file in ${INPUT_DIR}/*pdb
do
    newname=`basename ${file} | sed -E "s/(^.*)florafold.*(rank_00[0-9]).*/\1\2_affinity.log/"`
    echo ${newname}
    prodigy --distance-cutoff ${DIST} ${file} &> ${OUT_DIR}/${newname} 
done
echo "~~ All done:`date`"