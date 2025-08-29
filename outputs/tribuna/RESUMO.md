# Pré-processamento: tribuna.txt

## 01_original – Texto original

```
VITÓRIA-ES | DOMINGO, 14 DE JANEIRO DE 2018 | ANO LXXIX | Nº 26.236 | FUNDADO EM 22/09/1938 | EDIÇÃO DE 72 PÁGINAS Vo c ê conhece bem seus amigos? >AT 2 THIAGO COUTINHO/AT THIAGO COUTINHO/AT R$ 3,50 DEMAIS CIDADES R$ 3 ,0 0 GRANDE VITÓRIA AS S I N E 3323 -6333 Transexuais querem fazer parte da cota feminina nas próximas eleições >32 R efúgios ro m â n t i c o s no Estado >14 e 15 Cupom para concorrer a R$ 500 em compras >13 PPPaaaiiisss   pppeeedddeeemmm   aaajjjuuudddaaa   aaa mmmééédddiiicccooosss   pppaaarrraaa   tttrrraaatttaaarrr fffiiilllhhhooosss   vvviiiccciiiaaadddooosss   eeemmm   gg…
```

## 02_sem_html – Remover tags HTML

```
VITÓRIA-ES | DOMINGO, 14 DE JANEIRO DE 2018 | ANO LXXIX | Nº 26.236 | FUNDADO EM 22/09/1938 | EDIÇÃO DE 72 PÁGINAS Vo c ê conhece bem seus amigos? >AT 2 THIAGO COUTINHO/AT THIAGO COUTINHO/AT R$ 3,50 DEMAIS CIDADES R$ 3 ,0 0 GRANDE VITÓRIA AS S I N E 3323 -6333 Transexuais querem fazer parte da cota feminina nas próximas eleições >32 R efúgios ro m â n t i c o s no Estado >14 e 15 Cupom para concorrer a R$ 500 em compras >13 PPPaaaiiisss   pppeeedddeeemmm   aaajjjuuudddaaa   aaa mmmééédddiiicccooosss   pppaaarrraaa   tttrrraaatttaaarrr fffiiilllhhhooosss   vvviiiccciiiaaadddooosss   eeemmm   gg…
```

## 03_sem_urls – Remover URLs

```
VITÓRIA-ES | DOMINGO, 14 DE JANEIRO DE 2018 | ANO LXXIX | Nº 26.236 | FUNDADO EM 22/09/1938 | EDIÇÃO DE 72 PÁGINAS Vo c ê conhece bem seus amigos? >AT 2 THIAGO COUTINHO/AT THIAGO COUTINHO/AT R$ 3,50 DEMAIS CIDADES R$ 3 ,0 0 GRANDE VITÓRIA AS S I N E 3323 -6333 Transexuais querem fazer parte da cota feminina nas próximas eleições >32 R efúgios ro m â n t i c o s no Estado >14 e 15 Cupom para concorrer a R$ 500 em compras >13 PPPaaaiiisss   pppeeedddeeemmm   aaajjjuuudddaaa   aaa mmmééédddiiicccooosss   pppaaarrraaa   tttrrraaatttaaarrr fffiiilllhhhooosss   vvviiiccciiiaaadddooosss   eeemmm   gg…
```

## 04_sem_emojis – Remover emojis

```
VITÓRIA-ES | DOMINGO, 14 DE JANEIRO DE 2018 | ANO LXXIX | Nº 26.236 | FUNDADO EM 22/09/1938 | EDIÇÃO DE 72 PÁGINAS Vo c ê conhece bem seus amigos? >AT 2 THIAGO COUTINHO/AT THIAGO COUTINHO/AT R$ 3,50 DEMAIS CIDADES R$ 3 ,0 0 GRANDE VITÓRIA AS S I N E 3323 -6333 Transexuais querem fazer parte da cota feminina nas próximas eleições >32 R efúgios ro m â n t i c o s no Estado >14 e 15 Cupom para concorrer a R$ 500 em compras >13 PPPaaaiiisss   pppeeedddeeemmm   aaajjjuuudddaaa   aaa mmmééédddiiicccooosss   pppaaarrraaa   tttrrraaatttaaarrr fffiiilllhhhooosss   vvviiiccciiiaaadddooosss   eeemmm   gg…
```

## 05_sem_stopwords – Remover stopwords

