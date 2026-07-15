# Pro-Filer 🔍

O **Pro-Filer** é uma ferramenta de linha de comando (CLI) desenvolvida em Python para analisar e gerar relatórios sobre arquivos e diretórios. O objetivo principal deste projeto foi corrigir bugs em funções utilitárias e desenvolver uma suíte de testes unitários robusta utilizando **Pytest**, garantindo que as implementações se comportem exatamente como esperado sob cenários diversos.

## 🚀 O que aprendi e apliquei neste projeto

* **Depuração de código (Debugging):** Correção de lógica interna de funções que lidam com análise de profundidade de diretórios e buscas textuais.
* **Manipulação de datas e objetos nativos:** Manipulação do módulo `datetime`, aplicação de limites lógicos com `datetime.max`, ordenação cronológica e formatação de strings de data no padrão `YYYY-MM-DD`.
* **Testes Unitários com Pytest:**
  * Escrita de testes para avaliar comportamento e integridade de funções de sistema de arquivos.
  * Captura e validação de saídas no terminal utilizando a fixture `capsys`.
  * Criação de diretórios e arquivos reais temporários em testes utilizando a fixture `tmp_path`.
  * Validação de fluxos de exceção (tratamento de erros como `ValueError` e `FileNotFoundError`).

---

## 🛠️ Requisitos e Funcionalidades Desenvolvidas

### 1. Correção de Bugs (Beta Actions)
* **`show_deepest_file`:** Localiza de forma recursiva o arquivo com o caminho de diretórios mais aninhado dentro de um contexto. Caso não existam arquivos, retorna `No files found`.
* **`find_file_by_name`:** Busca arquivos com base em um termo de busca ignorando as pastas intermediárias. Suporta busca sensível a maiúsculas e minúsculas (`case_sensitive`).

### 2. Criação de Testes (Main Actions)
* **`show_preview`:** Exibe uma prévia rápida contendo a contagem total de arquivos/diretórios e limita a exibição visual a, no máximo, os 5 primeiros itens de cada lista.
* **`show_details`:** Exibe metadados de um arquivo específico (Nome, tamanho em bytes, tipo, extensão e data da última modificação no padrão `YYYY-MM-DD`). Os testes cobrem a validação de formato e o caso de o arquivo não existir.
* **`show_disk_usage`:** Exibe o espaço em bytes ocupado por cada arquivo e sua respectiva porcentagem em relação ao total. Os testes usam `tmp_path` para criar arquivos temporários com tamanhos controlados e validar a ordenação decrescente de tamanho.
* **`find_duplicate_files`:** Identifica pares de arquivos duplicados comparando seu conteúdo binário. Os testes validam que a função levanta `ValueError` se algum arquivo listado não existir fisicamente no disco.

---

## 📦 Como Executar o Projeto

### Pré-requisitos
* Python 3.10 ou superior

### Instalação

1. Clone o repositório e entre nele:
```bash
cd pro-filer
```
2. Crie e ativa o seu ambiente virtual:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. Instale as dependências:
```bash
pip install -r dev-requirements.txt
```

4. Como executar os testes:
```bash
pytest
```
