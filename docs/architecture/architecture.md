# Arquitetura da Plataforma

# 1. Objetivo

O **RetailX Data Platform** é uma plataforma moderna de dados desenvolvida para simular o ambiente de uma empresa de varejo online. O projeto tem como objetivo demonstrar a construção de uma arquitetura Lakehouse completa, desde a ingestão dos dados até sua disponibilização para consumo analítico.

A plataforma foi projetada seguindo boas práticas de Engenharia de Dados, utilizando processamento distribuído, arquitetura Medalhão, Data Quality, armazenamento em formato aberto e infraestrutura containerizada.

Além da implementação técnica, o projeto busca demonstrar decisões arquiteturais semelhantes às adotadas em ambientes corporativos.

---

# 2. Visão Geral

A RetailX é uma empresa fictícia de supermercado online inspirada no modelo de negócio da Instacart.

O sistema operacional da empresa registra diariamente milhares de pedidos realizados pelos clientes. Esses dados são armazenados inicialmente em um banco PostgreSQL simulando um sistema OLTP.

A plataforma de dados é responsável por extrair essas informações, processá-las utilizando Apache Spark, armazená-las em um Data Lake utilizando MinIO + Delta Lake e disponibilizar modelos analíticos através do dbt e consultas SQL utilizando Trino.

Todo o fluxo é orquestrado pelo Apache Airflow.

---

# 3. Stack Tecnológica

| Categoria | Tecnologia |
|------------|------------|
| Linguagem | Python |
| Orquestração | Apache Airflow |
| Processamento Distribuído | Apache Spark |
| Banco Transacional (OLTP) | PostgreSQL |
| Data Lake | MinIO (S3 Compatible) |
| Formato dos Dados | Parquet + Delta Lake |
| Modelagem Analítica | dbt |
| Engine SQL | Trino |
| Visualização | Power BI |
| Containerização | Docker Compose |
| Versionamento | Git + GitHub |

---

# 4. Arquitetura da Solução

A plataforma é composta por múltiplos serviços executados em containers Docker.

Cada componente possui uma responsabilidade específica dentro da arquitetura.

- PostgreSQL: Sistema transacional (OLTP)
- Apache Airflow: Orquestração dos pipelines
- Apache Spark: Processamento distribuído
- MinIO: Armazenamento do Data Lake
- Delta Lake: Camada de armazenamento ACID
- dbt: Construção da camada Gold
- Trino: Engine SQL para consulta dos dados
- Power BI: Consumo analítico

---

# 5. Fluxo dos Dados

O fluxo de dados da plataforma segue as etapas abaixo:

1. Os dados são armazenados no PostgreSQL simulando um sistema operacional.
2. O Apache Airflow executa os pipelines de ingestão.
3. O Apache Spark realiza a extração dos dados.
4. Os dados são gravados na camada Bronze em formato Delta Lake.
5. O Spark realiza as transformações para a camada Silver.
6. O dbt constrói os modelos analíticos da camada Gold.
7. O Trino disponibiliza consultas SQL sobre a camada Gold.
8. Os dashboards consomem os dados através do Power BI.

---

# 6. Arquitetura Medalhão

## Bronze

Objetivo:

Armazenar os dados exatamente como foram extraídos da origem.

Características:

- Dados brutos
- Sem regras de negócio
- Histórico completo
- Formato Delta Lake

---

## Silver

Objetivo:

Padronizar e limpar os dados.

Principais atividades:

- Padronização de tipos
- Remoção de duplicidades
- Tratamento de valores nulos
- Validação de qualidade
- Aplicação das regras de negócio

---

## Gold

Objetivo:

Disponibilizar dados prontos para consumo analítico.

Principais entregas:

- Modelo Dimensional
- Tabelas Fato
- Dimensões
- Indicadores de negócio
- KPIs

---

# 7. Componentes da Plataforma

## PostgreSQL

Responsável por simular o sistema transacional da empresa.

Contém as tabelas operacionais como:

- Orders
- Order Products
- Products
- Departments
- Aisles

---

## Apache Airflow

Responsável pela orquestração de todos os pipelines.

Principais funções:

- Ingestão
- Agendamento
- Monitoramento
- Reprocessamento
- Dependência entre tarefas

---

## Apache Spark

Responsável pelo processamento distribuído dos dados.

Principais funções:

- Extração
- Transformações
- Data Quality
- Escrita em Delta Lake

---

## MinIO

Responsável pelo armazenamento do Data Lake.

Estrutura prevista:

- Bronze
- Silver
- Gold

---

## dbt

Responsável pela construção dos modelos analíticos da camada Gold.

Principais atividades:

- Staging
- Intermediate
- Marts
- Documentação
- Testes

---

## Trino

Responsável pela disponibilização das consultas SQL.

Permite acesso através de:

- DBeaver
- Power BI
- Clientes JDBC

---

# 8. Organização do Repositório

```text
retailx-data-platform/

├── airflow/
├── spark/
├── postgres/
├── trino/
├── dbt/
├── dataquality/
├── docker/
├── datasets/
├── docs/
├── scripts/
├── tests/
├── docker-compose.yml
├── README.md
└── .env.example
```

Cada diretório possui uma responsabilidade específica visando facilitar a manutenção e evolução da plataforma.

---

# 9. Arquitetura Futura

O projeto foi concebido para permitir evolução incremental.

Entre as melhorias previstas estão:

- Framework próprio de Data Quality
- Monitoramento de pipelines
- Observabilidade
- CI/CD utilizando GitHub Actions
- Testes automatizados
- Catálogo de dados
- Geração automática de documentação
- Otimizações de performance

---

# 10. Roadmap

O desenvolvimento da plataforma será dividido em sprints.

- Sprint 0 — Planejamento
- Sprint 1 — Infraestrutura
- Sprint 2 — Modelagem da origem
- Sprint 3 — Ingestão Bronze
- Sprint 4 — Transformações Silver
- Sprint 5 — Modelagem Gold
- Sprint 6 — Trino
- Sprint 7 — Dashboards
- Sprint 8 — Data Quality
- Sprint 9 — Documentação Final

---