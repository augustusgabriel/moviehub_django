# MovieHub

[English](#english-version) - [Português](#versão-em-português)

## Versão em Português

Uma plataforma de filmes/séries inspirada na Netflix.

## 🎥 Demonstração

![Preview do projeto](./Gravação-de-tela.gif)

## 📚 Sumário

- [Sobre](#sobre-o-projeto)
- [Tecnologias](#tecnologias)
- [Instalação](#instalação)

## Sobre o Projeto

O **MovieHub** é uma plataforma de vídeos simples inspirada na Netflix, desenvolvida como projeto pessoal para praticar e aprimorar meus conhecimentos em **Django**.  

O objetivo principal foi construir um sistema completo de listagem e exibição de filmes, com funcionalidades como autenticação de usuários, organização de conteúdo por mais assistidos recentemente, histórico do usuário e uma interface limpa e intuitiva.

Durante o desenvolvimento, explorei conceitos fundamentais do desenvolvimento web, como:
- Configuração do ambiente de desenvolvimento com **Docker**;
- Uso de multi-stage build e Docker Compose;
- Conexão segura com o banco de dados via **variáveis de ambiente** no arquivo `settings.py`;
- Definição de rotas, views e templates para renderização dinâmica das páginas;
- Implementação de autenticação e controle de acesso de usuários.

Esse projeto foi uma oportunidade de colocar em prática o fluxo completo de desenvolvimento web com Python e Django, desde a estruturação do backend até o consumo dos dados no frontend.

## Tecnologias

- Django
- PostgreSQL
- Tailwind CSS
- Crispy Forms
- Docker

## Instalação

Para rodar o projeto localmente, siga os passos abaixo:

### Pré-requisitos

Certifique-se de que você tenha o [Docker](https://www.docker.com/) instalado em sua máquina.

### Passos

1. Clone o repositório:
   ```bash
   git clone https://github.com/augustusgabriel/moviehub_django.git
2. Navegue até a pasta do projeto:
   ```bash
   cd moviehub_django
2. Inicialize o banco e o servidor via docker compose:
   ```bash
   docker compose up --build
3. Acesse o projeto no navegador em:
   ```bash
   http://0.0.0.0:8000

## English Version

A Netflix-like movie/series platform

## 🎥 Demonstration

![Project preview](./Gravação-de-tela.gif)

## 📚 Summary

- [About](#about-the-project)
- [Technologies](#technologies)
- [Installing](#installing)

## About the Project

**MovieHub** is a personal project inspired by Netflix, designed to practice and strengthen my **Django** skills.

The platform allows users to browse, search, and view movies and series, with features including user authentication, most-viewed content sorting, viewing history, and a clean, intuitive interface.

During development, I focused on applying key web development concepts:
- Configuring the environment with **Docker**;
- Building multi-stage Docker images and orchestrating services with Docker Compose;
- Secure database connection via **environment variables** in the `settings.py` file;
- Creating routes, views, and templates for dynamic page rendering;
- Implementation of user authentication and access control.

This project provided hands-on experience with the full Django workflow, from backend architecture and database integration to frontend data consumption and presentation.

## Technologies

- Django
- PostgreSQL
- Tailwind CSS
- Crispy Forms
- Docker

## Installing

To run project locally, follow the steps bellow:

### Pre-requisites

Ensure [Docker](https://www.docker.com/) is installed on your computer.

### Steps

1. Clone repository:
   ```bash
   git clone https://github.com/augustusgabriel/moviehub_django.git
2. Navigate to the project folder:
   ```bash
   cd moviehub_django
2. Initialize the database and start the server via docker compose:
   ```bash
   docker compose up --build
3. Open your browser and access the project at:
   ```bash
   http://0.0.0.0:8000