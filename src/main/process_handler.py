from src.view.first_view import introduction_page
from .constructor.song_register_constructor import song_register_process
from .constructor.playlist_creator_constructor import play_creator_process

def start() -> None:
    while True:

        command = introduction_page()
        
        if command == "1": song_register_process()
        elif command == "2": play_creator_process()
        elif command == "5": exit()
        else: print("\n Comando não encontrado, tente novamente! \n")