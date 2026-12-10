
<p align="center">
  <img src="docs/imagens/banner.png" alt="Night Watchers - Arco Brasileiro" width="100%">
</p>

<h1 align="center">Night Watchers Prototype</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11%20%7C%203.13-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Pygame-2.6-2D9C3C" alt="Pygame">
  <img src="https://img.shields.io/badge/testes-176%20aprovados-success" alt="Testes">
  <a href="https://github.com/Salathiel99ds/Night_Watchers-prototype/actions/workflows/tests.yml"><img src="https://github.com/Salathiel99ds/Night_Watchers-prototype/actions/workflows/tests.yml/badge.svg" alt="Testes automatizados"></a>
  <img src="https://img.shields.io/badge/CIn--UFPE-IP%202026.2-B22222" alt="CIn-UFPE">
</p>

<p align="center">
  <a href="#sobre-o-jogo">Sobre</a> •
  <a href="#jogabilidade">Jogabilidade</a> •
  <a href="#controles-do-jogo">Controles</a> •
  <a href="#sistema-de-combate">Combate</a> •
  <a href="#capturas-de-tela">Capturas</a> •
  <a href="#como-executar">Como executar</a> •
  <a href="#divisão-das-responsabilidades">Equipe</a>
</p>

> "Este projeto é a primeira materialização de algo com que eu já sonhava há muito tempo..."

Night Watchers é um jogo 2D desenvolvido em Python com Pygame para a disciplina de Introdução à Programação (2026.2) do Centro de Informática da Universidade Federal de Pernambuco (CIn-UFPE).

O jogo foi idealizado por José Salathiel e desenvolvido em conjunto com João Marcelo, Francisco Gabriel, João Moinhos e Rafael Ferreira.

## Sobre o jogo

O protótipo adapta um pequeno trecho do universo de Night Watchers, mais especificamente do seu Arco Brasileiro, em que Levi entra em conflito com o Flagelo Fulgurante, um dos onze Pivôs, grupo seleto que representa as grandes potências contemporâneas.

A história se passa em Recife, tendo como principais cenários o Centro de Informática da UFPE e o Marco Zero. Durante a exploração, o jogador encontra objetos que contribuem tanto para a progressão do jogo quanto para a compreensão dos acontecimentos da narrativa.

A ideia é apresentar parte desse universo por meio de uma experiência interativa, conciliando os conhecimentos adquiridos durante a disciplina com elementos de narrativa, ambientação e design de personagens.

<p align="center">
  <img src="docs/imagens/demo.gif" alt="Exploração do CIn e combate no Marco Zero" width="80%">
  <br>
  <sub>Exploração do CIn e combate contra o Flagelo no Marco Zero.</sub>
</p>

### Personagens

<p align="center">
  <img src="docs/imagens/personagens.png" alt="Levi e as duas fases do Flagelo Fulgurante" width="90%">
</p>

| Personagem | Descrição |
| :--- | :--- |
| **Levi** | Protagonista controlado pelo jogador, que explora o CIn e enfrenta o Flagelo no Marco Zero. |
| **Flagelo Fulgurante** | Um dos onze Pivôs e chefe final do protótipo, que luta em duas fases: humana e vampírica. |

## Jogabilidade

O jogador controla Levi em um ambiente 2D, podendo explorar diferentes cenários, interagir com objetos e acompanhar o desenvolvimento da história.

- Resolução de 960 × 540 pixels.
- Limite de 144 FPS.
- Movimentação com sprites direcionais.
- Colisões com paredes, obstáculos e limites dos cenários.
- Transições entre ambientes interligados.
- Sistema de coleta e interação com objetos.
- Cutscenes e diálogos relacionados à narrativa.
- Telas de início, introdução, tutorial, pausa, vitória, derrota e créditos.
- Sistema de áudio com 15 efeitos sonoros, incluindo coleta de objetos, movimentação, combate, navegação no menu, vitória e derrota, além de músicas de fundo para a exploração e para o combate.
- Visual em pixel art nos cenários, personagens, caixas de diálogo e interfaces.
- Seletor de dificuldade (Fácil, Normal e Difícil) no menu inicial.
- Checkpoint no combate final, estatísticas da partida e recorde de tempo.

### Controles do jogo

**Exploração**

