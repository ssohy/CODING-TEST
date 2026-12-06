import re

def solution(files):
    pattern = re.compile(r'(\D+)(\d{1,5})(.*)')
    return sorted(files, key=lambda file: (
        pattern.match(file).group(1).lower(),
        int(pattern.match(file).group(2))
    ))