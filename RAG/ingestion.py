import re
def load_document(filePath):
    """read document from file"""
    with open(filePath,"r",encoding="utf-8") as f:
        return f.read()


def clean_text(text):
    """cleaning of text like removing whitespace"""
    text=re.sub(r'\s+',' ',text)
    text=text.strip()
    return text
