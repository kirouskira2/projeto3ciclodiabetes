 Predição de Diabetes

Sistema simples para prever risco de diabetes usando Machine Learning.
O projeto é dividido em **Backend** (API Flask) e **Frontend** (Streamlit).

## Como rodar

### 1. Configuração (Primeira vez)
Abra o terminal na pasta `Diabetes` e execute:

```powershell
# Ativar ambiente virtual
.\.venv\Scripts\Activate

# Instalar bibliotecas
python -m pip install -r requirements.txt

# Gerar o modelo de IA
python scripts/train_and_save_model.py
```

### 2. Executar
Você vai precisar de **dois terminais** abertos ao mesmo tempo.

**Terminal 1: API (Backend)**
```powershell
.\.venv\Scripts\Activate
python app_backend/api.py
```
*Deixe rodando. Vai aparecer: `Running on http://127.0.0.1:5000`*

**Terminal 2: Interface (Frontend)**
```powershell
.\.venv\Scripts\Activate
streamlit run app_frontend/streamlit_app.py
```
*Isso vai abrir o navegador automaticamente.*
