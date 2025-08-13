# Zabbix SLA & Serviços Builder

Script Python para criar SLAs, SLOs e árvore de serviços de negócio no Zabbix 7.0 via API.

## 🚀 Pré-requisitos

- Python 3.8+
- Token de autenticação Zabbix
- API habilitada no Zabbix


## ⚙️ Instalação

```bash
git clone https://github.com/seuusuario/zabbix_sla_creator.git
cd zabbix_sla_creator
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
