def merge_files(file_names, output_file_name):
    files_data = []

    for file_name in file_names:
        with open(file_name, encoding='utf-8') as f:
            lines = [line.rstrip('\n') for line in f]
            line_count = len(lines)
            files_data.append([file_name, lines, line_count])

    sorted_files_data = sorted(files_data, key=lambda x: x[-1], reverse=False)

    with open(output_file_name, 'w',  encoding='utf-8') as f:

        for files in sorted_files_data:

            f.write(f'{files[0]}\n{files[-1]}\n')

            for fil in files[1]:
                f.write(f'{fil}\n')

    return sorted_files_data
