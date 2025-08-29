# Pré-processamento: bula.txt

## 01_original – Texto original

```
DORIL®
(ácido acetilsalicílico + cafeína)

Cosmed Indústria de Cosméticos e Medicamentos S.A.

Comprimido

500mg + 30mg

I - IDENTIFICAÇÃO DO MEDICAMENTO:
Doril®
ácido acetilsalicílico + cafeína
APRESENTAÇÕES
Comprimido.
Embalagens contendo 20 ou 150 comprimidos.
VIA DE ADMINISTRAÇÃO: ORAL
USO ADULTO
COMPOSIÇÃO
Cada comprimido contém:
ácido acetilsalicílico …………………………………………………….................................... 500mg
cafeína ………………………………….................……………………………….…...…............ 30mg
excipientes q.s.p. ...................................................................................…
```

## 02_sem_html – Remover tags HTML

```
DORIL®
(ácido acetilsalicílico + cafeína)

Cosmed Indústria de Cosméticos e Medicamentos S.A.

Comprimido

500mg + 30mg

I - IDENTIFICAÇÃO DO MEDICAMENTO:
Doril®
ácido acetilsalicílico + cafeína
APRESENTAÇÕES
Comprimido.
Embalagens contendo 20 ou 150 comprimidos.
VIA DE ADMINISTRAÇÃO: ORAL
USO ADULTO
COMPOSIÇÃO
Cada comprimido contém:
ácido acetilsalicílico …………………………………………………….................................... 500mg
cafeína ………………………………….................……………………………….…...…............ 30mg
excipientes q.s.p. ...................................................................................…
```

## 03_sem_urls – Remover URLs

```
DORIL®
(ácido acetilsalicílico + cafeína)

Cosmed Indústria de Cosméticos e Medicamentos S.A.

Comprimido

500mg + 30mg

I - IDENTIFICAÇÃO DO MEDICAMENTO:
Doril®
ácido acetilsalicílico + cafeína
APRESENTAÇÕES
Comprimido.
Embalagens contendo 20 ou 150 comprimidos.
VIA DE ADMINISTRAÇÃO: ORAL
USO ADULTO
COMPOSIÇÃO
Cada comprimido contém:
ácido acetilsalicílico …………………………………………………….................................... 500mg
cafeína ………………………………….................……………………………….…...…............ 30mg
excipientes q.s.p. ...................................................................................…
```

## 04_sem_emojis – Remover emojis

```
DORIL
(ácido acetilsalicílico + cafeína)

Cosmed Indústria de Cosméticos e Medicamentos S.A.

Comprimido

500mg + 30mg

I - IDENTIFICAÇÃO DO MEDICAMENTO:
Doril
ácido acetilsalicílico + cafeína
APRESENTAÇÕES
Comprimido.
Embalagens contendo 20 ou 150 comprimidos.
VIA DE ADMINISTRAÇÃO: ORAL
USO ADULTO
COMPOSIÇÃO
Cada comprimido contém:
ácido acetilsalicílico …………………………………………………….................................... 500mg
cafeína ………………………………….................……………………………….…...…............ 30mg
excipientes q.s.p. .....................................................................................…
```

## 05_sem_stopwords – Remover stopwords

```
DORIL ( ácido acetilsalicílico + cafeína ) Cosmed Indústria Cosméticos Medicamentos S . . Comprimido 500 mg + 30 mg I - IDENTIFICAÇÃO MEDICAMENTO : Doril ácido acetilsalicílico + cafeína APRESENTAÇÕES Comprimido . Embalagens contendo 20 150 comprimidos . VIA ADMINISTRAÇÃO : ORAL USO ADULTO COMPOSIÇÃO Cada comprimido contém : ácido acetilsalicílico … … … … … … … … … … … … … … … … … … … … . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 500 mg cafeína … … … … … … … … … … … … … . . . . . . . . . . . . . . . . . … … … … … … … … … … … … . … . . . … . . . . . . . . . . . . 30 …
```

## 06_sem_pontuacao – Remover sinais de pontuação

```
DORIL   ácido acetilsalicílico + cafeína   Cosmed Indústria Cosméticos Medicamentos S     Comprimido 500 mg + 30 mg I   IDENTIFICAÇÃO MEDICAMENTO   Doril ácido acetilsalicílico + cafeína APRESENTAÇÕES Comprimido   Embalagens contendo 20 150 comprimidos   VIA ADMINISTRAÇÃO   ORAL USO ADULTO COMPOSIÇÃO Cada comprimido contém   ácido acetilsalicílico                                                                                                                 500 mg cafeína                                                                                                                         30 …
```

## 07_sem_especiais – Remover caracteres especiais (exceto emojis)

```
DORIL   ácido acetilsalicílico   cafeína   Cosmed Indústria Cosméticos Medicamentos S     Comprimido 500 mg   30 mg I   IDENTIFICAÇÃO MEDICAMENTO   Doril ácido acetilsalicílico   cafeína APRESENTAÇÕES Comprimido   Embalagens contendo 20 150 comprimidos   VIA ADMINISTRAÇÃO   ORAL USO ADULTO COMPOSIÇÃO Cada comprimido contém   ácido acetilsalicílico                                                                                                                 500 mg cafeína                                                                                                                         30 …
```

