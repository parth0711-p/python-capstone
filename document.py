class Document:
    """Reads text from a .txt file."""

    def __init__(self, file_path):
        self.file_path = file_path

    def read(self):
        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                return file.read()
        except UnicodeDecodeError:
            print("Could not read this file as UTF-8 text.")
            return ""
        except OSError as error:
            print("File error:", error)
            return ""
