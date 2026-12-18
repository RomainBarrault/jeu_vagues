import os

from InquirerPy import inquirer

from config import MENU


def clear_console():
    # 'nt' correspond à Windows, 'posix' correspond à Linux et macOS
    os.system('cls' if os.name == 'nt' else 'clear')


def error_message_choice():
	print("Choix invalide, veuillez choisir une option valide")


def create_menu_message():
	message = "Entrez votre choix: "
	return message


# 		recuperer un choix valide (message, options, erreur)
# 			tant que INFINI
# 				Afficher les options
# 				demander un choix
# 				si choix est valid
# 					renvoyer le choix
# 				erreur()
# 			Validite:
# 				verifier que le choix est un entier
# 				verifier que le choix est dans un interval
def get_valid_choice(message, options, error_message):
	clear_console()
	choice = inquirer.select(
		message=message,
		choices=options,
	).execute()
	return options.index(choice) + 1


def is_valid(choice, options):

	if not choice.isdigit():
		return False

	choice = int(choice)

	if choice < 1 or choice > len(options):
		return False

	return True


def get_menu_choice():
	message = create_menu_message()
	choice = get_valid_choice(message, MENU, error_message_choice)
	return choice
