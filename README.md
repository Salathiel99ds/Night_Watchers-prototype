
# Night Watchers Prototype 

> "Este projeto é a primeira materialização de algo com que eu já sonhava há muito tempo..."

Night Watchers é um jogo 2D desenvolvido em Python com Pygame para a disciplina de Introdução à Programação (2026.2) do Centro de Informática da Universidade Federal de Pernambuco (CIn-UFPE).

O jogo foi idealizado por José Salathiel e desenvolvido em conjunto com João Marcelo, Francisco Gabriel, João Moinhos e Rafael Ferreira.

## Sobre o jogo

O protótipo adapta um pequeno trecho do universo de Night Watchers, mais especificamente do seu Arco Brasileiro, em que Levi entra em conflito com o Flagelo Fulgurante, um dos onze Pivôs, grupo seleto que representa as grandes potências contemporâneas.

A história se passa em Recife, tendo como principais cenários o Centro de Informática da UFPE e o Marco Zero. Durante a exploração, o jogador encontra objetos que contribuem tanto para a progressão do jogo quanto para a compreensão dos acontecimentos da narrativa.

A ideia é apresentar parte desse universo por meio de uma experiência interativa, conciliando os conhecimentos adquiridos durante a disciplina com elementos de narrativa, ambientação e design de personagens.

## Jogabilidade

O jogador controla Levi em um ambiente 2D, podendo explorar diferentes cenários, interagir com objetos e acompanhar o desenvolvimento da história.

- Resolução de 960 × 540 pixels.
- Limite de 144 FPS.
- Movimentação com sprites direcionais.
- Colisões com paredes, obstáculos e limites dos cenários.
- Transições entre ambientes interligados.
- Sistema de coleta e interação com objetos.
- Cutscenes e diálogos relacionados à narrativa.
- Telas de início, tutorial, vitória e derrota.
- Sistema de áudio com 15 efeitos sonoros, incluindo coleta de objetos, movimentação, combate, navegação no menu, vitória e derrota.

### Controles do jogo

| Tecla | Função |
| :--- | :--- |
| WASD ou setas direcionais | Movimentar Levi. |
| E | Interagir com o smartphone. |
| Espaço | Fechar mensagens dos coletáveis e avançar os diálogos. |
| J | Executar o ataque Sign. |
| K | Utilizar a defesa FTLL, mantendo a tecla pressionada. |
| L | Ativar Barricades quando disponível. |
| Espaço (repetidamente) | Executar a sequência de golpes do Barricades. |
| Enter | Confirmar opções no menu e avançar etapas do tutorial. |
| R | Reiniciar a partida nas telas de vitória e derrota. |
| F3 | Ativar ou desativar a exibição de FPS no título da janela. |

O sistema de movimentação permite caminhar e correr em oito direções. A corrida é ativada automaticamente após um segundo de movimentação contínua ou ao pressionar duas vezes uma tecla de movimento em um intervalo de até 0,3 segundo.

## Objetos coletáveis

Diferentemente de coletáveis utilizados apenas para aumentar a pontuação do jogador, os objetos de Night Watchers possuem funções relacionadas ao desenvolvimento da história.

| Coletável | Função |
| :--- | :--- |
| Crachá | Permite que Levi tenha acesso ao interior do CIn. |
| Jornal | Apresenta informações sobre a situação política e institucional do Brasil dentro do universo do jogo. |
| Smartphone | Revela mensagens que ajudam a contextualizar os acontecimentos da narrativa. |

A obtenção de cada objeto é registrada por meio de variáveis booleanas, utilizadas para controlar a progressão e impedir que uma mesma coleta ocorra repetidamente.

A interface do jogo apresenta um contador geral dos itens coletados e contadores individuais para o crachá, o jornal e o smartphone, permitindo ao jogador acompanhar seu progresso durante a exploração.

O crachá e o jornal são coletados automaticamente por meio da colisão do personagem com os objetos, enquanto o smartphone exige a interação pela tecla E. A coleta dos três itens é obrigatória para liberar o acesso à Grad05 e prosseguir para a etapa final da narrativa.

