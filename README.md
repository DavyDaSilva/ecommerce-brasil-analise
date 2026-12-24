# 🛒 Análise do Crescimento do E-commerce Brasileiro (2016–2025)

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)
![matplotlib](https://img.shields.io/badge/matplotlib-11557C)
![Licença: MIT](https://img.shields.io/badge/Licen%C3%A7a-MIT-green.svg)
![Status](https://img.shields.io/badge/status-conclu%C3%ADdo-brightgreen)

Análise estatística do faturamento anual do comércio eletrônico no Brasil entre 2016 e 2025, com foco no comportamento do setor **antes, durante e depois do pico pandêmico** de 2020–2021. O projeto calcula taxas de crescimento, estatísticas descritivas e CAGR, e gera uma visualização comparativa.

![Gráfico do e-commerce brasileiro](grafico_ecommerce.png)

---

## 📌 Sumário

- [Pergunta de negócio](#-pergunta-de-negócio)
- [Fonte dos dados](#-fonte-dos-dados)
- [Estrutura do projeto](#-estrutura-do-projeto)
- [Como rodar](#-como-rodar)
- [Resultados principais](#-resultados-principais)
- [Limitações](#%EF%B8%8F-limitações)
- [Tecnologias](#%EF%B8%8F-tecnologias)
- [Licença](#-licença)

---

## ❓ Pergunta de negócio

> **O faturamento do e-commerce brasileiro continuou crescendo após o pico pandêmico de 2020–2021?**

Durante a pandemia, o comércio eletrônico teve uma expansão excepcional. A questão é saber se esse crescimento se sustentou depois da reabertura ou se o setor estagnou/recuou.

---

## 📊 Fonte dos dados

- **Instituição:** FecomercioSP — Federação do Comércio de Bens, Serviços e Turismo do Estado de São Paulo
- **Publicação:** *Radiografia do Comércio Eletrônico* — julho de 2026
- **Link:** [Ebook_radiografia_comercio_eletronico_V2.pdf](https://pesquisas.fecomercio.com.br/wp-content/uploads/2026/07/Ebook_radiografia_comercio_eletronico_V2.pdf)

| Ano  | Faturamento (R$ bilhões) |
|:----:|-------------------------:|
| 2016 | 55,9  |
| 2017 | 58,6  |
| 2018 | 66,2  |
| 2019 | 80,2  |
| 2020 | 145,9 |
| 2021 | 192,7 |
| 2022 | 209,9 |
| 2023 | 225,2 |
| 2024 | 247,3 |
| 2025 | 295,6 |

---

## 📁 Estrutura do projeto

```
ecommerce_projeto/
├── analise_ecommerce.py    # Script principal: leitura, estatísticas e gráficos
├── dados_ecommerce.csv     # Faturamento anual do e-commerce (R$ bilhões)
├── grafico_ecommerce.png   # Gráfico gerado pelo script
├── requirements.txt        # Dependências do projeto
└── README.md               # Documentação
```

---

## 🚀 Como rodar

**1. Clone o repositório**

```bash
git clone https://github.com/<seu-usuario>/<nome-do-repositorio>.git
cd <nome-do-repositorio>
```

**2. (Opcional) Crie um ambiente virtual**

```bash
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows
.venv\Scripts\activate
```

**3. Instale as dependências**

```bash
pip install -r requirements.txt
```

**4. Execute a análise**

```bash
python analise_ecommerce.py
```

O script imprime as estatísticas no terminal e salva o gráfico em `grafico_ecommerce.png`.

> 💡 Execute o comando a partir da pasta do projeto, pois o script lê `dados_ecommerce.csv` e salva o PNG no diretório atual.

---

## 📈 Resultados principais

Crescimento anual em relação ao ano anterior, agrupado por período (média das taxas anuais):

| Período | Anos | Crescimento médio anual |
|---|:---:|:---:|
| 🟦 Pré-pico | 2017–2019 | **~12,98%** |
| 🟥 Pico pandêmico | 2020–2021 | **~57,00%** |
| 🟩 Pós-pico | 2022–2025 | **~11,39%** |

Indicadores complementares (impressos pelo script):

- 📦 **Faturamento em 2025:** R$ 295,6 bilhões — mais de **5×** o valor de 2016 (R$ 55,9 bi)
- 📈 **Crescimento acumulado 2021–2025:** 53,40%
- 📐 **CAGR 2021–2025:** 11,29% ao ano
- 🚀 **Maior alta anual:** 2020, com +81,92%

### ✅ Conclusão

**Sim — o e-commerce brasileiro continuou crescendo após o pico pandêmico**, sem nenhum ano de queda. O ritmo, porém, **desacelerou** de ~57% ao ano (2020–2021) para ~11% ao ano (2022–2025), voltando a um patamar próximo ao pré-pandemia, só que sobre uma base de faturamento muito maior. Em 2025 houve reaceleração (+19,53%).

---

## ⚠️ Limitações

- **Valores nominais:** os números não estão ajustados pela inflação (ex.: IPCA). Parte do crescimento observado reflete aumento de preços, e não apenas expansão real do setor.
- **Série curta:** apenas 10 observações anuais, o que limita inferências estatísticas mais robustas.
- **Fonte única:** os dados vêm de uma só publicação; metodologias de outras fontes podem gerar valores diferentes.

---

## 🛠️ Tecnologias

- [Python](https://www.python.org/) — linguagem principal
- [pandas](https://pandas.pydata.org/) — manipulação dos dados e cálculo das taxas
- [matplotlib](https://matplotlib.org/) — visualização dos gráficos

---

## 📄 Licença

Este projeto está sob a licença **MIT**. Você pode usar, copiar, modificar e distribuir o código livremente, desde que mantenha o aviso de copyright. Veja o arquivo `LICENSE` para mais detalhes.

Os dados pertencem à FecomercioSP e foram utilizados apenas para fins educacionais e de portfólio.
