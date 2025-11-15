import ply.yacc as yacc
from snakelexer import tokens

syntax_errors = []  # Liste pour collecter les erreurs syntaxiques
semantic_errors = []  # Liste pour collecter les erreurs sémantiques

# Dictionnaire pour stocker les valeurs des variables
symbol_table = {}

precedence = (
    ('right', 'POWER'),  # Exponentiation (droite)
    ('left', 'DIVIDE', 'MODULO', 'MULTIPLY'),  # Priorité de multiplication et division
    ('left', 'PLUS', 'MINUS'),  # Priorité de l'addition et de la soustraction
    ('left', 'AND'),
    ('left', 'OR'),
    ('right', 'UMINUS'),  # Pour l'opérateur unaire -
)



def p_program(p):
    '''program : SNK_BEGIN statements SNK_END'''
    # Validation syntaxique réussie
    pass


def p_statements(p):
    '''statements : statement
                  | statements statement'''
    pass


# Déclarations de variables
def p_statement_declaration(p):
    '''statement : SNK_INT var_list END_MARKER
                 | SNK_REAL var_list END_MARKER
                 | SNK_STRG var_list END_MARKER'''
    for var in p[2]:
        if var in symbol_table:
            semantic_errors.append(f"Erreur sémantique : La variable '{var}' est déjà déclarée.")
        else:
            # Initialiser avec une valeur par défaut selon le type
            default_value = 0 if p[1] in ["Snk_Int", "Snk_Real"] else ""
            symbol_table[var] = {"type": p[1], "value": default_value}


def p_statement_assignment(p):
    '''statement : SET ID NUMBER END_MARKER
                  | SET ID CHAINE END_MARKER
                 | GET ID FROM ID END_MARKER'''
    if p[1] == "Set":

        if p[2] not in symbol_table:
            semantic_errors.append(f"Erreur sémantique : La variable '{p[2]}' n'a pas été déclarée.")
        else:
            var_type = symbol_table[p[2]]["type"]
            value = p[3]

            try:
                if var_type == "Snk_Int":
                    symbol_table[p[2]]["value"] = int(value)
                elif var_type == "Snk_Real":
                    symbol_table[p[2]]["value"] = float(value)
                elif var_type == "Snk_Strg":
                    if isinstance(value, str):
                        symbol_table[p[2]]["value"] = value
                    else :
                        semantic_errors.append(
                            f"Erreur sémantique : La variable '{p[2]}' est de type chaîne et ne peut pas être affectée à un nombre.")
                else:
                    semantic_errors.append(f"Erreur sémantique : Type inconnu pour la variable '{p[2]}'.")
            except ValueError:
                semantic_errors.append(
                    f"Erreur sémantique : La valeur '{value}' n'est pas valide pour le type {var_type}.")

    elif p[1] == "Get":
        if p[2] not in symbol_table:
            semantic_errors.append(f"Erreur sémantique : La variable cible '{p[2]}' n'a pas été déclarée.")
        elif p[4] not in symbol_table:
            semantic_errors.append(f"Erreur sémantique : La variable source '{p[4]}' n'a pas été déclarée.")
        else:
            target_type = symbol_table[p[2]]["type"]
            source_type = symbol_table[p[4]]["type"]
            if target_type != source_type:
                semantic_errors.append(
                    f"Erreur sémantique : Incompatibilité de type entre '{p[2]}' ({target_type}) et '{p[4]}' ({source_type}).")
            else:
                # Propagation de la valeur
                symbol_table[p[2]]["value"] = symbol_table[p[4]]["value"]


def p_statement_condition(p):
    '''statement : IF DEBUTCONDITION conditions FINCONDITION statement ELSE statement
                 | IF DEBUTCONDITION conditions FINCONDITION BEGIN statements END ELSE statement
                 | IF DEBUTCONDITION conditions FINCONDITION statement ELSE BEGIN statements END
                 | IF DEBUTCONDITION conditions FINCONDITION BEGIN statements END ELSE BEGIN statements END
                 | IF DEBUTCONDITION conditions FINCONDITION statement
                 | IF DEBUTCONDITION conditions FINCONDITION BEGIN statements END'''
    pass
def p_conditions(p):
    '''conditions : condition
                  | conditions AND condition
                  | conditions OR condition'''
    pass

def p_condition(p):
    '''condition : ID OPERATEUR ID
    | ID OPERATEUR NUMBER
    | NUMBER OPERATEUR ID
    | NUMBER OPERATEUR NUMBER
   '''
    if not isinstance(p[3], (int, float))  :
        if p[1] not in symbol_table and p[3] not in symbol_table:
            semantic_errors.append(
                f"Erreur sémantique : Les variables '{p[1]}' et '{p[3]}' ne sont pas déclarées.")  # Si les deux identifiants sont dans la table
            pass  # Les deux identifiants existent, donc on continue
        elif p[1] not in symbol_table:
            semantic_errors.append(
                f"Erreur sémantique : La variable '{p[1]}'  n'est  pas déclarées.")  # Si seulement le premier identifiant est dans la table
            pass  # Le premier est valide, mais on va vérifier le deuxième (qui peut être un nombre)
        elif p[3] not in symbol_table:
            semantic_errors.append(
                f"Erreur sémantique : La variable  '{p[3]}' n'est  pas déclarées.")  # Si seulement le deuxième identifiant est dans la table
            pass  # Le deuxième est valide, mais on va vérifier le premier (qui peut être un nombre)


