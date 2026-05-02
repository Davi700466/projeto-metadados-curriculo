# 📄 Editor de Metadados para Currículo

Ferramenta em Python para editar os metadados de currículos `.docx` e aumentar as chances de passar pelos filtros ATS (Applicant Tracking Systems).

## 🤔 O que são metadados e por que importam?

Quando você envia um currículo para uma empresa grande, ele raramente é lido por um humano primeiro. Um sistema chamado **ATS** filtra os currículos automaticamente — e ele lê não só o conteúdo, mas também os **metadados** do arquivo: título, palavras-chave e descrição.

Ajustando esses metadados com as palavras certas da vaga, você aumenta suas chances de passar pelo filtro e chegar até um recrutador de verdade.

## ✨ Funcionalidades

- Interface gráfica simples — sem precisar do terminal
- Seleciona o arquivo `.docx` pelo explorador de arquivos
- Edita título, autor, palavras-chave e descrição
- Disponível também como `.exe` — sem precisar ter Python instalado

## 🛠️ Tecnologias

- Python 3.10+
- tkinter — interface gráfica
- zipfile — manipulação do .docx
- PyInstaller — geração do .exe

> Nenhuma biblioteca externa necessária para rodar o script!

## ⚙️ Como usar

### Opção 1 — Script no terminal

1. Clone o repositório:
git clone https://github.com/seu-usuario/editor-metadados-curriculo

2. Rode o script:
python editar_metadados.py

3. Preencha as informações solicitadas.

### Opção 2 — Interface gráfica

1. Clone o repositório
2. Rode:
python interface.py

### Opção 3 — Executável .exe

1. Instale o PyInstaller:
pip install pyinstaller

2. Gere o .exe:
pyinstaller --onefile --windowed --name "EditorMetadados" interface.py

3. O executável estará na pasta `dist/`

## 📋 Metadados editados

| Campo | Descrição |
|-------|-----------|
| DC:title | Nome exato da vaga |
| DC:creator | Seu nome completo |
| CP:keywords | Palavras-chave da vaga |
| CP:description | Resumo da sua experiência |
| CP:category | Currículo (automático) |

## ⚠️ Atenção

O arquivo original é substituído após a edição. Guarde uma cópia do seu currículo antes de usar!

## Autor

Davi Angelo — [LinkedIn](https://linkedin.com/in/davi-angelo-818884372) · [GitHub](https://github.com/Davi700466)