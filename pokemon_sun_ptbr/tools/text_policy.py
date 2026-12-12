"""Política exclusiva da edição acentuada."""
import unicodedata
POLICY="pt-BR-acentuado-v1"
def normalize_text(s):
    return unicodedata.normalize("NFC",s)
def violations(s):
    return [] if s==normalize_text(s) else ["NFC"]