```
VITÓRIA - ES | DOMINGO , 14 JANEIRO 2018 | ANO LXXIX | Nº 26 . 236 | FUNDADO 22 / 09 / 1938 | EDIÇÃO 72 PÁGINAS Vo c ê conhece bem amigos ? > AT 2 THIAGO COUTINHO / AT THIAGO COUTINHO / AT R $ 3 , 50 DEMAIS CIDADES R $ 3 , 0 0 GRANDE VITÓRIA S I N 3323 - 6333 Transexuais querem fazer parte cota feminina próximas eleições > 32 R efúgios ro m â n t i c s Estado > 14 15 Cupom concorrer R $ 500 compras > 13 PPPaaaiiisss pppeeedddeeemmm aaajjjuuudddaaa aaa mmmééédddiiicccooosss pppaaarrraaa tttrrraaatttaaarrr fffiiilllhhhooosss vvviiiccciiiaaadddooosss eeemmm gggaaammmeeesss NNNooosss cccaaasssooos…
```

## 06_sem_pontuacao – Remover sinais de pontuação

```
VITÓRIA   ES | DOMINGO   14 JANEIRO 2018 | ANO LXXIX | Nº 26   236 | FUNDADO 22   09   1938 | EDIÇÃO 72 PÁGINAS Vo c ê conhece bem amigos   > AT 2 THIAGO COUTINHO   AT THIAGO COUTINHO   AT R $ 3   50 DEMAIS CIDADES R $ 3   0 0 GRANDE VITÓRIA S I N 3323   6333 Transexuais querem fazer parte cota feminina próximas eleições > 32 R efúgios ro m â n t i c s Estado > 14 15 Cupom concorrer R $ 500 compras > 13 PPPaaaiiisss pppeeedddeeemmm aaajjjuuudddaaa aaa mmmééédddiiicccooosss pppaaarrraaa tttrrraaatttaaarrr fffiiilllhhhooosss vvviiiccciiiaaadddooosss eeemmm gggaaammmeeesss NNNooosss cccaaasssooos…
```

## 07_sem_especiais – Remover caracteres especiais (exceto emojis)

```
VITÓRIA   ES   DOMINGO   14 JANEIRO 2018   ANO LXXIX   Nº 26   236   FUNDADO 22   09   1938   EDIÇÃO 72 PÁGINAS Vo c ê conhece bem amigos     AT 2 THIAGO COUTINHO   AT THIAGO COUTINHO   AT R   3   50 DEMAIS CIDADES R   3   0 0 GRANDE VITÓRIA S I N 3323   6333 Transexuais querem fazer parte cota feminina próximas eleições   32 R efúgios ro m â n t i c s Estado   14 15 Cupom concorrer R   500 compras   13 PPPaaaiiisss pppeeedddeeemmm aaajjjuuudddaaa aaa mmmééédddiiicccooosss pppaaarrraaa tttrrraaatttaaarrr fffiiilllhhhooosss vvviiiccciiiaaadddooosss eeemmm gggaaammmeeesss NNNooosss cccaaasssooos…
```

## 08_espacos_ok – Remover espaços em branco excedentes

```
VITÓRIA ES DOMINGO 14 JANEIRO 2018 ANO LXXIX Nº 26 236 FUNDADO 22 09 1938 EDIÇÃO 72 PÁGINAS Vo c ê conhece bem amigos AT 2 THIAGO COUTINHO AT THIAGO COUTINHO AT R 3 50 DEMAIS CIDADES R 3 0 0 GRANDE VITÓRIA S I N 3323 6333 Transexuais querem fazer parte cota feminina próximas eleições 32 R efúgios ro m â n t i c s Estado 14 15 Cupom concorrer R 500 compras 13 PPPaaaiiisss pppeeedddeeemmm aaajjjuuudddaaa aaa mmmééédddiiicccooosss pppaaarrraaa tttrrraaatttaaarrr fffiiilllhhhooosss vvviiiccciiiaaadddooosss eeemmm gggaaammmeeesss NNNooosss cccaaasssooosss dddeee dddeeepppeeennndddêêênnnccciiiaaa aa…
```

## 09_chat_norm – Substituir palavras usadas em chat por formas normais

