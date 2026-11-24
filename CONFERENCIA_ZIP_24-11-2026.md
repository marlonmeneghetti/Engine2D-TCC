# Conferência do ZIP da Engine2D — 24/11/2026

Este pacote foi preparado com base no ZIP `Engine2D_Correcao_C01_Reteste_Windows (2).zip` enviado pelo autor e no repositório consolidado já verificado. A cópia enviada pelo autor e o repositório consolidado têm **código idêntico nos módulos da engine, nas duas versões dos jogos, nos testes e nos scripts de validação**. O script de métricas `scripts/metricas_tcc.py` tem apenas uma diferença na mensagem textual de `status`, atualizada para citar o reteste de Windows, sem mudança no cálculo. As outras diferenças encontradas eram de documentação e da presença dos commits posteriores da correção C01 no Git. **Nenhuma lógica da engine, dos jogos ou dos testes foi modificada nesta revisão.**

## Resultado registrado no Windows

- 23/11/2026 às 00h07 (-03:00), Windows, Python 3.11.0, Pygame 2.6.1.
- Suíte original: **125/125**; casos-limite: **16/16**; regressão C01: **1/1**. Total **142 aprovados, 0 erros, 0 falhas, 0 ignorados**.
- 16 capturas automáticas das cenas usando o renderizador do Pygame. São telas preparadas, não filmagem de jogabilidade.
- Em 24/11/2026 foi registrada uma sessão manual de verificação de **4,858 minutos**, com **zero erros observados naquela sessão**. Não representa tempo de desenvolvimento original.

## Código e métricas

- API pública da versão 1.0.0 preservada, tag `v1.0.0` original preservada.
- Correção interna do cache de fontes C01 documentada e identificada separadamente pela tag `v1.0.0-C01`.
- 465 LOC na infraestrutura após C01; 69 e 104 LOC nas versões do Labirinto; 98 e 138 LOC nas versões do Defesa Espacial; 64 LOC de dados compartilhados.
- Redução acumulada de código específico dos jogos: 30,99%, sem compensar o custo inicial da engine.

## Reproduzir

No Windows, dentro da pasta principal `Engine2D`:

```cmd
python -m pip install -r requirements.txt
python -m scripts.validacao_completa_tcc
python -m scripts.metricas_tcc
```

O script de coleta pode produzir novos arquivos dentro de `evidencias_tcc2`. A versão da engine distribuída aqui foi preservada; não foram acrescentadas funcionalidades.

## Limites e atribuição

As evidências do Windows foram fornecidas pelo autor e conferidas a partir dos logs. Nesta revisão, os testes sem Pygame foram reexecutados; os testes que requerem janela não são reexecutáveis neste ambiente. O registro da assistência de IA permanece explícito na documentação: ela participou da preparação de código, especificações, testes e revisão textual. A identidade configurada nos commits não é prova de autoria intelectual.
