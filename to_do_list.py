#Nous allons coder une petite to do list 

taches = []
taches_terminees = []
menu_actif = True

while menu_actif: #Ici c'est pour afficher un menu avec des choix pour l'utilisateur
    print ("1.Ajouter une tâche")
    print ("2.Afficher les tâches")
    print ("3.Terminer une tâche")
    print ("4.Suppression d'une tâche")
    print ("5.Quitter")

    choix = input("Que voulez-vous faire ? (1,2,...) ")

    if choix == "1":
        taches.append(input(f"Quelle tâche voulez-vous ajouter ? "))
        taches_terminees.append(False)
    if choix == "2":
        print("=== Vos tâches ===")
        for i in range(len(taches)):
            if taches_terminees[i] == True:
                print(f"La tache {taches[i]} est terminer ✅")
            else:
                print(f"La tache {taches[i]} n'est pas terminer ❌")
    if choix == "3":
        for i in range(len(taches)):
            print(f"{i} - {taches[i]}")
        numero = input(f"Saisir le numéro de la tâche : ")
        taches_terminees[int(numero)] = True 
    if choix == "4":
        suppression = input(f"Quelle tâche voulez-vous supprimer ?")
        index = int(suppression)
        taches.pop(index) #Supprime la tache
        taches_terminees.pop(index) #Supprime de tâche terminées
    if choix == "5":
        menu_actif = False