## Cenários

Os ambientes foram desenvolvidos com base em locais reais, adaptados às necessidades do jogo e às limitações de uma representação bidimensional.

Atualmente, a exploração do Centro de Informática é dividida nos seguintes ambientes:

- Exterior do CIn;
- Entrada;
- Hall;
- Corredor 1;
- Jardim interno;
- Corredor 2;
- Grad05.

O Hall funciona como ponto de conexão entre diferentes partes do edifício. A presença de obstáculos em determinadas passagens faz com que o jogador explore caminhos alternativos.

Além dos ambientes do CIn, o jogo conta com uma representação noturna do Marco Zero do Recife, integrada à progressão da história e destinada ao combate final entre Levi e o Flagelo Fulgurante, encerrando o segmento narrativo adaptado.

## Sistema de combate

O combate final ocorre no Marco Zero do Recife, onde Levi enfrenta o Flagelo Fulgurante em duas fases: humana e vampírica.

### Mecânicas de combate

- **Sign (J):** ataque principal de Levi, causando 8 pontos de dano na primeira fase e 12 na segunda.

- **FTLL (K):** habilidade defensiva utilizada ao manter a tecla pressionada. Possui duas cargas na primeira fase e uma na segunda.

- **Barricades (L):** habilidade especial disponível exclusivamente na segunda fase, quando Levi possui entre 1 e 10 pontos de vida e o Flagelo entre 1 e 25 pontos de vida.

### Fases do combate

Na primeira fase, o jogador deve reduzir a vida do Flagelo a zero utilizando Sign para iniciar a segunda fase.

Na segunda fase, o Flagelo recupera sua vida e apresenta ataques mais rápidos e maior dano. O ataque Sign não consegue derrotá-lo definitivamente, sendo necessário utilizar Barricades.

Após ativar Barricades, o jogador deve pressionar a tecla Espaço oito vezes em até três segundos. Caso consiga, derrotará o Flagelo. Caso contrário, Levi será derrotado.

## Capturas de tela

### Menu inicial e tutorial


### Ambientes do CIn



### Personagens e cutscenes



### Marco Zero


## Arquitetura e organização do projeto

O código foi dividido em diferentes arquivos para facilitar a organização, a manutenção e o desenvolvimento simultâneo das funcionalidades pelos integrantes da equipe.

```text
Night_Watchers-prototype/
├── .github/
│   └── workflows/
│       └── tests.yml
├── assets/
├── personagens/
│   └── jogador.py
├── Cutscenes/
│   ├── Cut_scene_grad05.py
│   └── Cut_scene_mz.py
├── Telas/
│   ├── game_over.py
│   ├── tela_start.py
│   ├── tela_tutorial.py
│   └── tela_vitoria.py
├── Testes/
├── main.py
├── mapa.py
├── Marco_Zero.py
├── sons.py
├── requirements.txt
├── .gitignore
└── README.md
```

### Principais arquivos

- **main.py:** responsável pela inicialização do jogo, pelo loop principal, pelo gerenciamento dos estados, pelos coletáveis e pelas transições entre os ambientes.

- **mapa.py:** reúne os cenários do Centro de Informática, incluindo a representação dos ambientes e a definição das áreas de colisão.

- **personagens/jogador.py:** responsável pela movimentação, representação e colisões do personagem controlado pelo jogador.

- **Marco_Zero.py:** responsável pelo cenário do Marco Zero, integrado à progressão do jogo, e pelas mecânicas do combate final contra o Flagelo Fulgurante.

- **Cutscenes/:** diretório destinado às sequências narrativas da Grad05 e do Marco Zero.

- **Telas/:** diretório que reúne as interfaces de início, tutorial, vitória e derrota.

- **sons.py:** responsável pelo carregamento, gerenciamento, controle de volume e reprodução dos efeitos sonoros do jogo.

- **assets/:** diretório destinado ao armazenamento dos recursos gráficos e audiovisuais utilizados no projeto.

