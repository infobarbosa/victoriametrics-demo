# Tutorial VictoriaMetrics

## Objetivo
Esse prompt tem por objetivo criar um tutorial completo de aprendizado do banco de dados VictoriaMetrics.<br>
O público alvo são alunos de pós-graduação em engenharia de dados.<br>

---

## Introdução
- Inclua uma sessão introdutória no laboratório. Conceitos gerais de bancos de dados de séries temporais devem ser abordados.

---

## Ambiente de laboratório
- Inclua uma sessão indicando ao aluno que o laboratório deve ser executado em ambiente Linux. Caso o aluno não tenha acesso, deve utilizar o AWS Cloud9. O roteiro para setup do Cloud9 está disponível em `https://github.com/infobarbosa/data-engineering-cloud9`.

---

## Repositório de exemplo
- Vamos utilizar o repositório a seguir como exemplo: https://github.com/infobarbosa/influxdb-docker-demo.
- Analise cuidadosamente o roteiro de exemplo disponível `README-influxdb.md` caso não consiga acessar o link acima.
- Crie um roteiro aderente aos passos utilizados no repositório de exemplo.
- Seja cuidadoso com os passos.
- Atenção! Não deixe resíduos de instruções relacionadas a influxdb.

---

## Docker Compose
- Seja cuidadoso quanto à versão do docker compose. Utilize a versão mais recente.

---

## Geração de dados de exemplo
  Elabore um script `pedidos.py` com uma lógica de geração de dados de exemplo semelhante ao shellscript a seguir. Ele será utilizado no laboratório pelos alunos.

    ```sh
    #!/usr/bin/env bash
    produtos=("TV" "GELADEIRA" "TV" "HOMETHEATER" "COMPUTADOR" "MONITOR" "TABLET" "SOUNDBAR" "CELULAR" "NOTEBOOK")
    INFLUXDB_ENDPOINT="${INFLUXDB_URL}/api/v2/write?org=infobarbosa&bucket=ecommerce&precision=ns"

    echo "utilizando endpoint: ${INFLUXDB_ENDPOINT}"
    while(true)
    do
        curl --request POST \
            ${INFLUXDB_ENDPOINT} \
            --header "Authorization: Token 3y1c3NnlmA1kA061YlROSO0gE5a1ppH_1Ig5HSMCsCX3VKF6zkrBwAtC-Hr6c_TTU8B9kwYOPphDq6hwyw5tLw==" \
            --header "Content-Type: text/plain; charset=utf-8" \
            --header "Accept: application/json" \
            --data-binary "pedidos,produto=${produtos[${RANDOM:0:1}]},pais=BR quantidade=``${RANDOM:0:1}`` `date +%s%N`"


        curl --request POST \
            ${INFLUXDB_ENDPOINT} \
            --header "Authorization: Token 3y1c3NnlmA1kA061YlROSO0gE5a1ppH_1Ig5HSMCsCX3VKF6zkrBwAtC-Hr6c_TTU8B9kwYOPphDq6hwyw5tLw==" \
            --header "Content-Type: text/plain; charset=utf-8" \
            --header "Accept: application/json" \
            --data-binary "pedidos,produto=${produtos[${RANDOM:0:1}]},pais=US quantidade=``${RANDOM:0:1}`` `date +%s%N`"

        curl --request POST \
            ${INFLUXDB_ENDPOINT} \
            --header "Authorization: Token 3y1c3NnlmA1kA061YlROSO0gE5a1ppH_1Ig5HSMCsCX3VKF6zkrBwAtC-Hr6c_TTU8B9kwYOPphDq6hwyw5tLw==" \
            --header "Content-Type: text/plain; charset=utf-8" \
            --header "Accept: application/json" \
            --data-binary "pedidos,produto=${produtos[${RANDOM:0:1}]},pais=AU quantidade=``${RANDOM:0:1}`` `date +%s%N`"

        sleep 0.05
    done

    ```

---

## Grafana
- Inclua uma sessão de integração com Grafana

---

## Armazenamento
- O principal experimento desse laboratório deve ser a interação do aluno com o armazenamento do VictoriaMetrics.
- O aluno deve ser capaz de interagir via terminal (linha de comando) com os arquivos de dados do VictoriaMetrics e constatar o armazenamento timeseries.

