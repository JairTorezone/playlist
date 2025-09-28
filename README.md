# Playlist Manager CLI

Um simples sistema de gerenciamento de músicas via linha de comando (CLI), desenvolvido em Python. O projeto foi estruturado utilizando a arquitetura **MVC (Model-View-Controller)** e segue os princípios do **Clean Code** para garantir um código legível, manutenível e escalável.

## ✨ Features

* **Cadastrar Novas Músicas**: Adicione músicas à sua coleção informando título, artista e ano.
* **Gerar Playlist Aleatória**: Crie e visualize uma playlist com todas as suas músicas em ordem aleatória.

## 🏛️ Estrutura do Projeto

O projeto segue uma estrutura de pastas clara que separa as responsabilidades da aplicação:

```
playlist/
├── src/
│   ├── controllers/        # (Controller) Orquestra a lógica da aplicação
│   │   ├── playlist_creator_controller.py
│   │   └── song_register_controller.py
│   ├── models/             # (Model) Camada de dados e regras de negócio
│   │   ├── entities/
│   │   │   └── music.py
│   │   └── repositories/
│   │       └── musics_repository.py
│   ├── view/               # (View) Camada de interação com o usuário
│   │   ├── first_view.py
│   │   ├── playlist_creator_view.py
│   │   └── song_register_view.py
│   └── main/               # Ponto de entrada e composição da aplicação
│       ├── process_handler.py
│       └── constructor/
│           ├── playlist_creator_constructor.py
│           └── song_register_constructor.py
└── run.py                  # Arquivo para iniciar a aplicação
```

## 🚀 Como Executar

### Pré-requisitos

* Python 3.8 ou superior

### Passos

1.  Clone este repositório:
    ```bash
    git clone [https://github.com/JairTorezone/playlist.git](https://github.com/JairTorezone/playlist.git)
    cd playlist
    ```

2.  (Opcional, mas recomendado) Crie e ative um ambiente virtual:
    ```bash
    # Windows
    python -m venv venv
    .\venv\Scripts\activate

    # Linux / macOS
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  Execute a aplicação:
    ```bash
    python run.py
    ```

## 🎨 Princípios de Design

* **Model-View-Controller (MVC)**: A arquitetura central que separa a lógica de negócio (Model), da interface do usuário (View) e da orquestração (Controller).
* **Repository Pattern**: A camada de acesso aos dados é abstraída através de um repositório, desacoplando a lógica de negócio do método de armazenamento (atualmente, em memória).
* **Singleton Pattern**: O repositório é implementado como um Singleton para garantir uma única fonte de dados consistente durante toda a execução do programa.
* **Clean Code**: Foco em nomes descritivos, funções pequenas com responsabilidade única (SRP) e baixo acoplamento entre os componentes.