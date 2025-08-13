import os
import json
import requests
import time
from dotenv import load_dotenv

load_dotenv()

ZABBIX_URL = os.getenv("ZBX_URL")
ZBX_TOKEN = os.getenv("ZBX_TOKEN")

if not ZABBIX_URL or not ZBX_TOKEN:
    raise Exception("ZBX_URL ou ZBX_TOKEN não definido no .env")

HEADERS = {
    'Content-Type': 'application/json',
    'Authorization': f'Bearer {ZBX_TOKEN}'
}

def call_api(method, params):
    payload = {
        "jsonrpc": "2.0",
        "method": method,
        "params": params,
        "id": int(time.time())
    }
    response = requests.post(ZABBIX_URL, headers=HEADERS, data=json.dumps(payload))
    response.raise_for_status()
    result = response.json()
    if 'error' in result:
        raise Exception(f"Erro ao chamar API: {result['error']}")
    return result['result']

def create_service(name, parent_id=None):
    params = {
        "name": name,
        "status": 0
    }
    if parent_id:
        params["parentid"] = parent_id
    result = call_api("service.create", params)
    print(f"[OK] Serviço criado: {name} (ID: {result['serviceids'][0]})")
    return result['serviceids'][0]

def create_sla(name, slo, serviceid):
    timestamp_now = int(time.time())
    sla = {
        "name": name,
        "slo": slo,
        "period": "1",
        "timezone": "America/Sao_Paulo",
        "description": f"SLA para o serviço {name}",
        "effective_date": timestamp_now,
        "status": 1,
        "schedule": [
            {
                "period_from": 0,
                "period_to": 601200
            }
        ],
        "service_tags": [],
        "excluded_downtimes": [],
        "serviceids": [serviceid]
    }
    result = call_api("sla.create", [sla])
    print(f"[OK] SLA criado: {name} (ID: {result['slaids'][0]})")
    return result['slaids'][0]

# Serviços e SLAs
servicos = [
    ("SLA-01-DB-Sistemas de Banco de Dados", "99.7"),
    ("SLA-02-OS-Sistemas Operacionais", "99.7"),
    ("SLA-03-NET-Infraestrutura de Redes", "99.7"),
    ("SLA-04-BCK-Backup e Recuperação", "99.7"),
    ("SLA-05-TEL-Telefonia e Comunicação", "99.7"),
    ("SLA-06-VIRT-Virtualização", "99.7"),
    ("SLA-07-APP-Aplicações Web", "99.7"),
    ("SLA-08-SEC-Segurança da Informação", "99.7"),
    ("SLA-09-STRG-Storage", "99.7"),
    ("SLA-10-MSG-Mensageria", "99.7"),
    ("SLA-11-DEV-DevOps e Automação", "99.7"),
    ("SLA-12-Monitoramento & Observabilidade", "99.7")
]

print("[INFO] Criando serviço raiz: Serviços de TI")
raiz_id = create_service("Serviços de TI")

for nome, slo in servicos:
    srv_id = create_service(nome, raiz_id)
    create_sla(nome, slo, srv_id)

print("\n✅ Todos os serviços e SLAs foram criados com sucesso.")
