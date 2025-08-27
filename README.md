# 🏨 Projeto de Hospedagem — ETL + Banco de Dados + Power BI

Este é um **projeto pessoal de portfólio**, desenvolvido para demonstrar a criação de uma solução ponta a ponta de **engenharia e análise de dados**.  
O foco foi estruturar um fluxo completo: **da geração e ingestão de dados até a modelagem e visualização em dashboards interativos**.

---

## 🎯 Objetivo do Projeto

O projeto simula o cenário de uma rede de hospedagens, com o objetivo de:

- Centralizar dados de clientes, apartamentos e hospedagens em um banco relacional.
- Criar um processo automatizado de geração e carga de dados.
- Modelar e transformar os dados para análise eficiente.
- Construir dashboards em Power BI que ofereçam insights sobre **receita, ocupação e comportamento de clientes**.

---

## 🔑 O que foi feito

### 1. Banco de Dados

- Criação de um banco relacional no **PostgreSQL**.
- Estruturação de tabelas para clientes, apartamentos e hospedagens.
- Configuração de chaves primárias e relacionamentos.

---

### 2. ETL e Geração de Dados

- Construção de um **pipeline em Python** para popular automaticamente as tabelas.
- Uso de bibliotecas para geração de dados fictícios realistas (nomes, e-mails, datas, valores de hospedagem).
- Inserção de dados históricos para permitir análises temporais.

---

### 3. Integração com Power BI

- Conexão ao banco de dados via **ODBC Driver**.
- Importação dos dados tratados para modelagem no Power BI.
- Criação de **colunas calculadas** e **medidas DAX** (ex.: número de diárias, receita total, taxa de ocupação).

---

### 4. Modelagem e Relacionamentos

- Relacionamento **1:N** entre clientes → hospedagens e apartamentos → hospedagens.
- Normalização para evitar redundâncias.
- Cálculo de métricas de negócio: faturamento, ticket médio, tempo médio de estadia.

---

### 5. Dashboards Criados

- **Visão Comercial:** receita por período, por apartamento e por data de hospedagem.
- **Visão Operacional:** taxa de ocupação, ticket médio, receita acumulada, top clientes.

---

## 🛠️ Tecnologias Utilizadas

- **PostgreSQL** (armazenamento e modelagem de dados)
- **Python** (ETL e geração de dados)
- **Power BI** (visualização, DAX e storytelling de dados)
- **ODBC Driver** (integração Power BI ↔ PostgreSQL)

---

## 📊 Principais Benefícios da Solução

- Processo **automatizado** de geração e ingestão de dados.
- Base de dados **estruturada e escalável**.
- Dashboards com **insights estratégicos** para gestão de hospedagens.
- Simulação de um fluxo real de **engenharia e análise de dados ponta a ponta**.

---

## 🚀 Próximos Passos

- Publicar os dashboards no **Power BI Service**.
- Criar pipelines de atualização automática.
- Ampliar a base de dados para incluir métricas de marketing e financeiro.

---