```
vitória es domingo 14 janeiro 2018 ano lxxix nº 26 236 fundado 22 09 1938 edição 72 páginas vo c ê conhece bem amigos at 2 thiago coutinho at thiago coutinho at r 3 50 demais cidades r 3 0 0 grande vitória sim i não 3323 633 transexuais querem fazer parte cota feminina próximas eleições 32 r efúgios ro m â não t i c sim estado 14 15 cupom concorrer r 500 compras 13 ppaaiiss ppeeddeemm aajjuuddaa aa mmééddiiccooss ppaarraa ttrraattaarr ffiillhhooss vviicciiaaddooss eemm ggaammeess nnooss ccaassooss ddee ddeeppeennddêênncciiaa aa ppeessooaa ddeeiixxaa ddee ttoommaarr bbaannhhoo nnããoo ccoonnvvee…
```

## 10_numeros_palavras – Converter números em palavras

```
vitória es domingo catorze janeiro dois mil e dezoito ano lxxix nº vinte e seis duzentos e trinta e seis fundado vinte e dois nove mil, novecentos e trinta e oito edição setenta e dois páginas vo c ê conhece bem amigos at dois thiago coutinho at thiago coutinho at r três cinquenta demais cidades r três zero zero grande vitória sim i não três mil, trezentos e vinte e três seiscentos e trinta e três transexuais querem fazer parte cota feminina próximas eleições trinta e dois r efúgios ro m â não t i c sim estado catorze quinze cupom concorrer r quinhentos compras treze ppaaiiss ppeeddeemm aajjuu…
```

## 11_minusculas – Converter todo o texto para letras minúsculas

```
vitória es domingo catorze janeiro dois mil e dezoito ano lxxix nº vinte e seis duzentos e trinta e seis fundado vinte e dois nove mil, novecentos e trinta e oito edição setenta e dois páginas vo c ê conhece bem amigos at dois thiago coutinho at thiago coutinho at r três cinquenta demais cidades r três zero zero grande vitória sim i não três mil, trezentos e vinte e três seiscentos e trinta e três transexuais querem fazer parte cota feminina próximas eleições trinta e dois r efúgios ro m â não t i c sim estado catorze quinze cupom concorrer r quinhentos compras treze ppaaiiss ppeeddeemm aajjuu…
```

## 12_correcao – Aplicar correção ortográfica

```
vitória es domingo catorze janeiro dois mil e dezoito ano xxi nº vinte e seis duzentos e trinta e seis fundado vinte e dois nove mil , novecentos e trinta e oito edição setenta e dois páginas vo c ê conhece bem amigos at dois tiago coutinho at tiago coutinho at r três cinquenta demais cidades r três zero zero grande vitória sim i não três mil , trezentos e vinte e três seiscentos e trinta e três transexuais querem fazer parte cota feminina próximas eleições trinta e dois r refúgios ro m â não t i c sim estado catorze quinze com concorrer r quinhentos compras treze ppaaiiss ppeeddeemm aajjuudda…
```

## 13_stem – Aplicar stemização

```
vitór es doming catorz jan doi mil e dezoit ano xxi nº vint e seil duzent e trint e seil fund vint e doi nov mil , novecent e trint e oit ediç setent e doi págin vo c ê conhec bem amig at doi tiag cout at tiag cout at r trê cinquent demal cidad r trê zer zer grand vitór sim i não trê mil , trezent e vint e trê seiscent e trint e trê transex quer faz part cot feminin próx ele trint e doi r refúgi ro m â não t i c sim est catorz quinz com concorr r quinhent compr trez ppaaiis ppeeddeemm aajjuudda aa mmééddiiccoos ppaarra ttrraattaarr ffiillhhoos vviicciiaaddoos em ggaammees anos ccaassoos de dde…
```

## 14_lemma – Aplicar lematização

```
vitór es doming catorz jan doi mil e dezoitr ano xxi nº vint e seil duzent e trint e seil fund vint e doier nov mil novecent e trint e oit ediç setent e doier págin vo c ê conhec bem amig at doi tiag cout at tiag cout at r trê cinquent demal cidad r trê zer zer grand vitór sim i não trê mil trezent e vint e trê seiscent e trint e trê transex querer fazer part cot feminin próx ele trint e de oi r refúgi ro m â não t i c sim est catorz quinz com concorr r quinhent compr trez ppaaiis Ppeeddeemm Aajjuudda aa Mmééddiiccoos ppaarrar ttrraattaarr ffiillhhoos vviicciiaaddoos em ggaammees ano ccaassoos…
```
