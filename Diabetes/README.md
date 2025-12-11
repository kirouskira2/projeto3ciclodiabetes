# Predição de Diabetes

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

### 2. Executar# Roteiro de Apresentação - Predição de Diabetes

**Tempo estimado:** 5 a 7 minutos.
**Objetivo:** Mostrar uma aplicação completa (Fullstack + IA) funcionando.

---

## 🙋‍♂️ Integrante 1: Introdução e Visão Geral
**Foco:** O problema e a arquitetura.

*   **Abertura:** "Bom dia/Boa noite. Nosso grupo desenvolveu uma aplicação completa para predição de risco de diabetes."
*   **O Problema:** "Utilizamos o dataset clássico *Pima Indians Diabetes* para treinar um modelo capaz de identificar padrões clínicos."
*   **A Solução:** "Não ficamos apenas no modelo. Criamos uma aplicação real dividida em três camadas:"
    1.  **Modelo de IA:** Treinado com Scikit-Learn.
    2.  **Backend:** Uma API em Flask que serve o modelo.
    3.  **Frontend:** Uma interface amigável em Streamlit.
*   **Conclusão da fala:** "Essa separação permite que o sistema seja escalável e organizado. Agora o [Integrante 2] vai explicar como a IA aprendeu."

---

## 👩‍💻 Integrante 2: O Modelo de IA (Data Science)
**Foco:** Arquivo `scripts/train_and_save_model.py`.

*   **Limpeza de Dados:** "Antes de treinar, fizemos o tratamento dos dados. Convertemos colunas para numérico e removemos dados incompletos (NaN), pois sujeira nos dados diminui a precisão."
*   **O Algoritmo:** "Escolhemos o **Random Forest** (Floresta Aleatória). É um algoritmo de 'Ensemble', ou seja, ele cria várias árvores de decisão e combina os resultados."
*   **Por que Random Forest?** "Ele é mais robusto que uma única árvore de decisão e evita o *overfitting* (quando o modelo vicia nos dados de treino)."
*   **Persistência:** "Ao final do treino, salvamos o modelo num arquivo `.pkl` usando a biblioteca `joblib`, para não precisar treinar toda vez que usar."

---

## 👨‍💻 Integrante 3: Backend e API
**Foco:** Arquivo `app_backend/api.py`.

*   **A Ponte:** "Para disponibilizar esse modelo para o mundo, criamos uma API REST usando **Flask**."
*   **O Endpoint:** "Temos uma rota chamada `/predict`. Ela recebe os dados do paciente em formato JSON (como glicose, insulina, idade)."
*   **O Processamento:** "O backend carrega o arquivo `.pkl` que o [Integrante 2] mencionou, organiza os dados na ordem correta que o modelo espera e devolve a previsão: 0 (Sem risco) ou 1 (Com risco)."
*   **Destaque:** "Isso garante segurança. O usuário final nunca toca no modelo diretamente, apenas na API."

---

## 🙋‍♀️ Integrante 4: Frontend e UX (Experiência do Usuário)
**Foco:** Arquivo `app_frontend/streamlit_app.py`.

*   **Interface:** "Para o usuário final, criamos uma interface web usando **Streamlit**, que é ágil para aplicações de dados."
*   **Usabilidade (UX):** "Percebemos que perguntas como 'DPF' ou 'Espessura da Pele' são confusas. Por isso, implementamos **Tooltips (Dicas de ajuda)** em cada campo, explicando o que significa cada termo médico."
*   **Comunicação:** "Quando o usuário clica em 'Prever', o Frontend empacota os dados e envia para o Backend do [Integrante 3]. Se o servidor estiver fora do ar, tratamos o erro com uma mensagem amigável (Try/Except)."

---

## 👨‍🔬 Integrante 5: Avaliação e Demonstração Prática
**Foco:** Resultados e execução ao vivo.

*   **Métricas (Mostrar o gráfico):** "Para provar que o modelo funciona, geramos essa **Matriz de Confusão** (mostrar a imagem `matriz_confusao.png`). Ela nos mostra onde o modelo acertou e onde errou nos dados de teste."
    *   *Dica:* Mencione a Acurácia e o F1-Score obtidos no terminal.
*   **Demonstração:** (Hora de abrir o navegador e fazer um teste ao vivo).
    *   "Vou simular um paciente com alta glicose e insulina..." (Preencher e clicar em Prever).
*   **Fechamento:** "O projeto atende a todos os requisitos: é supervisionado, usa Python, e está rodando localmente com separação profissional de código. Obrigado!"

---

### 💡 Dicas para a apresentação:
1.  **Não leiam slides.** Usem este roteiro como base para falar natural.
2.  **Mostrem o código.** Enquanto o Integrante 3 fala, mostre o arquivo `api.py` na tela.
3.  **Matriz de Confusão:** O professor pediu explicitamente "avaliações do modelo". O Integrante 5 é crucial.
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
