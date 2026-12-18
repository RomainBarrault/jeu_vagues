import os

import pymongo


client = pymongo.MongoClient(os.getenv("MONGO_URL"))


def connect_db():
	db = client["game_db"]
	return db


def close_db():
	client.close()


def recuperer_persos_db(db):
	return list(db["characters"].find())


def recuperer_monstres_db(db):
	return list(db["monsters"].find())


def get_score_db(db):
	return list(db.scores.find())


def enregistrer_score(db, score):
	db.scores.insert_one(score)

# enregistrer la partie du joueur
def enregistrer_sauvegarde(db, joueur, equipe):
	# creer la sauvegarde (nom, numero de la vague, equipe)
	sauvegarde = {"player_name": joueur.name, "wave": joueur.actual_wave, "team": equipe}
	# la remplacer si elle existe, sinon la creer (upsert)
	db["sauvegarde_jeu"].replace_one({"player_name": joueur.name}, sauvegarde, upsert=True)


# supprimer sauvegarde du personnage dans la base de données
def supprimer_personnage_db(db, joueur):
	#  supprimer le personnage de la base de données
	db["sauvegarde_jeu"].delete_one({"player_name": joueur.name})