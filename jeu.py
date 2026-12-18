from base_de_donnees import enregistrer_score
from combat import lancer_combat_a_mort
from equipe import creer_equipe
from joueur import afficher_score, creer_joueur
from leaderboard import afficher_leaderboard_joueur
from menu import error_message_choice, get_valid_choice


def lancer_jeu(db):
	joueur = creer_joueur(db)

	while True:
		equipe = creer_equipe(db)
		waves = lancer_combat_a_mort(db, joueur, equipe)
		joueur.waves = waves
		afficher_score(joueur)
		afficher_leaderboard_joueur(db, joueur.to_db_score())
		if not replay():
			break
	enregistrer_score(db, joueur.to_db_score())


def replay():
	choice = get_valid_choice("Voulez-vous rejouer ?\n1. Oui\n2. Non\nEntrez votre choix: ",
                           ["1. Oui", "2. Non"], error_message_choice)
	return choice == 1
