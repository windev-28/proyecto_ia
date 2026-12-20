NOMBRE = "ArchWin"
VERSION = "0.1.0"
LEMA = "Aprender construyendo."


MODELO = "llama3"

try:
    from config_local import MODELO
except ImportError:
    pass

IDIOMA = "es"
MAX_HISTORIAL = 20

