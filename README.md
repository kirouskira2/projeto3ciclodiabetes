# 1. Entrar na pasta do projeto
cd Diabetes

# 2. Ativar o ambiente virtual
.\.venv\Scripts\Activate

# 3. Instalar dependências (usando python -m pip para evitar o erro)
python -m pip install -r requirements.txt
# 4. Treinar o modelo (Garantir que o arquivo .pkl existe)
python scripts/train_and_save_model.py
# 5. Rodar o Backend (API)
 python app_backend/api.py
 # 6. Rodar o Frontend (Em um NOVO terminal) precisa um segundo terminal
 cd Diabetes
.\.venv\Scripts\Activate
streamlit run app_frontend/streamlit_app.py
