import nltk
import re
import string
import unicodedata
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

nltk.download('stopwords')
nltk.corpus.stopwords.words('portuguese')

# Download das bases
nltk.download('punkt_tab')

def normaliza_texto(x):

    if isinstance(x, str):

        # transforma a string toda em minuscula
        x = x.lower()

        # normalização dos dados
        x = unicodedata.normalize("NFKD", x).encode("ASCII", "ignore").decode("utf-8")

        # remove pontuacoes
        punctuations = string.punctuation
        table = str.maketrans({key: " " for key in punctuations})
        x = x.translate(table)

        # retira espacos em branco que estejam em excesso
        x = re.sub(re.compile(r" +"), " ",x)

        return " ".join([w for w in x.split()])

    else:

        return None


def trata_texto(x):

        stop_words_pt = nltk.corpus.stopwords.words("portuguese")
        stop_words_en = nltk.corpus.stopwords.words("english")

        if isinstance(x, str):
            x = normaliza_texto(x)
            #x = "".join([w for w in x if not w.isdigit()])
            #x = [t for t in x if t not in stop_words_pt]
            #x = [t for t in x if t not in stop_words_en]
            #x = [y for y in x if len(y) > 2]
            return " ".join([t for t in x])

        else:
            return None


def une_dados(x, colunas):

    texto_unido = ''
    for coluna in colunas:
        if isinstance(x[coluna], str):
          texto_unido += x[coluna] + ' '

    return texto_unido