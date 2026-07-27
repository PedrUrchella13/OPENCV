# PeopleDetectionAI

Projeto inicial de infraestrutura para o sistema de detecção e contagem de pessoas com OpenCV, YOLO e arquitetura em camadas.

## Sprint 0 — Infraestrutura

Esta sprint cria a base do projeto com:

- estrutura de pastas organizada;
- configuração centralizada;
- módulos de apoio para camera, detector, tracker, counter, services, UI e utilidades;
- ponto de entrada principal.

## Sprint 1 — Captura de vídeo

Esta sprint implementa o fluxo de captura de vídeo com:

- abstração de câmera para OpenCV e DroidCam;
- serviço de captura com redimensionamento configurável;
- renderização de overlay com câmera, FPS e resolução;
- integração com o ponto de entrada principal.

## Sprint 2 — Detecção de objetos

Esta sprint implementa a detecção de pessoas com YOLO, incluindo:

- detector especializado para pessoas;
- integração com o fluxo principal de vídeo;
- desenho de caixas ao redor das detecções na tela;
- configuração de confiança e modelo via arquivo de configuração.

## Sprint 3 — Rastreamento

Esta sprint implementa o rastreamento de pessoas com IDs estáveis, incluindo:

- tracker baseado em centroides;
- associação de detecções entre frames;
- visualização do identificador do track nas caixas desenhadas;
- configuração de distância e desaparecimento via arquivo de configuração.

## Sprint 4 — Contagem de pessoas

Esta sprint implementa a contagem de pessoas com uma linha virtual, incluindo:

- contador baseado em linha virtual;
- incremento do total quando um track cruza a linha;
- visualização da linha e do total na tela;
- configuração de posição e direção via arquivo de configuração.

## Sprint 5 — Detecção facial

Esta sprint implementa a detecção facial com Haar Cascade, incluindo:

- detector de rostos via OpenCV;
- integração opcional ao pipeline principal;
- marcação visual de rostos detectados com cor distinta;
- configuração do modelo via arquivo de configuração.

## Sprint 6 — Interface

Esta sprint implementa uma interface gráfica simples com Tkinter, incluindo:

- visualização da câmera em uma janela dedicada;
- painel lateral com status e resumo;
- botões para iniciar e parar a execução;
- integração com o pipeline principal.

## Sprint 7 — Logs

Esta sprint implementa um sistema de logging profissional com:

- configuração de nível de log via arquivo de configuração;
- saída para console e arquivo em disco;
- rotação automática de arquivos de log;
- registro de eventos principais do fluxo de execução.

## Sprint 8 — Métricas

Esta sprint adiciona monitoramento leve da execução com:

- medição de tempo por frame;
- cálculo de FPS médio;
- resumo de pessoas e detecções em tempo real;
- exibição de métricas na UI e no overlay do vídeo.

## Próximo passo

A sprint 8 foi implementada e está pronta para evolução para persistência analítica ou alertas.
