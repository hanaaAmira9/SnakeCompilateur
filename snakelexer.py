import ply.lex as lex
lexical_errors=[]
# Liste des tokens

tokens = (
    'SNK_BEGIN', 'SNK_STRG', 'SNK_END', 'BEGIN', 'END', 'SNK_PRINT',
    'SNK_INT', 'SNK_REAL', 'SET', 'GET', 'FROM', 'COMMENTAIRE', 'IF',
    'ELSE', 'DEBUTCONDITION', 'FINCONDITION', 'SEPARATEUR', 'END_MARKER',
    'OPERATEUR', 'NUMBER', 'ID', 'CHAINE', 'PLUS', 'MINUS', 'MULTIPLY',
    'DIVIDE', 'MODULO', 'POWER', 'LPAREN', 'RPAREN' ,'AND', 'OR'   # Ajoutez ces trois tokens ici
)

reserved = {
    'Snk_Begin': 'SNK_BEGIN',
    'Snk_Strg': 'SNK_STRG',        # chaîne de caractères (Snk_Strg)
    'Snk_End': 'SNK_END',       # fin du programme (Snk_End)
    'Begin': 'BEGIN',  # début de bloc (Begin)
    'End': 'END',    # fin de bloc (End)
    'Snk_Print': 'SNK_PRINT',
    'Snk_Int': 'SNK_INT',
    'Snk_Real': 'SNK_REAL',
    'Set': 'SET',
    'Get': 'GET',
    'from': 'FROM',
    'if': 'IF',
    'else': 'ELSE',
    '[': 'DEBUTCONDITION',
    ']': 'FINCONDITION',
    ',': 'SEPARATEUR',
    '#': 'END_MARKER',
}

token_descriptions = {
    'SNK_BEGIN': 'mot clé de début de programme',
    'SNK_STRG': 'mot clé pour chaîne de caractères ',
    'SNK_END': 'mot clé de fin de programme ',
    'BEGIN': 'mot clé de début de bloc ',
    'END': 'mot clé de fin de bloc ',
    'SNK_PRINT': 'mot clé pour affichage ',
    'SNK_INT': 'mot clé de déclaration du type entier ',
    'SNK_REAL': 'mot clé de déclaration du type réel ',
    'SET': 'mot clé pour affectation d’une valeur ',
    'GET': 'mot clé pour récupération de valeur ',
    'FROM': 'mot clé pour la source de la valeur ',
    'COMMENTAIRE': 'commentaire',
    'IF': 'mot clé pour conditionnel ',
    'ELSE': 'mot clé pour le bloc alternatif ',
    'DEBUTCONDITION': 'Début de condition ',
    'FINCONDITION': 'Fin de condition ',
    'SEPARATEUR': 'séparateur de variables ou arguments ',
    'END_MARKER': 'fin d’instruction ',
    'OPERATEUR': 'opérateur de comparaison',
    'NUMBER': 'nombre ',
    'ID': 'identificateur ',
    'CHAINE': 'chaîne de caractères entre guillemets ',
    'PLUS': 'opérateur d’addition',
    'MINUS': 'opérateur de soustraction',
    'MULTIPLY': 'opérateur de multiplication',
    'DIVIDE': 'opérateur de division',
    'MODULO': 'opérateur de modulo',
    'POWER': 'opérateur de puissance',
    'AND': 'opérateur logique ET (&&)',
    'OR': 'opérateur logique OU (||)',
}


# Ignore les espaces et les tabulations
t_ignore = ' \t | '
# Règles simples pour les opérateurs
t_POWER = r'\^'
t_LPAREN = r'\('
t_RPAREN = r'\)'
t_PLUS = r'\+'
t_MINUS = r'-'
t_MULTIPLY = r'\*'
t_DIVIDE = r'/'
t_MODULO = r'%'
t_AND = r'&&'
t_OR = r'\|\|'

def t_SNK_BEGIN(t):
    r'Snk_Begin'
    return t

def t_SNK_STRG(t):
    r'Snk_Strg'
    return t

def t_SNK_END(t):
    r'Snk_End'
    return t

def t_BEGIN(t):
    r'Begin'
    return t

def t_END(t):
    r'End'
    return t

def t_SNK_PRINT(t):
    r'Snk_Print'
    return t

def t_SNK_INT(t):
    r'Snk_Int'
    return t

def t_SNK_REAL(t):
    r'Snk_Real'
    return t

def t_SET(t):
    r'Set'
    return t

def t_GET(t):
    r'Get'
    return t

def t_FROM(t):
    r'from'
    return t

def t_COMMENTAIRE(t):
    r'\#\#[^\n]*'  # Capture tout ce qui commence par '##' jusqu'à la fin de la ligne
    pass

def t_IF(t):
    r'If'
    return t

def t_ELSE(t):
    r'Else'
    return t

def t_DEBUTCONDITION(t):
    r'\['  # Début de condition
    return t

def t_FINCONDITION(t):
    r'\]'  # Fin de condition
    return t

def t_SEPARATEUR(t):
    r','  # Séparateur de variables ou arguments
    return t

def t_END_MARKER(t):
    r'\#'  # Fin d'instruction
    return t

def t_OPERATEUR(t):
    r'==|!=|>=|<=|<|>'
    return t

def t_CHAINE(t):
    r'"[^"\n]*"|\'[^\'\n]*\''
    t.value = t.value[1:-1]  # Supprimer les guillemets autour de la chaîne
    return t



def t_NUMBER(t):
    r'\d+\.\d+|\d+'  # Correspond aux nombres (entiers ou réels)
    t.value = float(t.value) if '.' in t.value else int(t.value)
    return t

# Règle pour les identifiants : on doit s'assurer que les mots réservés sont capturés avant
def t_ID(t):

    r'[a-zA-Z_][a-zA-Z_0-9]*'  # Correspond aux identifiants (commencent par une lettre ou un underscore)
    return t

# Fonction pour gérer les erreurs
def t_error(t):
    error_message = f"Erreur lexicale : caractère illégal '{t.value[0]}' à la ligne {t.lexer.lineno}"
    errors.append(error_message)
    t.lexer.skip(1)


# Gérer les nouvelles lignes pour le suivi du numéro de ligne
def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

errors = []  # Liste pour collecter les erreurs lexicales

# Initialiser le lexer
lexer = lex.lex()

# Exemple d'entrée à analyser

def lexical_Analysis(data, chaine):
    global errors  # Accès à la liste globale des erreurs

    # Réinitialisation
    errors = []  # Vide la liste des erreurs lexicales
    lexer.lineno = 1  # Réinitialise le numéro de ligne

    # Analyse lexicale
    lexer.input(data)  # Charge les données à analyser
    for token in lexer:
        description = token_descriptions.get(token.type, "Type inconnu")
        chaine += f"Ligne {token.lineno}  :  {token.value} ==>  {description}\n"

    # Ajout des erreurs lexicales si présentes
    if errors:
        chaine += "\nErreurs lexicales: \n"
        for error in errors:
            chaine += error + "\n"

    # Message si aucune erreur détectée
    if not errors:
        chaine += "\nAnalyse lexicale terminée : aucun problème détecté.\n"

    return chaine