"""Prepare and normalize training corpora for PavTok & PaVTrain."""
from pavrix.data.indic_normalize import normalize_indic

if __name__ == "__main__":
    print(normalize_indic("नमस्ते भारत"))
