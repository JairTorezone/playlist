import os

class SongRegisterView:
    def registry_song_initial(self) -> dict:
        self.__clear()
        print("Implementar Nova Música \n\n")

        title = input ("Informe o nome da musica: ")
        artist = input ("Informe o nome do artista: ")
        year = input ("Informe o ano de publicação: ")

        new_song_informations = {
            "title": title, "artist" : artist, "year": year
        }

        return new_song_informations
    
    def __clear(self):
        os.system("cls||celar")

    def registry_song_success(self, controller_response: dict) -> None:
        message = '''

        Musica cadastrada com sucesso!

        * Título: {}
        * Quantidade: {}
        '''. format(
            controller_response["attributes"]["title"],
            controller_response["count"]
        )
        print(message)

    def registry_song_fail(self, controller_response: dict) -> None:
        self.__clear()

        message = '''
        Falha ao cadastrar a musica

        * Erro: {}
        '''.format(
            controller_response["error"],
        )
        print(message)
