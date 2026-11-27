# SST-1 OC Lab — Simulador da 3dfx Voodoo Graphics

Projeto acadêmico desenvolvido em Python para simular, por meio de um modelo matemático, o comportamento da aceleradora gráfica 3dfx Voodoo Graphics baseada no chipset SST-1, lançada em 1996. A aplicação permite ajustar frequências, tensão modelada e refrigeração, observar indicadores estimados de desempenho e temperatura e registrar testes de overclock.

## 👥 Integrante

- **Lucas Alves dos Santos** — desenvolvimento da aplicação, modelagem matemática do simulador, interface e integração com o banco de dados.

## 📌 Descrição

O SST-1 OC Lab é um simulador didático que permite estudar como alterações no Core Clock e no Memory Clock podem influenciar o desempenho relativo, a temperatura, o consumo estimado e a estabilidade de uma configuração baseada na 3dfx Voodoo Graphics.

A configuração de referência utiliza Core Clock de 50 MHz e Memory Clock de 50 MHz. O usuário pode alterar os parâmetros do modelo, comparar o resultado com a configuração original, executar benchmarks simulados, salvar perfis de overclock e consultar o histórico das execuções.

A aplicação apresenta cinco áreas principais:

- **Comece aqui:** introdução ao projeto, referências de hardware e roteiro de avaliação.
- **Painel de engenharia:** controles de simulação, indicadores e gráficos de desempenho, temperatura e potência.
- **Histórico:** consulta e exportação dos benchmarks registrados.
- **Perfis salvos:** criação, carregamento e exclusão de configurações de overclock.
- **Metodologia:** descrição das equações, parâmetros e limitações do modelo.

> **Limitação da simulação:** o sistema não é um emulador elétrico ou de ciclo do SST-1, não executa jogos reais e não controla uma placa física. FPS, pontuação, potência, temperatura e probabilidade de falha são estimativas produzidas pelo modelo matemático. A tensão de referência, os coeficientes térmicos e o limite de temperatura são parâmetros didáticos, não especificações universais ou medições de uma placa física.

## 🛠️ Tecnologias

- **Frontend:** Streamlit, com componentes interativos para os controles e visualização dos resultados.
- **Gráficos e apresentação de dados:** Plotly e Pandas.
- **Backend:** Python 3; módulo próprio de simulação matemática em `voodoo_sim/engine.py`.
- **Persistência e acesso a dados:** SQLite e SQLAlchemy 2.x.
- **Testes automatizados:** Pytest.
- **Qualidade de código:** Ruff e GitHub Actions para verificações automatizadas no repositório.
- **Ambiente de desenvolvimento:** Visual Studio Code, com configuração de execução pelo comando F5.

## ⚙️ Como executar

### Requisitos

- Windows 10 ou Windows 11, 64 bits.
- Python 3.11, 3.12, 3.13, 3.14 ou 3.15, 64 bits.
- Python Launcher (`py`) instalado.
- Visual Studio Code. As extensões Python e Python Debugger da Microsoft são recomendadas.
- Conexão com a internet na primeira execução, para baixar as bibliotecas do projeto.

### Execução recomendada pelo Visual Studio Code

1. Extraia o arquivo ZIP do projeto.
2. Abra o Visual Studio Code e selecione **Arquivo → Abrir Pasta**. Escolha a pasta `voodoo_sst1_lab`, que contém `app.py` e `INICIAR.bat`.
3. Caso solicitado, instale as extensões **Python** e **Python Debugger**, da Microsoft.
4. Abra **Executar e Depurar**, selecione **Executar SST-1 OC Lab (F5)** e pressione **F5**.
5. Na primeira execução, a tarefa configurada no VS Code cria o ambiente virtual `.venv` e instala automaticamente as dependências de `requirements.txt`.
6. Quando a preparação terminar, o Streamlit inicia a aplicação e abre o painel no navegador, normalmente em `http://localhost:8501`.

**Alternativa:** também é possível iniciar a aplicação com duplo clique no arquivo `INICIAR.bat`, localizado na raiz do projeto. Esse arquivo executa a preparação do ambiente e inicia o Streamlit sem exigir que o usuário digite os comandos de instalação manualmente.

### Execução manual (opcional)

Se preferir executar pelo terminal, abra-o na pasta do projeto e utilize:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

### Configuração do ambiente

Não é necessário criar um arquivo `.env` para executar a versão acadêmica. O projeto não depende de chaves de API ou serviços externos. Por padrão, o banco é armazenado em `data/voodoo_sim.db`.

Opcionalmente, o caminho do banco pode ser alterado pelas variáveis de ambiente `VOODOO_DB_PATH` ou `VOODOO_DATABASE_URL`. Para a execução normal e para a avaliação, mantenha a configuração padrão.

Não é necessário executar `npm install`, pois o projeto não utiliza Node.js. Também não é necessário instalar XAMPP, WAMP, MySQL ou MariaDB.

## 🗄️ Banco de dados

O projeto utiliza **SQLite**, integrado ao Python por meio do **SQLAlchemy**. O banco é um arquivo local e não exige a inicialização de um servidor separado.

O arquivo `data/voodoo_sim.db` acompanha a entrega e já está populado com **5 perfis de overclock e 13 registros de benchmarks simulados**, para que a avaliação possa começar com dados disponíveis.

### Tabelas