## 08_espacos_ok – Remover espaços em branco excedentes

```
DORIL ácido acetilsalicílico cafeína Cosmed Indústria Cosméticos Medicamentos S Comprimido 500 mg 30 mg I IDENTIFICAÇÃO MEDICAMENTO Doril ácido acetilsalicílico cafeína APRESENTAÇÕES Comprimido Embalagens contendo 20 150 comprimidos VIA ADMINISTRAÇÃO ORAL USO ADULTO COMPOSIÇÃO Cada comprimido contém ácido acetilsalicílico 500 mg cafeína 30 mg excipientes q s p 1 comprimido amido corante vermelho eritrosina nº 3 Doril comprimido Bula paciente 1 II INFORMAÇÕES PACIENTE 1 MEDICAMENTO INDICADO Doril indicado analgésico antipirético especialmente tratamento dores redução febre dor cabeça 2 MEDICAME…
```

## 09_chat_norm – Substituir palavras usadas em chat por formas normais

```
doril ácido acetilsalicílico cafeína cosmed indústria cosméticos medicamentos sim comprimido 500 mg 30 mg i identificação medicamento doril ácido acetilsalicílico cafeína apresentações comprimido embalagens contendo 20 150 comprimidos via administração oral uso adulto composição cada comprimido contém ácido acetilsalicílico 500 mg cafeína 30 mg excipientes que sim p 1 comprimido amido corante vermelho eritrosina nº 3 doril comprimido bula paciente 1 ii informações paciente 1 medicamento indicado doril indicado analgésico antipirético especialmente tratamento dores redução febre dor cabeça 2 me…
```

## 10_numeros_palavras – Converter números em palavras

```
doril ácido acetilsalicílico cafeína cosmed indústria cosméticos medicamentos sim comprimido quinhentos mg trinta mg i identificação medicamento doril ácido acetilsalicílico cafeína apresentações comprimido embalagens contendo vinte cento e cinquenta comprimidos via administração oral uso adulto composição cada comprimido contém ácido acetilsalicílico quinhentos mg cafeína trinta mg excipientes que sim p um comprimido amido corante vermelho eritrosina nº três doril comprimido bula paciente um ii informações paciente um medicamento indicado doril indicado analgésico antipirético especialmente t…
```

## 11_minusculas – Converter todo o texto para letras minúsculas

```
doril ácido acetilsalicílico cafeína cosmed indústria cosméticos medicamentos sim comprimido quinhentos mg trinta mg i identificação medicamento doril ácido acetilsalicílico cafeína apresentações comprimido embalagens contendo vinte cento e cinquenta comprimidos via administração oral uso adulto composição cada comprimido contém ácido acetilsalicílico quinhentos mg cafeína trinta mg excipientes que sim p um comprimido amido corante vermelho eritrosina nº três doril comprimido bula paciente um ii informações paciente um medicamento indicado doril indicado analgésico antipirético especialmente t…
```

## 12_correcao – Aplicar correção ortográfica

```
doril ácido acetilsalicílico cafeína cosme indústria cosméticos medicamentos sim comprimido quinhentos mg trinta mg i identificação medicamento doril ácido acetilsalicílico cafeína apresentações comprimido embalagens contendo vinte cento e cinquenta comprimidos via administração oral uso adulto composição cada comprimido contém ácido acetilsalicílico quinhentos mg cafeína trinta mg excipientes que sim p um comprimido amido corante vermelho eritrosina nº três doril comprimido bula paciente um ii informações paciente um medicamento indicado doril indicado analgésico antipoético especialmente tra…
```

## 13_stem – Aplicar stemização

```
doril ácid acetilsalicíl cafeín cosm indústr cosmé medic sim comprim quinhent mg trint mg i identific medic doril ácid acetilsalicíl cafeín apresent comprim embal cont vint cent e cinquent comprim via administr oral uso adult compos cad comprim contém ácid acetilsalicíl quinhent mg cafeín trint mg excipi que sim p um comprim amid cor vermelh eritrosin nº trê doril comprim bul paci um ii inform paci um medic indic doril indic analgés antipoé espec trat dor reduç febr dor cabeç doi medic func medic analgés açã antipiré portant atu alivi dor febr possu subst cafeín potencializ açã analgés ácid ac…
```

## 14_lemma – Aplicar lematização

```
doril ácid Acetilsalicíl Cafeín cosm indústr Cosmé medic sim comprim quinhent mg trint mg i identific medic doril ácid Acetilsalicíl Cafeín apresent comprim Embal Cont vint cent e cinquent comprim ver administr oral uso adult compo cad comprim contémr ácid acetilsalicíl quinhent mg Cafeín trint mg excipi que sim p um comprim amid cor vermelh eritrosin nº trê doril comprim bul paci um ii Inform paci um medic indic doril indic analgés antipoé espec trat dor reduç febr dor cabeç doier medic func medic analgés açã antipiré portant atu alivi dor febr possur subst cafeín potencializ açã analgés ácid…
```
