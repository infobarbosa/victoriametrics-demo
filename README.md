# Armazenamento de Séries Temporais com VictoriaMetrics

**Author:** Prof. Barbosa<br>
**Contact:** infobarbosa@gmail.com<br>
**Github:** [infobarbosa](https://github.com/infobarbosa)

O objetivo deste laboratório é oferecer ao aluno um ambiente de familiarização com o modelo de armazenamento de séries temporais utilizando **VictoriaMetrics**.

## Introdução a Bancos de Dados de Séries Temporais

Bancos de dados de séries temporais (Time Series Databases - TSDB) são sistemas otimizados para armazenar e consultar dados que são medidos, monitorados e agregados ao longo do tempo. Esses dados, conhecidos como séries temporais, são simplesmente sequências de pontos de dados indexados em ordem cronológica.

Exemplos comuns incluem:
- Métricas de monitoramento de sistemas (CPU, memória, uso de disco).
- Dados de sensores de Internet das Coisas (IoT).
- Métricas de aplicações e negócios (vendas por minuto, logins de usuários).
- Dados do mercado financeiro (preços de ações).

A principal característica de um TSDB é sua capacidade de lidar com a ingestão de um volume massivo de dados e realizar consultas complexas sobre esses dados de forma extremamente eficiente.

## VictoriaMetrics

[VictoriaMetrics](https://victoriametrics.com/) é um banco de dados de série temporal de código aberto, rápido, econômico e escalável. Ele foi projetado para coletar, armazenar e processar métricas em tempo real.

**Principais características:**
- **Alto Desempenho:** Otimizado para baixa latência de consulta e alta taxa de ingestão de dados.
- **Eficiência de Recursos:** Utiliza menos CPU, RAM e espaço em disco em comparação com muitas alternativas.
- **Compatibilidade:** Suporta o modelo de dados do Prometheus e vários protocolos de ingestão, incluindo InfluxDB, OpenTSDB e Graphite.
- **MetricsQL:** Possui uma linguagem de consulta poderosa e retrocompatível com PromQL.

---

# Laboratório

## Ambiente
Este laboratório deve ser executado em um sistema operacional Linux. Caso você não tenha um à sua disposição, recomendamos o uso do **AWS Cloud9**. Siga as instruções de configuração disponíveis em: `https://github.com/infobarbosa/data-engineering-cloud9`.

## Setup
Para começar, faça o clone deste repositório:
```bash
git clone https://github.com/infobarbosa/victoriametrics-timeseries-demo.git
```

No terminal, navegue para o diretório do repositório:
```bash
cd victoriametrics-timeseries-demo
```

### Docker
Por simplicidade, vamos utilizar o VictoriaMetrics e o Grafana em containers baseados em *Docker*. Na raiz do projeto, há um arquivo `docker-compose.yml` que contém os parâmetros de inicialização dos serviços.

Inicie os containers em modo detached (background):
```bash
docker compose up -d
```

Para verificar se os serviços estão rodando corretamente, você pode verificar os logs:
```bash
# Verificar logs do VictoriaMetrics
docker compose logs -f victoriametrics-demo

# Verificar logs do Grafana
docker compose logs -f grafana-demo
```
> Para sair do comando de logs, digite `Control+C`.

## Gerando Dados de Exemplo
Para simular um cenário real, vamos gerar dados de pedidos de um e-commerce e enviá-los ao VictoriaMetrics. Para isso, utilizaremos o script `pedidos.py` que se encontra na raiz do projeto.

O script envia métricas no formato InfluxDB Line Protocol, que é um dos formatos aceitos pelo VictoriaMetrics.

**Formato da Métrica:**
`pedidos,produto="<nome_produto>",pais="<sigla_pais>" quantidade=<valor_quantidade>`

1.  **Crie um ambiente virtual e instale as dependências:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    pip install requests
    ```

2.  **Execute o script:**
    ```bash
    python pedidos.py
    ```
    Você deverá ver uma saída indicando que os dados estão sendo enviados ao VictoriaMetrics. Deixe este terminal executando para continuar gerando dados.

## Explorando os Dados com a VMUI

VictoriaMetrics inclui uma interface de usuário web chamada **VMUI** para explorar e visualizar dados.

1.  Abra seu navegador e acesse `http://localhost:8428/vmui/`.
2.  No campo de consulta, você pode começar a explorar as métricas que estão sendo ingeridas.
3.  Digite `pedidos` e pressione "Execute". Você verá os dados brutos da série temporal.

**Exemplos de Consultas (MetricsQL):**

- **Total de pedidos por produto:**
  ```
  sum(pedidos) by (produto)
  ```

- **Taxa de pedidos por segundo, agrupada por país:**
  ```
  rate(pedidos[5m]) by (pais)
  ```

## Integração com Grafana

Grafana é uma poderosa ferramenta de visualização e monitoramento. Vamos configurá-la para exibir os dados do VictoriaMetrics.

1.  **Acesse o Grafana:**
    - Abra seu navegador e acesse `http://localhost:3000`.
    - Use o usuário `admin` e a senha `admin` para fazer login.

2.  **Adicione o VictoriaMetrics como Data Source:**
    - No menu lateral esquerdo, vá em `Connections` -> `Data sources`.
    - Clique em `Add new data source`.
    - Pesquise por `Prometheus` e selecione-o.
    - Em `Connection`, no campo `URL`, insira `http://victoriametrics-demo:8428`.
    - Clique em `Save & test`. Você deve ver uma mensagem de sucesso.

3.  **Crie um Dashboard:**
    - No menu lateral, clique no ícone `+` e selecione `New Dashboard`.
    - Clique em `Add visualization`.
    - Selecione o Data Source `Prometheus` que você acabou de configurar.
    - No campo `Metric`, insira uma consulta como `sum(pedidos) by (produto)`.
    - No painel à direita, em `Panel options`, dê um título ao seu gráfico (ex: "Vendas por Produto").
    - Clique em `Apply` no canto superior direito para salvar o painel.
    - Salve o dashboard clicando no ícone de disquete no topo da página.

## Interagindo com o Armazenamento (O Coração do Laboratório)

Esta seção explora como o VictoriaMetrics armazena fisicamente os dados, o que é fundamental para entender sua eficiência.

1.  **Acesse o container do VictoriaMetrics:**
    ```bash
    docker exec -it victoriametrics-demo /bin/sh
    ```

2.  **Navegue até o diretório de dados:**
    O VictoriaMetrics armazena seus dados no caminho especificado pela flag `--storageDataPath`. Em nosso `docker-compose.yml`, este caminho é `/victoria-metrics-data`.
    ```sh
    cd /victoria-metrics-data
    ls -l
    ```
    Você verá uma estrutura de diretórios como esta:
    ```
    /victoria-metrics-data # ls -l
    total 20
    drwxr-xr-x    2 root     root          4096 Sep 02 15:30 data
    -rw-r--r--    1 root     root             0 Sep 02 15:30 flaketracker.lock
    -rw-r--r--    1 root     root            16 Sep 02 15:30 retention.txt
    drwxr-xr-x    2 root     root          4096 Sep 02 15:30 snapshots
    ```

3.  **Explore a estrutura de armazenamento:**
    Os dados das séries temporais são armazenados no subdiretório `data`.
    ```sh
    cd data
    ls -l
    ```
    A estrutura interna é complexa e otimizada para escrita e leitura rápidas. Você verá diretórios que representam os dados particionados. A exploração desses diretórios e arquivos (`index.bin`, `timestamps.bin`, `values.bin`, etc.) revela a arquitetura de armazenamento do VictoriaMetrics, que se assemelha a uma estrutura de log-structured merge-tree (LSM Tree).

    **O objetivo aqui não é decodificar os arquivos binários**, mas sim constatar como um TSDB organiza os dados no disco de forma diferente de um banco de dados relacional tradicional. Essa estrutura é a chave para sua alta performance em ingestão e consulta de dados temporais.

4.  **Saia do container:**
    ```sh
    exit
    ```

## Parabéns!

Você concluiu o laboratório de Armazenamento de Séries Temporais com VictoriaMetrics! Agora você tem uma compreensão prática de como configurar, ingerir dados, consultar e visualizar métricas com VictoriaMetrics e Grafana, além de ter uma visão de sua estrutura de armazenamento interno.

Continue explorando as funcionalidades do VictoriaMetrics para aprimorar ainda mais seus conhecimentos.

**Prof. Barbosa**
