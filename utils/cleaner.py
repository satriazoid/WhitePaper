import re

def clean_text(text):
    if not text:
        return ""
    
    # Menghapus sitasi sesuai permintaan anda
    text = text.replace('\\', '')
    
    # Menghapus [cite: 7, 8]
    text = re.sub(r'\\', '', text)
    
    # Menghapus simbol markdown AI [cite: 24]
    text = re.sub(r'[*#_>]', '', text)
    
    # SOLUSI ERROR LINE 8: Gunakan replace literal, bukan regex r'\'
    text = text.replace('\\', '')
    
    # Merapikan spasi dan enter
    text = re.sub(r' +', ' ', text)
    text = re.sub(r'\n\s*\n', '\n\n', text)
    
    return text.strip()