| Tecla | Função |
| :--- | :--- |
| <kbd>W</kbd> <kbd>A</kbd> <kbd>S</kbd> <kbd>D</kbd> ou setas direcionais | Movimentar Levi. |
| <kbd>E</kbd> | Interagir com o smartphone. |
| <kbd>Espaço</kbd> | Fechar mensagens dos coletáveis e avançar os diálogos. |

**Combate**

| Tecla | Função |
| :--- | :--- |
| <kbd>J</kbd> | Executar o ataque Sign. |
| <kbd>K</kbd> ou <kbd>Q</kbd> | Utilizar a defesa FTLL, mantendo a tecla pressionada. |
| <kbd>L</kbd> | Ativar Barricades quando disponível. |
| <kbd>Espaço</kbd> (repetidamente) | Executar a sequência de golpes do Barricades. |

**Menus e sistema**

| Tecla | Função |
| :--- | :--- |
| <kbd>Enter</kbd> | Confirmar opções no menu e avançar etapas do tutorial. |
| <kbd>A</kbd> <kbd>D</kbd> ou setas laterais | Escolher a dificuldade no menu inicial. |
| <kbd>Tab</kbd> | Pular a introdução. |
| <kbd>Esc</kbd> | Pausar o jogo durante a exploração e o combate. |
| <kbd>C</kbd> | Recomeçar a luta na tela de derrota ou abrir os créditos na tela de vitória. |
| <kbd>R</kbd> | Reiniciar a partida nas telas de vitória e derrota. |
| <kbd>M</kbd> | Ligar ou desligar o som. |
| <kbd>F11</kbd> | Alternar entre janela e tela cheia. |
| <kbd>F12</kbd> | Salvar uma captura de tela na pasta capturas/. |
| <kbd>F3</kbd> | Ativar ou desativar a exibição de FPS no título da janela. |

O sistema de movimentação permite caminhar e correr em oito direções. A corrida é ativada automaticamente após um segundo de movimentação contínua ou ao pressionar duas vezes uma tecla de movimento em um intervalo de até 0,3 segundo. Durante a corrida, Levi levanta uma pequena poeira atrás dos pés.

### Fluxo da partida

1. **Menu inicial:** o jogador escolhe a dificuldade e inicia a partida.
2. **Introdução:** uma sequência narrativa apresenta Recife, o Flagelo e o CIn, com o texto surgindo letra por letra.
3. **Exploração do CIn:** Levi coleta os três objetos e avança pelos ambientes.
4. **Grad05:** cutscene com diálogos e o encontro com o Flagelo.
5. **Marco Zero:** combate final em duas fases.
6. **Vitória ou derrota:** exibição das estatísticas, do recorde e dos créditos, ou a opção de recomeçar a luta.

## Objetos coletáveis

Diferentemente de coletáveis utilizados apenas para aumentar a pontuação do jogador, os objetos de Night Watchers possuem funções relacionadas ao desenvolvimento da história.

| | Coletável | Função |
| :---: | :--- | :--- |
| <img src="assets/imagens/coletaveis/cracha.png" width="32" alt="Crachá"> | Crachá | Permite que Levi tenha acesso ao interior do CIn. |
| <img src="assets/imagens/coletaveis/jornal.png" width="32" alt="Jornal"> | Jornal | Apresenta informações sobre a situação política e institucional do Brasil dentro do universo do jogo. |
| <img src="assets/imagens/coletaveis/smartphone.png" width="32" alt="Smartphone"> | Smartphone | Revela mensagens que ajudam a contextualizar os acontecimentos da narrativa. |

A obtenção de cada objeto é registrada por meio de variáveis booleanas, utilizadas para controlar a progressão e impedir que uma mesma coleta ocorra repetidamente.

A interface do jogo apresenta um contador geral dos itens coletados e contadores individuais para o crachá, o jornal e o smartphone, permitindo ao jogador acompanhar seu progresso durante a exploração.

O crachá e o jornal são coletados automaticamente por meio da colisão do personagem com os objetos, enquanto o smartphone exige a interação pela tecla E. A coleta dos três itens é obrigatória para liberar o acesso à Grad05 e prosseguir para a etapa final da narrativa.

Os objetos flutuam e brilham no chão para chamar a atenção do jogador. Ao serem coletados, o jornal e o smartphone exibem seu conteúdo em pixel art: a capa da Gazeta Noturna e a tela de bloqueio do celular de LVN.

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

Para facilitar a orientação, a exploração conta com:

- **Penumbra:** no exterior e na entrada do CIn, a noite escurece a tela e apenas a área em volta de Levi fica iluminada.
- **Nome da sala:** ao entrar em um ambiente, o nome aparece no topo da tela, com uma transição suave entre as salas.
- **Setas de saída:** indicam as passagens disponíveis, em dourado quando liberadas e em vermelho quando bloqueadas.
- **Minimapa:** mostra as salas já visitadas e a posição atual de Levi.

Além dos ambientes do CIn, o jogo conta com uma representação noturna do Marco Zero do Recife, integrada à progressão da história e destinada ao combate final entre Levi e o Flagelo Fulgurante, encerrando o segmento narrativo adaptado.

## Sistema de combate

O combate final ocorre no Marco Zero do Recife, onde Levi enfrenta o Flagelo Fulgurante em duas fases: humana e vampírica.

### Mecânicas de combate

- **Sign (J):** ataque principal de Levi, causando 8 pontos de dano na primeira fase e 12 na segunda.

- **FTLL (K ou Q):** habilidade defensiva utilizada ao manter a tecla pressionada. Possui duas cargas na primeira fase e uma na segunda.

- **Defesa perfeita e contra-ataque:** ao iniciar a defesa até 0,25 segundo antes do golpe, o Flagelo fica atordoado por 1 segundo. Nesse intervalo, o próximo Sign causa o dobro de dano.

- **Aviso do martelo:** antes de cada golpe, um círculo vermelho do tamanho do alcance do martelo aparece em volta do Flagelo e se preenche até o momento do impacto.

- **Barricades (L):** habilidade especial disponível exclusivamente na segunda fase, quando Levi possui entre 1 e 10 pontos de vida e o Flagelo entre 1 e 25 pontos de vida.

### Fases do combate

Na primeira fase, o jogador deve reduzir a vida do Flagelo a zero utilizando Sign para iniciar a segunda fase.

Na segunda fase, o Flagelo recupera sua vida e apresenta ataques mais rápidos e maior dano. O ataque Sign não consegue derrotá-lo definitivamente, sendo necessário utilizar Barricades.

Após ativar Barricades, o jogador deve pressionar a tecla Espaço oito vezes em até três segundos. Caso consiga, derrotará o Flagelo. Caso contrário, Levi será derrotado.

### Dificuldade

A dificuldade escolhida no menu altera o dano e a velocidade do Flagelo e a exigência do Barricades. O modo Normal mantém os valores originais do combate.

| Dificuldade | Dano do Flagelo (fase humana / vampírica) | Barricades |
| :--- | :--- | :--- |
| Fácil | 10 / 14 | 6 toques em 4 segundos |
| Normal | 15 / 19 | 8 toques em 3 segundos |
| Difícil | 20 / 24 | 10 toques em 2,5 segundos |

### Checkpoint, estatísticas e recorde

Caso Levi seja derrotado no Marco Zero, a tecla C recomeça a luta sem repetir a exploração. A tela de derrota também exibe uma dica aleatória sobre o combate.

Ao vencer, o jogador visualiza o tempo da partida, os itens coletados, os golpes acertados, o dano sofrido, os bloqueios realizados e o melhor tempo registrado, salvo no arquivo recorde.json.

## Capturas de tela

### Menu inicial e tutorial

| | |
| :---: | :---: |
| <img src="docs/imagens/menu.png" alt="Menu inicial"> | <img src="docs/imagens/introducao.png" alt="Introdução"> |
| Menu inicial com seletor de dificuldade | Introdução narrativa |
| <img src="docs/imagens/tutorial.png" alt="Tutorial"> | <img src="docs/imagens/pausa.png" alt="Tela de pausa"> |
| Tutorial | Tela de pausa com os controles |

### Ambientes do CIn

| | |
| :---: | :---: |
| <img src="docs/imagens/exterior_cin.png" alt="Exterior do CIn"> | <img src="docs/imagens/hall_cin.png" alt="Hall do CIn"> |
| Exterior do CIn com penumbra e minimapa | Hall do CIn com o jornal |
| <img src="docs/imagens/jardim_interno.png" alt="Jardim interno"> | <img src="docs/imagens/smartphone.png" alt="Smartphone de LVN"> |
| Jardim interno com o smartphone | Mensagem no smartphone de LVN |

### Personagens e cutscenes

<p align="center">
  <img src="docs/imagens/grad05.png" alt="Cutscene da Grad05" width="80%">
  <br>
  <sub>Cutscene da Grad05, com retratos e caixas de diálogo em pixel art.</sub>