- **Testes/:** diretório que reúne os testes automatizados das funcionalidades do jogo.

- **requirements.txt:** arquivo que define as dependências necessárias para executar o projeto.

- **.github/workflows/tests.yml:** arquivo de configuração da integração contínua e da execução automatizada dos testes pelo GitHub Actions.

## Como executar

É necessário possuir o Git e o Python instalados no computador. Recomenda-se utilizar o Python 3.11 ou 3.13 para garantir a compatibilidade com o Pygame.

Clone o repositório:

```bash
git clone https://github.com/Salathiel99ds/Night_Watchers-prototype.git
```

Acesse a pasta do projeto:

```bash
cd Night_Watchers-prototype
```

Instale as dependências:

```bash
python -m pip install -r requirements.txt
```

Execute o arquivo principal:

```bash
python main.py
```

Caso existam diferentes versões do Python instaladas no Windows, é possível utilizar o Python 3.13 explicitamente:

```powershell
py -3.13 -m pip install -r requirements.txt
py -3.13 main.py
```

## Testes automatizados e integração contínua

O projeto possui 176 testes automatizados, desenvolvidos utilizando a biblioteca unittest do Python e organizados em 10 arquivos no diretório Testes/.

Os testes abrangem as seguintes funcionalidades:

- Movimentação e colisões do jogador.
- Mapas e transições entre cenários.
- Sistema de coleta de objetos.
- Interface e contadores (HUD).
- Mecânicas de combate.
- Telas e menus.
- Cutscenes e diálogos.
- Sistema de efeitos sonoros.
- Integração entre os componentes do jogo.

### Execução dos testes

Para executar os testes localmente, utilize o comando:

```bash
python -m unittest discover -s Testes -v
```

### Integração contínua

O projeto utiliza GitHub Actions para automatizar a validação do código em pushes e Pull Requests direcionados à branch principal (main).

O workflow, definido em .github/workflows/tests.yml, realiza a instalação das dependências, a verificação da sintaxe, a validação das importações das interfaces e a execução dos testes automatizados.

## Conceitos da disciplina aplicados

Durante o desenvolvimento do Night Watchers, foram utilizados diversos conceitos abordados ao longo da disciplina de Introdução à Programação.

- **Condicionais:** utilizadas nas verificações de colisão, coleta de objetos, transições entre cenários e mudanças de estado do jogo.

- **Laços de repetição:** utilizados no loop principal, no processamento dos eventos e na renderização dos elementos presentes nos cenários.

- **Listas e tuplas:** utilizadas para armazenar obstáculos, mensagens, coordenadas, dimensões e cores.

- **Dicionários:** utilizados para organizar os efeitos sonoros, armazenar sprites direcionais e associar informações a chaves específicas.

- **Conjuntos (sets):** utilizados para controlar as teclas de movimentação pressionadas e identificar novos acionamentos durante a movimentação do personagem.

- **Variáveis booleanas:** utilizadas para registrar a obtenção dos coletáveis e controlar a execução de determinados eventos.

- **Funções e métodos:** utilizados para separar as responsabilidades de movimentação, atualização, renderização e processamento de eventos.

- **Programação Orientada a Objetos:** aplicada na construção das classes responsáveis pelo jogador, mapas, interfaces, cutscenes e gerenciamento do jogo.

- **Modularização:** utilizada para distribuir o código em diferentes arquivos, facilitando sua manutenção e integração.

### Exemplos de aplicação

Registro do estado dos coletáveis:

```python
self.tem_cracha = False
self.tem_jornal = False
self.smartphone_lido = False
```

Verificação da coleta do crachá:

```python
if jogador_rect.colliderect(self.cracha):
    self.tem_cracha = True
```

Controle temporal dentro do loop principal:

```python
dt = self.relogio.tick(self.fps) / 1000
```

Inicialização do jogo por meio da classe principal:

```python
if __name__ == "__main__":
    jogo = Jogo()
    jogo.executar()
```