# Instruction pour afficher des valeurs ou des chaînes
def p_statement_output(p):
    '''statement : SNK_PRINT CHAINE END_MARKER
                 | SNK_PRINT var_list END_MARKER'''
    if not isinstance(p[2], str):  # Si c'est une chaîne, on peut l'imprimer directement
        # Si c'est une liste de variables, on vérifie si elles sont déclarées
        for var in p[2]:
            if var not in symbol_table:
                semantic_errors.append(f"Erreur sémantique : La variable '{var}' n'a pas été déclarée.")


def p_statatement_expression(p):
    '''statement : SET ID expression END_MARKER
                     '''
    if p[2] not in symbol_table:
        semantic_errors.append(f"Erreur sémantique : La variable '{p[1]}' n'a pas été déclarée.")




# Commentaires ignorés
def p_statement_commentaire(p):
    '''statement : COMMENTAIRE CHAINE'''
    pass


# Liste de variables
def p_var_list(p):
    '''var_list : ID
                | var_list SEPARATEUR ID'''
    if len(p) == 2:
        p[0] = [p[1]]  # Une seule variable
    else:
        p[0] = p[1] + [p[3]]  # Liste des variables concaténées


# Grammaire des expressions arithmétiques
def p_expression_binop(p):
    '''expression : expression PLUS expression
                  | expression MINUS expression
                  | expression DIVIDE expression
                  | expression MODULO expression
                  | expression POWER expression
                  | expression MULTIPLY expression'''

    # Vérification des types des opérandes
    if not isinstance(p[1], (int, float)) or not isinstance(p[3], (int, float)):
        semantic_errors.append(
            f"Erreur sémantique : Les opérandes doivent être de type 'int' ou 'float', mais '{p[1]}' et '{p[3]}' ont été trouvés.")
        p[0] = None
        return

    # Effectuer les opérations arithmétiques
    if p[2] == '+':
        p[0] = p[1] + p[3]
    elif p[2] == '-':
        p[0] = p[1] - p[3]
    elif p[2] == '*':
        p[0] = p[1] * p[3]
    elif p[2] == '/':
        if p[3] == 0:
            semantic_errors.append(f"Erreur sémantique : Division par zéro détecté  ==> {p[1]} / {p[3]}.")
            p[0] = None
        else:
            p[0] = p[1] / p[3]

    elif p[2] == '%':
        if p[3] == 0:
            semantic_errors.append(f"Erreur sémantique : Modulo par zéro ==> {p[1]} % {p[3]}.")
            p[0] = None
        else:
            p[0] = p[1] % p[3]
    elif p[2] == '^':
        p[0] = p[1] ** p[3]


def p_expression_group(p):
    'expression : LPAREN expression RPAREN'
    p[0] = p[2]


def p_expression_number(p):
    'expression : NUMBER'
    p[0] = p[1]


def p_expression_uminus(p):
    'expression : MINUS expression %prec UMINUS'
    p[0] = -p[2]


def p_expression_id(p):
    'expression : ID'
    if p[1] not in symbol_table:
        semantic_errors.append(f"Erreur sémantique : La variable '{p[1]}' n'a pas été déclarée.")
        p[0] = None
    else:
        var_info = symbol_table[p[1]]
        if var_info["value"] is None:
            semantic_errors.append(f"Erreur sémantique : La variable '{p[1]}' n'a pas été initialisée.")
            p[0] = None
        elif var_info["type"] in ["Snk_Int", "Snk_Real"]:
            p[0] = var_info["value"]
        else:
            semantic_errors.append(f"Erreur sémantique : La variable '{p[1]}' n'est pas un nombre.")
            p[0] = None


# Gestion des erreurs syntaxiques
def p_error(p):
    if p:
        error_message = f"Erreur syntaxique : '{p.value}'"
        syntax_errors.append(error_message)
        parser.errok()
    else:
        syntax_errors.append("Erreur syntaxique : fin de fichier inattendue.")


# Création du parser
parser = yacc.yacc()

def syntax_analysis(data, chaine):
    global syntax_errors  # Accès à la liste globale des erreurs syntaxiques

    # Réinitialisation
    syntax_errors = []  # Vide la liste des erreurs syntaxiques

    # Analyse syntaxique
    parser.parse(data)

    if syntax_errors:
        for error in syntax_errors:
            chaine += error + "\n"
    else:
        chaine += "Analyse syntaxique terminée : aucun problème détecté.\n"

    return chaine


def semantic_analysis(data, chaine):
    global semantic_errors, symbol_table  # Accès aux erreurs et à la table des symboles

    # Réinitialisation
    semantic_errors = []  # Vide la liste des erreurs sémantiques
    symbol_table = {}  # Réinitialise la table des symboles pour une nouvelle analyse

    # Analyse syntaxique (doit précéder l'analyse sémantique)
    parser.parse(data)

    if semantic_errors:
        for error in semantic_errors:
            chaine += error + "\n"
    else:
        chaine += "Analyse sémantique terminée : aucun problème détecté.\n"
    return chaine