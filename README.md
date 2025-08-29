# Pipeline de Pré-processamento de Textos (PT-BR)

Este projeto aplica, **na ordem e com saídas parciais**, o pré-processamento de dois textos: uma **matéria jornalística** do jornal *A Tribuna* e a **bula do medicamento Doril**.

## 🧩 Etapas aplicadas (na ordem)
1. Remover **tags HTML**  
2. Remover **URLs**  
3. Remover **emojis**  
4. Remover **stopwords** (português)  
5. Remover **sinais de pontuação**  
6. Remover **caracteres especiais (exceto emojis)**  
7. Remover **espaços em branco excedentes**  
8. **Substituir palavras usadas em chat** por suas formas normais (gírias/abreviações + alongamentos)  
9. **Converter números em palavras** (pt-BR)  
10. Converter todo o texto para **letras minúsculas**  
11. Aplicar **correção ortográfica** (Português)  
12. Aplicar **stemização** (RSLP)  
13. Aplicar **lematização** (spaCy `pt_core_news_sm`)  

Cada etapa gera um arquivo `.txt` separado, além de um `RESUMO.md` com prévias.

## 📁 Estrutura


text-preprocessing-pt/
├─ data/
│ ├─ bula.txt
│ └─ tribuna.txt
├─ outputs/
├─ chat_map.json
├─ custom_dict.txt
├─ preprocess.py
├─ requirements.txt
├─ README.md
└─ .gitignore



## 🛠️ Instalação rápida
```bash
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows (PowerShell)
.venv\Scripts\Activate.ps1

pip install --upgrade pip
pip install -r requirements.txt
python -m spacy download pt_core_news_sm

```


python preprocess.py


outputs/
├─ bula/
│  ├─ 01_original.txt
│  ├─ 02_sem_html.txt
│  ├─ 03_sem_urls.txt
│  ├─ 04_sem_emojis.txt
│  ├─ 05_sem_stopwords.txt
│  ├─ 06_sem_pontuacao.txt
│  ├─ 07_sem_especiais.txt
│  ├─ 08_espacos_ok.txt
│  ├─ 09_chat_norm.txt
│  ├─ 10_numeros_palavras.txt
│  ├─ 11_minusculas.txt
│  ├─ 12_correcao.txt
│  ├─ 13_stem.txt
│  ├─ 14_lemma.txt
│  ├─ versao_final.txt     # cópia de 14_lemma.txt
│  └─ RESUMO.md
└─ tribuna/
   ├─ (mesma estrutura acima)