## Desafios, erros e lições aprendidas

### Construção dos cenários e transições

Um dos maiores desafios encontrados durante o desenvolvimento foi a construção dos ambientes do Centro de Informática e a integração das passagens entre eles.

Em determinados momentos, o personagem era reposicionado incorretamente após atravessar uma passagem, retornava para um ambiente diferente do esperado ou ficava impossibilitado de prosseguir.

Para solucionar esses problemas, foi necessário revisar as condições de transição, as coordenadas de entrada e saída e a atualização das áreas de colisão de cada cenário.

### Integração dos coletáveis

A implementação dos objetos exigiu que o sistema de coleta estivesse relacionado à progressão do jogo. O crachá, por exemplo, precisava ser registrado antes que o personagem pudesse acessar o interior do edifício.

A utilização de variáveis booleanas permitiu controlar essas condições e evitar a repetição indevida das interações.

### Sprites e movimentação

Outro desafio foi a integração das sprites direcionais com a movimentação do personagem.

As diferenças entre as dimensões das imagens e das áreas de colisão exigiram ajustes para manter a representação visual do personagem alinhada ao seu comportamento dentro dos cenários.

### Utilização do GitHub

A utilização do GitHub também apresentou dificuldades durante o desenvolvimento, principalmente na integração de funcionalidades produzidas em branches diferentes.

Em algumas situações, alterações realizadas simultaneamente ocasionaram conflitos, tornando necessária a recuperação de versões anteriores e a revisão dos arquivos antes da integração.

Essas dificuldades contribuíram para uma melhor compreensão do controle de versões e da importância da comunicação entre os integrantes.

### Adaptação da narrativa

Por se tratar da adaptação de um universo narrativo mais amplo, foi necessário estabelecer quais elementos poderiam ser desenvolvidos dentro do escopo da disciplina.

Parte da história original precisou ser condensada ou adaptada, buscando preservar sua identidade sem comprometer a viabilidade técnica do protótipo.

### Balanceamento do combate

O desenvolvimento do combate final exigiu ajustes nos valores de dano, na velocidade dos ataques, nas cargas de defesa e nas condições de ativação das habilidades especiais.

A implementação das duas fases do Flagelo Fulgurante também exigiu a adaptação do tutorial para manter a coerência entre as instruções apresentadas e as mecânicas do combate.

### Testes automatizados e integração contínua

A integração das diferentes funcionalidades exigiu a validação do comportamento do jogo após as alterações realizadas pelos integrantes.

Para auxiliar nesse processo, foram implementados testes automatizados com unittest e um sistema de integração contínua pelo GitHub Actions, permitindo identificar falhas e verificar se novas alterações comprometem funcionalidades existentes.

## Divisão das responsabilidades

| Integrante | Responsabilidades |
| :--- | :--- |
| **José Salathiel (jsma)** | Idealização do projeto, desenvolvimento da narrativa, estrutura principal do código, construção dos cenários, colisões, transições, coletáveis e resolução de problemas durante a integração. |
| **João Marcelo (jmfs3)** | Desenvolvimento do código, correção de erros, implementação da tela de derrota, auxílio na documentação e preparação da apresentação. |
| **Francisco Gabriel (fgbg)** | Criação e integração das sprites, movimentação direcional, recursos gráficos, fontes, ajustes nas interfaces e organização dos arquivos de imagem. |
| **João Moinhos (jamm)** | Desenvolvimento do código, criação e integração do menu inicial, tutorial, tela de derrota, produção de sprites e correção de falhas. |
| **Rafael Ferreira (rfmm)** | Desenvolvimento do código, implementação dos recursos sonoros, criação da interface de vitória, integração da tela de conclusão, documentação e preparação da apresentação. |

Além das responsabilidades individuais, os integrantes colaboraram na correção de erros, nos testes e na integração das diferentes partes do jogo.

---

Projeto desenvolvido pela Equipe 5 para a disciplina de Introdução à Programação — CIn/UFPE, 2026.2.
. 
