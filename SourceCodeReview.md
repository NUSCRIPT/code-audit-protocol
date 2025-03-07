# SOP: Source Code Privacy/Security Audit

## Version 1.0

Prior to releasing a source code repository in a public forum (e.g., GitHub, journal supplemental materials), conduct a privacy and security check to determine if there are any direct or indirect identifiers (PHI/PII), as well as to look for any potential security concerns (e.g., inclusion of passwords or tokens).

## Determining Scope

In conjunction with the person requesting the audit, determine the following:

1. What repository needs to be reviewed?
2. What branch(es) need to be reviewed?
	1. If only a single branch is mentioned, explicitly confirm that only that branch will be released.
3. Will the code as of the last commit be released, or will the full commit history be released?
	1. If the full commit history will be released, this requires additional review of commits.  Inform the requester of this requirement (including the additional time needed to conduct the review).


## Preparing for the Audit

All work should be done according to institutional policies regarding handling of sensitive data.  Because we are looking for PHI/PII, we are only allowed to work in environments approved for those types of data.

1. Acquire a copy of the code to be audited - _We do not need to maintain a strict chain of custody on the files, but want to ensure we can track back to what version of the file(s) we reviewed._
	1. If the code is stored in BitBucket or otherwise under existing source control:
		1. Clone the repository.
		2. Note the date that you performed the clone, and the hash of the latest commit.
	2. If the code is a collection of one or more files, make note of when and how the files were transmitted to you (e.g., copied from a file share, sent via email).
2. Configure Presidio to be run for the repository
	1. Create a directory to hold the results of your scan and review (e.g., `mystudy`)
	2. Under this directory, create an `input` and `output` folder for Presidio
	3. Copy and configure the template script to run for this review
		1. Update `base_data_directory` to point to your `input` folder
		2. Update `output_directory` to point to your `output` folder
		3. Ensure that all file extensions you want to process are represented in `allowed_extensions`
3. Configure the analysis notebook
	1. Create a copy of [`Analysis-Template.ipynb`](Analysis-Template.ipynb) in the folder you created in step 2.1.
	2. Update the project-specific directories where the input and output files will be stored.
4. Copy the source code into the `input` directory.

## Run the De-id Software

1. Execute the Presidio script (e.g., `python presidio-mystudy.py`)
2. Run all code in the analysis notebook


## Conduct the Audit

1. Using the results of the analysis notebook, review all strings flagged by Presidio to see which may be potential identifiers, or warrant further review.  This will provide you with certain areas to review as an initial first pass.
	1. Check each source file for the specific string of interest.  You should open the files in a plain text editor to allow full access to the file contents.  For example, items in Jupyter Notebooks may be hidden if you are only viewing the notebook in a web browser.
2. For each code file, review the contents in full.  This is not an exhaustive code review, but rather a visual scan of the source code and comments for any items of concern.
	1. Review of lengthy comments may be warranted, as these can inadvertently disclose information that would not otherwise be caught by other methods (e.g., _"Collapse our one person of Haitian descent into 'Other'..."_ discloses a unique attribute of a single individual in your dataset).
3. If possible, either through a source control platform (e.g., BitBucket) or just using an IDE or text editor, search all of the files for any of the following keywords.  Review in context where these appear to further check for potential PHI/PII.  Depending on what you have observed so far, adjust this as needed depending on the coding style and language(s) used.
	1. mrn
	2. name
	3. mhn
	4. patient_id
	5. study_id
	6. script_id
	7. dob
	8. date_of_birth
4. If you need to review all historical commits, look for files that have been deleted, in addition to code that may have been removed or edited.  Any PHI/PII found in a commit typically means the entire commit history should not be released.  When doing this review, you have two options:
	1. Using a visual tool, review the diff for each commit to determine the change, and review changed items.  
	2. Roll back to each previous commit, re-running the above methods each time.


## Report Findings

Create a copy of [`Template-Review.docx`](Template-Review.docx) to report the details of your findings from the review.  Be sure to specify:

1. The original location of the repository you received for review
2. All elements defined in "Determining Scope"
3. **MOST IMPORTANTLY** - any potential PHI, PII, or indirect identifiers found.  This may include requesting clarification on an item if you made an assumption about its provenance (e.g., _"Line 1234 had '8901234' listed as an ID.  Please confirm that this is not a study identifier or MRN"_)
	1. Classify items as major, minor, informational, or questions.
	2. List the line number(s) affected.  If there are more than 5 examples of something in the same file you can note that, and it is the responsibility of the code author to identify all instances of it.
	3. Provide guidance on action(s) to be taken ("remove this" or "consider changing this").
	3. Provide some description and rationale why the recommendation was made.
4. A brief discussion of methodology used, including:
	1. If only one person conducted a review, or if two or more people reviewed.
	2. The commands used to run Presidio
	3. All steps taken, modified, adjusted during "Conduct the Audit"

**NOTE**: You should consider the report to be a sensitive document, since it may contain direct or indirect identifiers.  Only use the approved communication channels for sharing files containing sensitive data.