</p>

### Marco Zero

| | |
| :---: | :---: |
| <img src="docs/imagens/marco_zero_aviso.png" alt="Aviso do martelo"> | <img src="docs/imagens/marco_zero_contra_ataque.png" alt="Defesa perfeita e contra-ataque"> |
| Aviso do martelo | Defesa perfeita e contra-ataque |
| <img src="docs/imagens/marco_zero_fase_vampirica.png" alt="Fase vampírica"> | <img src="docs/imagens/game_over.png" alt="Tela de derrota"> |
| Fase vampírica do Flagelo | Derrota com dica e checkpoint |

### Vitória e créditos

| | |
| :---: | :---: |
| <img src="docs/imagens/vitoria.png" alt="Tela de vitória"> | <img src="docs/imagens/creditos.png" alt="Créditos"> |
| Vitória com estatísticas e recorde | Créditos da equipe |

## Arquitetura e organização do projeto

O código foi dividido em diferentes arquivos para facilitar a organização, a manutenção e o desenvolvimento simultâneo das funcionalidades pelos integrantes da equipe.

```text
Night_Watchers-prototype/
├── .github/
│   └── workflows/
│       └── tests.yml
├── assets/
│   ├── fontes/
│   ├── imagens/
│   └── sons/
├── docs/
│   └── imagens/
├── ferramentas/
├── personagens/
│   └── jogador.py
├── Cutscenes/
│   ├── Cut_scene_grad05.py
│   ├── Cut_scene_mz.py
│   ├── caixa_dialogo.py
│   └── maquina_escrever.py
├── Telas/
│   ├── caixas.py
│   ├── cenario_noturno.py
│   ├── game_over.py
│   ├── tela_creditos.py
│   ├── tela_introducao.py
│   ├── tela_pausa.py
│   ├── tela_start.py
│   ├── tela_tutorial.py
│   └── tela_vitoria.py
├── Testes/
├── efeitos_combate.py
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

- **Cutscenes/:** diretório destinado às sequências narrativas da Grad05 e do Marco Zero, incluindo as caixas de diálogo em pixel art (caixa_dialogo.py) e o efeito de texto letra por letra (maquina_escrever.py).

- **Telas/:** diretório que reúne as interfaces de início, introdução, tutorial, pausa, vitória, derrota e créditos, além dos componentes visuais compartilhados (caixas.py e cenario_noturno.py).

- **efeitos_combate.py:** responsável pela espada de Levi, pelo rastro dos golpes e pela defesa no combate.

- **sons.py:** responsável pelo carregamento, gerenciamento, controle de volume e reprodução dos efeitos sonoros e das músicas de fundo, além da opção de silenciar o jogo.

- **assets/:** diretório destinado ao armazenamento dos recursos gráficos, fontes e sons utilizados no projeto.

- **ferramentas/:** scripts auxiliares utilizados para gerar cenários, efeitos visuais, retratos dos personagens e sprites da fase vampírica do Flagelo.

- **docs/imagens/:** capturas de tela utilizadas neste README.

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

### Identidade visual em pixel art

A adoção de um estilo único em pixel art exigiu a padronização de cenários, personagens, fontes e interfaces. Os elementos visuais precisaram ser integrados sem alterar a lógica já desenvolvida pela equipe, mantendo os testes automatizados funcionando e respeitando os pixels verificados nas telas.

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
| **Francisco Gabriel (fgbg)** | Criação e integração das sprites, movimentação direcional, recursos gráficos em pixel art (cenários, telas, caixas de diálogo e fase vampírica do Flagelo), fontes, ajustes nas interfaces, organização dos arquivos de imagem e recursos extras (pausa, checkpoint, minimapa, estatísticas, créditos, dificuldade, músicas e efeitos de combate). |
| **João Moinhos (jamm)** | Desenvolvimento do código, criação e integração do menu inicial, tutorial, tela de derrota, produção de sprites e correção de falhas. |
| **Rafael Ferreira (rfmm)** | Desenvolvimento do código, implementação dos recursos sonoros, criação da interface de vitória, integração da tela de conclusão, documentação e preparação da apresentação. |

Além das responsabilidades individuais, os integrantes colaboraram na correção de erros, nos testes e na integração das diferentes partes do jogo.

---

<p align="center">
  <sub>Projeto desenvolvido pela Equipe 5 para a disciplina de Introdução à Programação — CIn/UFPE, 2026.2.</sub>
</p>
