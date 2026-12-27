# Decisões

## Como resolvi e por quê

Escolhi desenvolver o sistema utilizando Python com Flask pelo VScode, pois já tinha mais familiaridade com a linguagem, o que facilitou o desenvolvimento, além disso, o Flask é um framework simples, que permite criar aplicações web.

Para armazenar e consultar os dados, utilizei o SQLite, que permite trabalhar com banco de dados sem precisar instalar um servidor separado. Optei por usar o arquivo .db disponibilizado em vez do arquivo CSV, pois trabalhar com SQL facilitou a consulta e a manipulação das informações dos funcionários.

Também separei as respostas da tabela de participações. Assim, o sistema consegue verificar se um funcionário já respondeu à pesquisa sem armazenar sua matrícula junto com as respostas.

Para a área do RH, criei uma tela de login e uma página de resultados, com visualização geral e filtro por setor.

## O que ficou de fora ou eu faria diferente

Uma coisa que eu mudaria seria a forma de identificar os funcionários. Atualmente, o sistema pede apenas a matrícula, mas acho que seria mais seguro pedir também uma senha ou outra informação para confirmar que realmente é o funcionário que está respondendo à pesquisa.

Também gostaria de ter trabalhado um pouco mais na aparência das telas de matrícula e login, porém, preferi manter as telas mais simples.

Outra coisa que pensei foi adicionar alguns gráficos na área do RH para facilitar a visualização dos resultados. Também acho que poderia melhorar a organização dessa parte, mas ainda não pensei em outra forma de apresentar as informações.

Por fim, também seria interessante melhorar a segurança do sistema, principalmente no acesso do RH, caso ele fosse utilizado pela empresa de verdade, pois só tem como acessar pelo usuario e senha fixos na implementação do código.

## Como usei a IA

Usei a IA para me ajudar durante o desenvolvimento do projeto, principalmente para tirar dúvidas sobre o código, entender algumas partes que eu ainda não conhecia e resolver erros que foram aparecendo.

Também usei a IA para me ajudar a colocar algumas ideias de melhorias nas telas e para a organização do sistema. Como ainda estou aprendendo, ela foi uma forma de me ajudar a entender o que estava fazendo.
