import copy
import random

from affichage import afficher_evenements
from base_de_donnees import enregistrer_score, recuperer_monstres_db, supprimer_personnage_db
from base_de_donnees import enregistrer_sauvegarde, recuperer_monstres_db, supprimer_personnage_db

def est_entite_en_vie(entite):
	return entite["hp"] > 0


def est_equipe_en_vie(equipe):
	for membre in equipe:
		if est_entite_en_vie(membre):
			return True
	return False


def recuperer_membres_en_vie(equipe):
	membres_en_vie = []
	for membre in equipe:
		if est_entite_en_vie(membre):
			membres_en_vie.append(membre)
	return membres_en_vie


def selectionner_monstre_aleatoire(monstres):
	return random.choice(monstres)


def choose_target_in_team(equipe):
	return random.choice(equipe)


def copy_entity(entite):
	return copy.deepcopy(entite)


def copy_team(equipe):
	return [copy_entity(membre) for membre in equipe]


def infliger_degats(atk, defn):
	degats = max(atk["attack"] - defn["defense"], 1)
	defn["hp"] = max(defn["hp"] - degats, 0)
	return f"{atk['name']} inflige {degats} degats a {defn['name']}"


def equipe_attaque_monstre(membres_en_vie, monstre):
	evenements = []
	for membre in membres_en_vie:
		if est_entite_en_vie(monstre):
			evenements.append({"message": infliger_degats(membre, monstre),
			                  "team": copy_team(membres_en_vie), "monster": copy_entity(monstre)})
	return evenements


def monstre_attaque_equipe(monstre, equipe):
	evenements = []
	if not est_entite_en_vie(monstre):
		return []
	membres_en_vie = recuperer_membres_en_vie(equipe)
	target = choose_target_in_team(membres_en_vie)
	evenements.append({"message": infliger_degats(monstre, target),
	                  "monster": copy_entity(monstre), "team": copy_team(equipe)})
	return evenements


# lancer vague (equipe, monstre)
# 	Boucle tant que monstre et equipe sont en vie
# 		recuperer liste des membres de l'equipe en vie
# 		equipe attaque monstre
# 			Pour chaque membre de l'equipe en vie
# 				attaque monstre
# 		monstre attaque equipe
# 			selectionner une cible
# 			attaquer cible
# 		afficher les evenements du tour
# 			Afficher Etat des entites
# 				Afficher equipe
# 				Afficher Monstre
# 			Affiche les evenements
# 			Afficher Etat des entites
# 	retourner est equipe en vie ?
def lancer_vague(joueur, equipe, monstre):
	while est_entite_en_vie(monstre) and est_equipe_en_vie(equipe):
		# TODO: Affichage RICH
		evenements = []

		membres_en_vie = recuperer_membres_en_vie(equipe)

		evenements += equipe_attaque_monstre(membres_en_vie, monstre)
		evenements += monstre_attaque_equipe(monstre, equipe)

		afficher_evenements(joueur, evenements)

		# input("")

	return est_equipe_en_vie(equipe)


def lancer_combat_a_mort(db, joueur, equipe):
	monstres = recuperer_monstres_db(db)
	joueur.actual_wave = 1
	while est_equipe_en_vie(equipe):
		monstre = copy_entity(selectionner_monstre_aleatoire(monstres))
		victoire = lancer_vague(joueur, equipe, monstre)
		if victoire:
			joueur.actual_wave += 1
			# enregistrer la sauvegarde du joueur dans la base de données
			enregistrer_sauvegarde(db,joueur, equipe)
	#supprimer lla sauvegarde du joueur de la base de données
	supprimer_personnage_db(db, joueur)
	return joueur.actual_wave