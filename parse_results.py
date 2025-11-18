import re
import os
import glob
import time
import argparse
import numpy as np
import pandas as pd

## Functions
def parse_prodigy(in_file):
    '''Parse PRODIGY output file to tabular format
    '''
    output_table = []
    with open(in_file) as f:
        lines = [
            ## remove the [+] and white spaces, strip \n, and skip the first {skip_lines} number of lines at start of file
            re.sub(r'^\[\+{1,2}\]\s*', '', line.strip())
            for line in f.readlines()
        ]
    ## finding the line where it's "^#+" 
    x = np.array(lines)
    matches = np.char.startswith(x, "#")
    num_lines = np.where(matches)[0].astype(int)
    if num_lines <= 1:
        number_gaps = 0
    else:
        number_gaps = num_lines[0] - 3

    final_lines = lines[(num_lines[0] + 1):]

    filename = re.sub("Processing structure ", "", final_lines[0])
    sample = re.sub("(^.*)_florafold.*rank_00([0-9])_.*", "\\1", filename)
    rank = re.sub("(^.*)_florafold.*rank_00([0-9])_.*", "\\2", filename)
    output_table.append({
        "sample": sample,
        "model_rank": rank,
        "complex_gaps": number_gaps,
        "num_contacts": re.sub(r'^.*:\s*', '', final_lines[1]),
        "charged_charged": re.sub(r'^.*:\s*', '', final_lines[2]),
        "charged_polar": re.sub(r'^.*:\s*', '', final_lines[3]),
        "charged_apolar": re.sub(r'^.*:\s*', '', final_lines[4]),
        "polar_polar": re.sub(r'^.*:\s*', '', final_lines[5]),
        "apolar_polar": re.sub(r'^.*:\s*', '', final_lines[6]),
        "apolar_apolar": re.sub(r'^.*:\s*', '', final_lines[7]),
        "binding_affinity": re.sub(r'^.*:\s*', '', final_lines[10]),
        "dissociation_constant": re.sub(r'^.*:\s*', '', final_lines[11]),
    })
    return(output_table)



## Arguments
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Parse the PRODIGY affinity output logs in a directory.")
    parser.add_argument("in_dir", type=str, help="Path to the directory containing text based .log files")
    ##parser.add_argument("--line_strip", type=int, default = 2, 
    ##                    help="Number of lines to skip in log files when parsing. (Default: 2)")
    args = parser.parse_args()

    ##input_dir = os.path.abspath("/home/dthorbur/Resurrect_Bio/Projects/08_platform_development/prodigy_affinity/affinity_est/")
    ##skip_lines = 2
    input_dir = os.path.abspath(args.in_dir)
    ##skip_lines = args.line_strip

    in_files = glob.glob(os.path.join(input_dir, "*.log"))
    total_files = len(in_files) 
    time_string = time.strftime("%Y%m%d")
    output_file = f"prodigy_affinity_{time_string}.csv"

    combined_df = []
    final_output = []
    for idx, log_file in enumerate(in_files, start = 1):
        fname = os.path.basename(log_file)
        print(f"Processing file {idx}/{total_files}: {fname}")
        temp_dat = parse_prodigy(log_file)
        final_output.extend(temp_dat)

    combined_df = pd.DataFrame(final_output)
    print(combined_df)
    combined_df.to_csv(f"{input_dir}/{output_file}", index=False)
    