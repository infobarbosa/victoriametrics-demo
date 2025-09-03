import requests
import random
import time
import os

# VictoriaMetrics endpoint can be configured via environment variables
VM_HOST = os.environ.get("VM_HOST", "localhost")
VM_PORT = os.environ.get("VM_PORT", "8428")
VM_ENDPOINT = f"http://{VM_HOST}:{VM_PORT}/write"

produtos = ["TV", "GELADEIRA", "TV", "HOMETHEATER", "COMPUTADOR", "MONITOR", "TABLET", "SOUNDBAR", "CELULAR", "NOTEBOOK"]
paises = ["BR", "US", "AU"]

print(f"Utilizando endpoint: {VM_ENDPOINT}")

while True:
    try:
        lines = []
        # Generate data for all countries in a single batch
        for pais in paises:
            produto = random.choice(produtos)
            quantidade = random.randint(1, 10)
            
            # VictoriaMetrics accepts InfluxDB line protocol.
            # Format: <measurement>,<tag_key>=<tag_value> <field_key>=<field_value>
            data_line = f"pedidos,produto=\"{produto}\",pais=\"{pais}\" quantidade={quantidade}"
            lines.append(data_line)

        # Send data in a single request
        response = requests.post(VM_ENDPOINT, data="\n".join(lines).encode('utf-8'))
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)
        
        print(f"Enviados {len(lines)} data points com sucesso.")

    except requests.exceptions.RequestException as e:
        print(f"Erro ao enviar dados para o VictoriaMetrics: {e}")
    except KeyboardInterrupt:
        print("\nScript interrompido pelo usuário.")
        break
        
    time.sleep(1)
