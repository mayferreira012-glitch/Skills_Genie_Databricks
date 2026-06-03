# Skills_Genie_Databricks

Skill para o Databricks Genie capaz de consultar e calcular custos de Jobs e Runs utilizando perguntas em linguagem natural.

## Problema Resolvido

Equipes de dados e plataforma frequentemente precisam consultar o custo de Jobs e Runs específicos para análises operacionais, otimização de recursos e controle financeiro.
Embora essas informações estejam disponíveis nas tabelas de billing do Databricks, o processo normalmente exige conhecimento técnico sobre as tabelas de sistema e consultas SQL.
Este projeto simplifica esse processo ao disponibilizar uma Skill para o Databricks Genie que permite consultar custos diretamente por meio de linguagem natural.

## Objetivo

Permitir que usuários consultem o consumo e o custo de Jobs e Runs sem precisar acessar diretamente as tabelas de billing do Databricks.
A solução utiliza notebooks em Python/Spark para realizar os cálculos e uma Skill configurada no Genie para interpretar as solicitações dos usuários e retornar as informações de forma amigável.

## Funcionalidades

* Consulta de custos por `job_id`
* Consulta de custos por `run_id`
* Retorno do consumo em DBUs
* Retorno do custo em USD
* Integração com Databricks Genie
* Consultas em linguagem natural
* Utilização das tabelas oficiais de billing do Databricks

## Arquitetura da Solução

```text
Usuário
   │
   ▼
Databricks Genie
   │
   ▼
Skill
   │
   ├── Job Cost Calculator
   │
   └── Job Run Cost Calculator
           │
           ▼
System Billing Tables
    ├── system.billing.usage
    └── system.billing.list_prices
```

## Componentes

### Job Cost Calculator

Notebook responsável por calcular o custo consolidado de um Job.

**Entrada**

* `job_id`

**Saída**

* Job ID
* SKU
* Cloud Provider
* Total de DBUs consumidas
* Custo total em USD

### Job Run Cost Calculator

Notebook responsável por calcular o custo de uma execução específica.

**Entrada**

* `run_id`

**Saída**

* Job ID
* Run ID
* Data de utilização
* SKU
* Cloud Provider
* Total de DBUs consumidas
* Custo total em USD

## Como Funciona

1. O usuário realiza uma pergunta em linguagem natural no Genie.
2. A Skill identifica se a consulta é referente a um Job ou a uma Run.
3. O notebook correspondente é executado.
4. Os dados são consultados nas tabelas de billing do Databricks.
5. O resultado é retornado ao usuário contendo consumo e custo.

## Exemplos de Perguntas

```text
Qual foi o custo do Job 123456?

Quantas DBUs foram consumidas pela Run 123456?

Qual o custo total desta execução?
```

## Tabelas Utilizadas

| Tabela                       | Descrição                               |
| ---------------------------- | --------------------------------------- |
| `system.billing.usage`       | Informações de consumo e utilização     |
| `system.billing.list_prices` | Informações de preços e valores por SKU |

## Pré-requisitos

* Databricks Genie habilitado
* Permissão de acesso às tabelas de billing
* Permissão para consultar:
  * `system.billing.usage`
  * `system.billing.list_prices`
* Dados de billing disponíveis no workspace

> **Observação:** Os dados de billing podem apresentar atraso de até 24 horas após a execução dos Jobs.

## Tecnologias Utilizadas

* Databricks
* Databricks Genie
* Python
* Apache Spark
