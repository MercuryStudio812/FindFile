import os

def find_path():
    valid_formats = ['docx', 'pdf', 'xml', 'doc', 'txt', 'odt', 'rtf', 'xls', 'xlsx', 'xlsm']
    files_path = []

    path = input("Enter path to folder with your files: ")

    try:
        print("starting find...")

        with os.scandir(path) as f:
            for file in f:
                if file.is_file():
                    if os.path.splitext(file.name)[1].lower().lstrip(".") in valid_formats:
                        files_path.append(os.path.abspath(file.path))
                        print(f"find: {file.name}")
        print("Find finish")
        return files_path
    
    except Exception as e:
        print(f"Error: {str(e)}")
        return []


def analise_files():
    valid_files = []
    text_formats = ['txt', 'xml', 'rtf']

    files = find_path()
    guest = input('''
Enter a key words (if it 2 and more, enter with "," and without space): ''')
    key_words = [w.strip().lower() for w in guest.split(",") if w.strip()]

    if not key_words:
        print("No keywords")
        return valid_files

    for file in files:
        if os.path.splitext(file)[1].lower().lstrip(".") not in text_formats:
            continue

        try:
            with open(file, "r", encoding="utf-8") as f:
                content = f.read().lower()
        except Exception as e:
            print(f"Skip {file}: {str(e)}")
            continue

        for word in key_words:
            if word in content:
                valid_files.append(file)
                print(f"Append: {file}")
                break

    return valid_files