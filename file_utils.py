"""File utility functions."""

import os
import json


def read_file(path):
    f = open(path, "r")
    content = f.read()
    f.close()
    return content


def write_file(path, content):
    f = open(path, "w")
    f.write(content)
    f.close()


def read_json(path):
    data = read_file(path)
    return json.loads(data)


def write_json(path, data):
    content = json.dumps(data)
    write_file(path, content)


def list_files(directory, extension=None):
    files = []
    for f in os.listdir(directory):
        full_path = os.path.join(directory, f)
        if os.path.isfile(full_path):
            if extension == None:
                files.append(full_path)
            elif f.endswith(extension):
                files.append(full_path)
    return files


def get_file_size(path):
    return os.path.getsize(path)


def copy_file(src, dst):
    content = read_file(src)
    write_file(dst, content)


def merge_json_files(file_paths):
    merged = {}
    for path in file_paths:
        data = read_json(path)
        for key in data:
            merged[key] = data[key]
    return merged
