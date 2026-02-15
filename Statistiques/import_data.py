# Ce fichier va permettre d'importer les fichiers CSV et de les mettres sous forme de dictionnaire pour travailler avec.

def lire_csv(path: str()) -> dict():
    fichier = open(path).read() # Ici j'importe le fichier entier sous format string, il faut maintenant le mettre en forme
    dico = {} # Je crée le dictionnaire 

    taille_ligne1 = fichier.index("\n") # Je crée une variable qui contient la taille de la ligne 1
    mots = "" # Je crée une variable string vide pour stocker le mot petit à petit 

    # Pour les titres de colonnes 
    for i in fichier[0:taille_ligne1]: # Boucle sur les caractères de la première ligne
        if i != ",": # Si ce n'est pas un séparateur
            mots += i # Je rajoute le caractère à mon mot en formation
        else: # Sinon
            dico[mots] = [] # Je crée la colonne 
            mots = "" # Et je reset mon mot
    dico[mots] = [] # Ici c'est pour le dernier mot vu qu'il n'y a pas de séparateur sur la dernière ligne
    
    list_keys = list(dico.keys()) # Je crée une ligne des colonnes
    count_columns = 0 # Je crée un compte des colonnes 
    
    list_tempo = [] # Je crée une liste temporaire
    # Pour le contenu de colonne
    for i in fichier[taille_ligne1+1:-1]: #Je boucle sur le reste en commençant par ce qui n'est pas \n
        if count_columns == len(list_keys): # sinon ça fait une boucle de trop
            break
        if i != "\n": # Si ce n'est pas un retour à la ligne
            if i != ",": # Si ce n'est pas un séparateur
                mots += i # Je rajoute le caractère à mon mot en formation
            else: # Sinon
                list_tempo.append(mots) # Je crée la colonne 
                mots = "" # Et je reset mon mot
        else:
            dico[list_keys[count_columns]] = list_tempo
            list_tempo = [] # Je crée une liste temporaire
            count_columns +=1 # Je passe à la colonne suivante
    
    return dico



