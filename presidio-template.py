import os
import json
from presidio_analyzer import AnalyzerEngine

analyzer = AnalyzerEngine()

base_data_directory = './project_path/input'
output_directory = './project_path/output'
input_directory = base_data_directory
allowed_extensions = ['.txt', '.ipynb', '.py', '.md', '.sql']

files = [os.path.join(dp, f) for dp, dn, fn in os.walk(os.path.expanduser(input_directory)) for f in fn]

#for filename in os.listdir(input_directory):
for filename in files:
    extension = os.path.splitext(filename)[1]
    if extension not in allowed_extensions:
        continue

    file_full_path = os.path.join(input_directory, filename)
    if os.path.isdir(file_full_path):
        print('Skipping directory ' + filename)
        continue

    with open(file_full_path, 'r') as file:
        try:
            data = file.read()
            results = analyzer.analyze(text=data, language='en')
            output_full_path = os.path.join(output_directory, os.path.basename(filename))
            with open(output_full_path, 'w') as out_file:
                # Write in JSONL format - we do this in a loop because the type
                # of the result does not directly serialize to JSON
                for result in results:
                    out_file.write(json.dumps(result.to_dict()))
                    out_file.write('\n')
        except Exception as e:
            print('Failed to process ' + filename)
            print(e)