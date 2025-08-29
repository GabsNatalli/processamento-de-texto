#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Pré-processamento de textos (Português - BR)
- Remove HTML, URLs, emojis
- Remove stopwords
- Remove pontuação
- Remove caracteres especiais (exceto emojis)
- Remove espaços excedentes
- Normaliza gírias/abreviações de chat (inclui redução de alongamentos)
- Converte números para palavras
- Converte para minúsculas
- Correção ortográfica
- Stemização (RSLP)
- Lematização (spaCy pt_core_news_sm)

Gera saída parcial após cada etapa para cada arquivo de entrada,
+ um RESUMO.md, e uma cópia final chamada 'versao_final.txt'.
"""

import argparse
import os
import sys
import json
import regex
from typing import List, Tuple

# Dependências
from emoji import is_emoji
from num2words import num2words

import nltk
from nltk.corpus import stopwords
from nltk.stem import RSLPStemmer

from spellchecker import SpellChecker

# spaCy para lematização
import spacy
from spacy.cli import download as spacy_download

# -------------------- utilidades --------------------

def ensure_nltk():
    """Garante recursos NLTK necessários."""
    try:
        stopwords.words('portuguese')
    except LookupError:
        nltk.download('stopwords')
    # RSLP exceptions/data
    try:
        RSLPStemmer()
    except LookupError:
        nltk.download('rslp')

def ensure_spacy_model(model_name: str = "pt_core_news_sm"):
    """Baixa/Carrega o modelo spaCy de PT se necessário."""
    try:
        nlp = spacy.load(model_name)
        return nlp
    except OSError:
        print(f"[INFO] Modelo spaCy '{model_name}' não encontrado. Baixando...", file=sys.stderr)
        spacy_download(model_name)
        nlp = spacy.load(model_name)
        return nlp

def read_file(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def write_file(path: str, text: str):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

def tokenize_preserve_punct(text: str) -> List[str]:
    """Tokeniza preservando pontuação como tokens separados."""
    tokens = regex.findall(r'\p{L}+|\p{N}+|[^\s\p{L}\p{N}]', text, flags=regex.UNICODE)
    return tokens

def join_tokens(tokens: List[str]) -> str:
    """Junta tokens com espaço simples entre eles (consistente)."""
    return " ".join(tokens)

def compress_elongations(token: str) -> str:
    """Reduz alongamentos típicos de chat: 'nooossaaa' -> 'noossaa' (limita repetição a 2)."""
    return regex.sub(r'(.)\1{2,}', r'\1\1', token, flags=regex.IGNORECASE)

def protect_emojis(text: str) -> Tuple[str, List[str]]:
    """Substitui emojis por marcadores temporários e retorna lista para restauração."""
    placeholders = []
    out_chars = []
    for ch in text:
        if is_emoji(ch):
            placeholders.append(ch)
            out_chars.append(f" __EMOJI_{len(placeholders)-1}__ ")
        else:
            out_chars.append(ch)
    return "".join(out_chars), placeholders

def restore_emojis(text: str, placeholders: List[str]) -> str:
    for i, emo in enumerate(placeholders):
        text = text.replace(f"__EMOJI_{i}__", emo)
    return text

# -------------------- etapas --------------------

def step_remove_html(text: str) -> str:
    return regex.sub(r'<[^>]+>', ' ', text)

def step_remove_urls(text: str) -> str:
    pattern = regex.compile(r'(https?://\S+|www\.\S+)', flags=regex.IGNORECASE)
    return pattern.sub(' ', text)

def step_remove_emojis(text: str) -> str:
    # Remove qualquer caractere emoji
    return "".join(ch for ch in text if not is_emoji(ch))

def step_remove_stopwords(text: str, lang: str = "portuguese") -> str:
    sw = set(stopwords.words(lang))
    tokens = tokenize_preserve_punct(text)
    new_tokens = []
    for tok in tokens:
        if regex.fullmatch(r'\p{L}+', tok):
            if tok.lower() in sw:
                continue
        new_tokens.append(tok)
    return join_tokens(new_tokens)

def step_remove_punct(text: str) -> str:
    # Remove símbolos de pontuação Unicode
    return regex.sub(r'[\p{P}]+', ' ', text)

def step_remove_special_chars_except_emojis(text: str) -> str:
    # Protege emojis (por segurança, caso ainda existam)
    protected_text, placeholders = protect_emojis(text)
    # Remove tudo que não for letra, número ou espaço
    cleaned = regex.sub(r'[^\p{L}\p{N}\s]+', ' ', protected_text)
    # Restaura emojis
    cleaned = restore_emojis(cleaned, placeholders)
    return cleaned

def step_trim_spaces(text: str) -> str:
    return regex.sub(r'\s+', ' ', text).strip()

def step_normalize_chat(text: str, mapping: dict) -> str:
    tokens = tokenize_preserve_punct(text)
    norm = []
    for tok in tokens:
        low = tok.lower()
        tok2 = compress_elongations(low)
        norm.append(mapping.get(tok2, tok2))
    return join_tokens(norm)

def _convert_number_str(num_str: str) -> str:
    try:
        val = int(num_str)
        return num2words(val, lang='pt_BR')
    except ValueError:
        try:
            val = float(num_str.replace(',', '.'))
            inteiro = int(val)
            frac_str = str(val).split('.')[-1]
            if frac_str == '0':
                return num2words(inteiro, lang='pt_BR')
            else:
                return f"{num2words(inteiro, lang='pt_BR')} vírgula {num2words(int(frac_str), lang='pt_BR')}"
        except Exception:
            return num_str

def step_numbers_to_words(text: str) -> str:
    # Separa números colados a letras (ex.: 500mg -> 500 mg)
    spaced = regex.sub(r'(?<=\d)(?=\p{L})|(?<=\p{L})(?=\d)', ' ', text)
    return regex.sub(r'\d+', lambda m: _convert_number_str(m.group(0)), spaced)

def step_to_lower(text: str) -> str:
    return text.lower()

def step_spell_correction(text: str, custom_dict_path: str = None) -> str:
    spell = SpellChecker(language='pt')
    if custom_dict_path and os.path.exists(custom_dict_path):
        with open(custom_dict_path, 'r', encoding='utf-8') as f:
            custom_words = [w.strip().lower() for w in f if w.strip()]
        spell.word_frequency.load_words(custom_words)

    tokens = tokenize_preserve_punct(text)
    corrected = []
    for tok in tokens:
        if regex.fullmatch(r'\p{L}+', tok):
            if len(tok) <= 3:  # evita falsos positivos
                corrected.append(tok)
                continue
            cand = spell.correction(tok)
            corrected.append(cand if cand else tok)
        else:
            corrected.append(tok)
    return join_tokens(corrected)

def step_stemming(text: str) -> str:
    stemmer = RSLPStemmer()
    tokens = tokenize_preserve_punct(text)
    out = []
    for tok in tokens:
        if regex.fullmatch(r'\p{L}+', tok):
            out.append(stemmer.stem(tok))
        elif regex.fullmatch(r'\p{N}+', tok):
            out.append(tok)
        else:
            if tok.strip():
                out.append(tok)
    return join_tokens(out)

def step_lemmatization(text: str, nlp=None) -> str:
    if nlp is None:
        nlp = ensure_spacy_model("pt_core_news_sm")
    doc = nlp(text)
    lemmas = []
    for t in doc:
        if not t.is_space and not t.is_punct:
            lemmas.append(t.lemma_)
    return " ".join(lemmas)

# -------------------- pipeline --------------------

def process_text(name: str, text: str, out_dir: str, chat_map: dict, custom_dict_path: str, nlp):
    """Executa todas as etapas, salvando resultados parciais + resumo + versao_final.txt."""
    steps = [
        ("01_original", "Texto original", lambda s: s),
        ("02_sem_html", "Remover tags HTML", step_remove_html),
        ("03_sem_urls", "Remover URLs", step_remove_urls),
        ("04_sem_emojis", "Remover emojis", step_remove_emojis),
        ("05_sem_stopwords", "Remover stopwords", step_remove_stopwords),
        ("06_sem_pontuacao", "Remover sinais de pontuação", step_remove_punct),
        ("07_sem_especiais", "Remover caracteres especiais (exceto emojis)", step_remove_special_chars_except_emojis),
        ("08_espacos_ok", "Remover espaços em branco excedentes", step_trim_spaces),
        ("09_chat_norm", "Substituir palavras usadas em chat por formas normais", lambda s: step_normalize_chat(s, chat_map)),
        ("10_numeros_palavras", "Converter números em palavras", step_numbers_to_words),
        ("11_minusculas", "Converter todo o texto para letras minúsculas", step_to_lower),
        ("12_correcao", "Aplicar correção ortográfica", lambda s: step_spell_correction(s, custom_dict_path)),
        ("13_stem", "Aplicar stemização", step_stemming),
        ("14_lemma", "Aplicar lematização", lambda s: step_lemmatization(s, nlp)),
    ]
    results = []
    cur = text
    for code, title, func in steps:
        cur = func(cur)
        results.append((code, title, cur))
        write_file(os.path.join(out_dir, f"{code}.txt"), cur)

    # 'versao_final.txt' como cópia da última etapa
    write_file(os.path.join(out_dir, "versao_final.txt"), results[-1][2])

    # Resumo com previews
    summary_lines = [f"# Pré-processamento: {name}\n"]
    for code, title, _txt in results:
        preview = (_txt[:600] + "…") if len(_txt) > 600 else _txt
        summary_lines.append(f"## {code} – {title}\n\n```\n{preview}\n```\n")
    write_file(os.path.join(out_dir, "RESUMO.md"), "\n".join(summary_lines))
    return results

def main():
    parser = argparse.ArgumentParser(description="Pipeline de pré-processamento de textos (PT-BR) com saídas parciais.")
    parser.add_argument("--inputs", nargs="+", default=["data/bula.txt", "data/tribuna.txt"],
                        help="Arquivos de entrada (txt). Padrão: data/bula.txt data/tribuna.txt")
    parser.add_argument("--output-dir", default="outputs", help="Diretório base de saída (padrão: outputs)")
    parser.add_argument("--chat-map", default="chat_map.json", help="Arquivo JSON com mapeamento de gírias/abreviações")
    parser.add_argument("--custom-dict", default="custom_dict.txt", help="Arquivo txt com palavras a preservar na correção ortográfica")
    args = parser.parse_args()

    ensure_nltk()
    # carrega mapeamento de chat
    if os.path.exists(args.chat_map):
        with open(args.chat_map, "r", encoding="utf-8") as f:
            chat_map = json.load(f)
    else:
        chat_map = {}

    # modelo spaCy
    nlp = ensure_spacy_model("pt_core_news_sm")

    base_out = args.output_dir
    os.makedirs(base_out, exist_ok=True)

    for path in args.inputs:
        if not os.path.exists(path):
            print(f"[AVISO] Arquivo não encontrado: {path}", file=sys.stderr)
            continue
        text = read_file(path)
        name = os.path.basename(path)
        out_dir = os.path.join(base_out, os.path.splitext(name)[0])
        os.makedirs(out_dir, exist_ok=True)
        print(f"[INFO] Processando '{name}' -> {out_dir}")
        process_text(name, text, out_dir, chat_map, args.custom_dict, nlp)

    print("[OK] Finalizado. Verifique o diretório de saídas:", base_out)

if __name__ == "__main__":
    main()