| Tabela | Conteúdo principal |
|---|---|
| `perfis_overclock` | Identificador, nome do perfil, Core Clock, Memory Clock, tensão modelada, temperatura ambiente, modo de refrigeração, classificação estimada de estabilidade, risco e data de criação. |
| `historico_benchmarks` | Identificador, data e hora, configuração usada, resolução, carga de trabalho, pontuação, FPS estimado, temperaturas, potência estimada, probabilidade de falha e status do teste. |

### Como o banco funciona

- Na inicialização, o SQLAlchemy cria as tabelas caso ainda não existam.
- Ao salvar um perfil, a aplicação grava a configuração na tabela `perfis_overclock`.
- Ao executar um benchmark, a aplicação registra os parâmetros e o resultado em `historico_benchmarks`, inclusive quando ocorre um crash simulado.
- A aba **Histórico** consulta os registros salvos e permite exportá-los em CSV.
- O arquivo `POPULAR_BANCO.bat` executa a rotina de dados de demonstração. Os exemplos são incluídos somente quando a respectiva tabela está vazia; os registros existentes não são substituídos.

**Não é necessário importar um arquivo SQL ou executar comandos MySQL.** Para preservar os dados da avaliação, mantenha o arquivo `data/voodoo_sim.db` junto com o projeto. Para fazer uma cópia de segurança, feche a aplicação e copie esse arquivo para outro local.

Para instruções adicionais de demonstração e avaliação, consulte [`GUIA_DE_AVALIACAO.md`](GUIA_DE_AVALIACAO.md).

## 📚 Referências

As referências abaixo foram utilizadas como material de consulta histórica e técnica para contextualizar a placa, sua arquitetura e relatos de overclock. Os resultados numéricos gerados pelo programa continuam sendo estimativas do modelo desenvolvido para este projeto.

- DOS DAYS. **3Dfx Voodoo Graphics**. Disponível em: <https://dosdays.co.uk/topics/Manufacturers/3dfx/3dfx_voodoo.php>. Acesso em: 27 nov. 2026.
- 3DFX INTERACTIVE. **SST-1 High Performance Graphics Engine for 3D Game Acceleration**. Revision 1.61. Disponível em: <https://www.bitsavers.org/components/3dfx/Voodoo1_SST-1_Spec_r1.61_199912.pdf>. Acesso em: 27 nov. 2026.
- HARDWARE.FR. **Overclocking — 3dfx Voodoo Graphics**. Disponível em: <https://www.hardware.fr/articles/188-1/overclocking-3dfx-voodoo-graphics.html>. Acesso em: 27 nov. 2026.
- 3DFX.EU. **Voodoo1**. Disponível em: <https://3dfx.eu/voodoo1>. Acesso em: 27 nov. 2026.
- STREAMLIT. **Documentation**. Disponível em: <https://docs.streamlit.io/>. Acesso em: 27 nov. 2026.
- SQLALCHEMY. **SQLAlchemy 2.0 Documentation**. Disponível em: <https://docs.sqlalchemy.org/en/20/>. Acesso em: 27 nov. 2026.
- PLOTLY. **Plotly Python Graphing Library**. Disponível em: <https://plotly.com/python/>. Acesso em: 27 nov. 2026.
- SQLITE. **SQLite Documentation**. Disponível em: <https://www.sqlite.org/docs.html>. Acesso em: 27 nov. 2026.

> As referências estão registradas neste README em formato textual com links. Um arquivo PDF separado em `referencias/referencias-abnt.pdf` não acompanha a versão atual do projeto.

## 🔗 Repositório

(https://github.com/Lucx55555/sst1-oc-lab)

## Estrutura do projeto

```text
voodoo_sst1_lab/
├── .github/
│   └── workflows/            Verificações automatizadas de qualidade
├── .vscode/                  Configuração para executar pelo VS Code (F5)
├── data/
│   └── voodoo_sim.db         Banco SQLite com dados de demonstração
├── scripts/
│   ├── preparar_ambiente.bat Preparação automática do ambiente Python
│   └── popular_banco.py      Inclusão dos dados iniciais de demonstração
├── tests/                    Testes automatizados do motor e do banco
├── voodoo_sim/
│   ├── __init__.py
│   ├── db.py                 Modelos e operações do banco de dados
│   ├── demo_data.py          Dados iniciais para avaliação
│   └── engine.py             Equações e execução dos benchmarks simulados
├── app.py                    Interface Streamlit e integração dos módulos
├── INICIAR.bat               Inicialização automática da aplicação
├── POPULAR_BANCO.bat         Inclusão dos dados de demonstração
├── requirements.txt          Dependências de execução
├── requirements-dev.txt      Dependências de desenvolvimento e testes
├── pyproject.toml             Configuração das ferramentas Python
├── Dockerfile                Configuração opcional para Docker
├── GUIA_DE_AVALIACAO.md      Roteiro de demonstração do sistema
├── LEIA_PRIMEIRO.txt         Instruções rápidas de abertura
└── README.md                 Documentação principal do projeto

```

## Testes automatizados

Os testes verificam aspectos do motor matemático, do comportamento térmico e da persistência dos perfis e benchmarks. Para executar os testes, instale também as dependências de desenvolvimento:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m pytest -q
```

## Observações finais

O banco, os perfis e os benchmarks demonstrativos existem para facilitar a avaliação e mostrar a persistência dos dados. Eles não representam medições coletadas em uma placa 3dfx Voodoo física. As equações e seus coeficientes foram adotados para fins didáticos, e suas hipóteses e limitações podem ser consultadas na aba **Metodologia** da aplicação.
