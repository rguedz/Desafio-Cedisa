# Como rodar

## O que é

Sistema de pesquisa de clima organizacional desenvolvido em Python com Flask e SQLite. Os funcionários podem responder ao questionário de forma anônima, e o RH pode acessar os resultados por meio de uma área restrita.

## Como rodar (4 passos)

1. Ter o Python instalado e instalar o Flask com o comando "pip install flask".
2. No terminal, dentro da pasta principal do projeto, executar "python -m flask --app aplicativo run --debug".
3. Abrir o navegador e acessar http://127.0.0.1:5000/.
4. Use o usuario “rh” e a senha “cedisa2026” ara acessar a área do RH.

## O que esperar ver

Ao acessar o endereço, será exibida a tela de verificação da matrícula do funcionário. Após a validação, o funcionário poderá responder à pesquisa. O RH poderá acessar a área de resultados pela tela de login.

## Onde está o arquivo de dados a ser inspecionado

O banco de dados utilizado pelo sistema está em desafio-cds-2026-main/empresa.db.
