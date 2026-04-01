import re
files=[
    'backend/Al-Falaq.txt',
    'backend/Al-Ikhlas.txt',
    'backend/Al-Lahab.txt',
    'backend/An-Nas.txt',
    'backend/An-Nasr.txt',
]


def read_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        lines=f.readlines()
    return lines



def search_word(word):
    results = {}

    for filepath in files:
        matching_lines = []
        lines = read_file(filepath)

        for line in lines:
            if re.search(word, line, re.IGNORECASE):
                matching_lines.append(line.strip())

        if matching_lines:
            filename = filepath.split('/')[-1]
            results[filename] = matching_lines

    return results

def main():
    word = input("Enter a word to search: ").strip()
    results= search_word(word)

    if not results:
        print(f"'{word}' was not found in any file.")
    else:
         for filename, lines in results.items():
              print(f"\n--- {filename} ---")
              for line in lines:
                print(f"  > {line}")

main()
    