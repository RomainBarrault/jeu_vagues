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
