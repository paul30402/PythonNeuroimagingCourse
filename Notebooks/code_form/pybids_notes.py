"""Demo code for using PyBIDS to query BIDS dataset"""
# BIDS Layout
import os
import nibabel as nib
from glob import glob
from os.path import join as opj
from bids.layout import BIDSLayout

# Set the working directory
wd = "/home/zen/Desktop/fMRI course/ds00017"
layout = BIDSLayout(wd)

# Querying the BIDSlayout
# The main method for querying `BIDSLayout` is `.get()`.
fs = layout.get()
subs = layout.get_subjects()
tasks = layout.get_tasks()
df = layout.to_df()
tr = layout.get_tr()

# check number value per runs
fn_info =  dict(extension='nii.gz',
            suffix='bold',
            return_type='filename')

for sub in subs:
    runs_trs = []
    runs = layout.get_runs(subject = sub)
    for ri, run in enumerate(runs):
        # Configure the file path
        # Define the file path
        fn_info["subject"] = sub
        fn_info["run"] = run

        # Get informations
        # Load the BOLD file
        bold_fdir = layout.get(**fn_info)
        img = nib.load(bold_fdir[0])

        # BOLD x, y, z, time(TRs)
        trs = img.shape[3]
        runs_trs.append(trs)
    print(f"Subject {sub}: Number of volumes per run: {runs_trs}")

"""
Subject 01: Number of volumes per run: [208, 208, 208, 208, 208, 208, 208, 208, 208]
Subject 02: Number of volumes per run: [208, 208, 208, 208, 208, 208, 208, 208, 208]
Subject 03: Number of volumes per run: [208, 208, 208, 208, 208, 208, 208, 208, 208]
Subject 04: Number of volumes per run: [208, 208, 208, 208, 208, 208, 208, 208, 208]
Subject 05: Number of volumes per run: [208, 208, 208, 208, 208, 208, 208, 208, 208]
Subject 06: Number of volumes per run: [208, 208, 208, 208, 208, 208, 208, 208, 208]
Subject 07: Number of volumes per run: [208, 208, 208, 208, 208, 208, 208, 208, 208]
Subject 08: Number of volumes per run: [208, 208, 208, 208, 208, 208, 208, 208, 208]
Subject 09: Number of volumes per run: [208, 208, 208, 208, 208, 208, 208, 208, 208]
Subject 10: Number of volumes per run: [208, 208, 208, 208, 208, 208, 208, 208, 170]
Subject 11: Number of volumes per run: [208, 208, 208, 208, 208, 208, 208, 208, 208]
Subject 12: Number of volumes per run: [208, 208, 208, 208, 208, 208, 208, 208, 208]
Subject 13: Number of volumes per run: [208, 208, 208, 208, 208, 208, 208, 208, 208]
Subject 14: Number of volumes per run: [208, 208, 208, 208, 208, 208, 208, 208, 208]
Subject 15: Number of volumes per run: [208, 208, 208, 208, 208, 208, 208, 208, 208]
Subject 16: Number of volumes per run: [208, 208, 208, 208, 208, 208, 208, 208, 208]
Subject emptyroom: Number of volumes per run: []
"""

# return_type in layouts can be sepcified not just file names
# also can be id such that what subject ids has certain files ..etc
fn_info = dict(return_type='id',
               target='subject',
               suffix='phasediff')
subs = layout.get(**fn_info)

# BIDSfile object
# BIDSFile objects are returned by the .get() method of the BIDSLayout object.
# The default returned values are objects of class BIDSFile
# A BIDSFile is a lightweight container for individual files in a BIDS dataset.
# It provides easy access to a variety of useful attributes and methods.

# Get metadata for a specific subjects file
sub_idx = dict(subject='15',
               run='07',
               extension='nii.gz',
               suffix='bold')
bold_contain = layout.get(**sub_idx)[0]

"""Useful attributes and methods of BIDSFile objects:
.path               : The full path of the associated file
.filename           : The associated file's filename (without directory)
.dirname            : The directory containing the file
.get_entities()     : Returns information about entities associated with this BIDSFile (optionally including metadata)
.get_image()        : Returns the file contents as a nibabel image (only works for image files)
.get_df()           : Get file contents as a pandas DataFrame (only works for TSV files)
.get_metadata()     : Returns a dictionary of all metadata found in associated JSON files
.get_associations() : Returns a list of all files associated with this one in some way
"""

# Print all the entities associated with this file, and their values
bold_contain.get_entities()
"""
{'datatype': 'func',
 'extension': '.nii.gz',
 'run': 07,
 'session': 'mri',
 'subject': '15',
 'suffix': 'bold',
 'task': 'facerecognition'}
"""

# BIDSFile objects can be used to simmple visualizaiton with nibabel
nib_file = bf.get_image()
# interactive mode can use nibable ortho viewer call
nib_file.orthoview()
# also possible reset position
# for more info see https://nipy.org/nibabel/coordinate_systems.html
nib_file.orthoview().set_position(x = 10, y=40, z =50)

# Get events.tsv files for a specific subject
evfile = layout.get(suffix='events')[0]

# Filename parsing
layout.parse_file_entities('sub-15_task-facerecognition_run-07_bold.nii.gz')
"""
{'task': 'facerecognition',
 'run': 07,
 'suffix': 'bold',
 'extension': '.nii.gz'}"""

layout.parse_file_entities(bold_contain.path)
"""
{'subject': '15',
 'session': 'mri',
 'task': 'facerecognition',
 'run': 07,
 'suffix': 'bold',
 'datatype': 'func',
 'extension': '.nii.gz'}
"""

# import the BIDSReport function from the reports submodule
from bids.reports import BIDSReport

import warnings # just to stop warnings about
warnings.filterwarnings("ignore")

# Initialize a report for the dataset
report = BIDSReport(layout)

descriptions = report.generate() # Not sure why 6 generated?
description = descriptions.most_common()
print(description[0])
