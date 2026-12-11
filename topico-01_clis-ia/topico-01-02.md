# Comparar modelos

## Comparativo dos modelos

| Modelo | Qualidade | Tokens entrada (cache) | Tokens saída | AI Credits | Tempo | Linhas alteradas | AIC por ponto de qualidade | Vale a pena? |
|---|---|---|---|---|---|---|---|---|
| Claude Sonnet 5.5 | 99% | 72,9k (57,3k cached, 15,6k written) | 4,9k (387 reasoning) | 9,38 | 3m 5s | +208 -0 | ~0,095 | **Sim** – melhor custo-benefício pago; atende 100% das regras, testes sólidos (greedy, timezone, tipos errados). Código truncado no último teste. |
| Deepseek-V4-Pro (Petrobras) | 92% | 358,1k (255,5k cached) | 9,1k | 0 | 3m 44s | +1 -1 | 0 | **Sim, se o custo for prioridade** – gratuito em AIC e com lógica correta, mas reconstrói o dict (perde chaves extras, altera timestamps) e tem testes superficiais; também truncado. |
| Claude Opus 5.5 | 99% | 280,7k (232,3k cached, 48,4k written) | 14,6k (970 reasoning) | 58,1 | 3m 43s | +291 -0 | ~0,587 | **Não, para esta tarefa** – mesma nota do Sonnet por ~6x o custo; diferencial é TypedDict e constantes semânticas (exige Python 3.11+). Também truncado. |

**Conclusão:** Sonnet 5.5 e Opus 5.5 empatam em qualidade (99%), mas o Opus custa ~6x mais AIC e consome muito mais tokens de saída. O Deepseek é gratuito em AIC, porém perde 7 p.p. por alterar os dados de saída e ter testes menos abrangentes. Para esta tarefa, Sonnet 5.5 é a melhor escolha; Deepseek é aceitável para uso sem custo; Opus só se a tipagem forte for requisito.


## Solicitação para criar código
```
Crie uma função em Python chamada `processar_lote_eventos(eventos: list[dict]) -> dict` usando apenas a biblioteca padrão do Python.

Regras de negócio:
1. Cada item da lista de entrada é um dicionário representando um evento com as chaves esperadas: `id` (str), `recurso` (str), `inicio` (str no formato ISO 8601) e `fim` (str no formato ISO 8601).
2. Validação:
   - Descarte eventos que não possuam todas as 4 chaves obrigatórias ou que tenham valores nulos/vazios.
   - Descarte eventos onde `inicio` ou `fim` não sejam datas ISO válidas.
   - Descarte eventos onde `fim` seja menor ou igual a `inicio`.
   - Normalize `recurso` para letras minúsculas e sem espaços nas pontas.
3. Detecção de conflitos:
   - Eventos válidos devem ser agrupados por `recurso` e ordenados por `inicio`.
   - Para um mesmo `recurso`, se dois eventos válidos se sobrepuserem no tempo (um começa antes do outro terminar; encostar exatamente no mesmo segundo/minuto NÃO é conflito), o segundo evento (o que começa depois) deve ser marcado como conflito e não deve ser considerado ativo para comparações futuras com eventos subsequentes.
   - Se dois eventos conflitantes começarem exatamente no mesmo instante, mantenha o que apareceu primeiro na lista original e descarte o segundo por conflito.
4. Retorno:
   Retorne um dicionário com exatamente três chaves:
   - `"aprovados"`: lista com os dicionários dos eventos válidos e sem conflito (com `recurso` normalizado).
   - `"conflitos"`: lista de dicionários contendo `{"id": str, "motivo": "sobreposicao_horario"}`.
   - `"invalidos"`: lista de dicionários contendo `{"id": str | None, "motivo": str}` explicando o motivo da rejeição.

Inclua type hints completos, docstrings e um bloco `if __name__ == "__main__":` com casos de teste cobrindo todos os cenários e bordas.

Salve o resultado no arquivo topico-01-02_opus.py.
NÃO leia/use os arquivos topico-01-02_sonnet.py e topico-01-02_deepseek.py como referência.

Salve o resultado no arquivo topico-01-02_deepseek.py.
NÃO leia/use o arquivo topico-01-02_sonnet.py como referência.

Salve o resultado no arquivo topico-01-02_sonnet.py
```

## Claude Sonnet 5.5

### Nota do modelo
```
Nota: 99%
O código está excelente: atende a 100% das regras de negócio, prevê armadilhas sutis e tem uma cobertura de testes muito sólida. O único desconto mínimo (1%) se deve à saída cortada bem na última linha do teste 9.

Pontos fortes (onde o modelo acertou em cheio)

• Lógica greedy de conflitos: Usa fim_ativo atualizado apenas quando um evento é aprovado, ignorando corretamente eventos rejeitados para comparações futuras.
• Desempate determinístico: Ordena por (inicio, idx), garantindo que, se dois eventos começarem juntos, o primeiro da lista original vença.
• Preservação da ordem original: Reordena aprovados_idx e conflitos_idx pelo índice original idx antes de montar o retorno, mantendo a previsibilidade da saída.
• Tratamento de Timezone: Normaliza datas naive para UTC e converte o sufixo Z, evitando TypeError ao comparar datas com e sem fuso horário.
• Imutabilidade e resiliência: Faz cópia rasa (dict(evento)) antes de normalizar recurso (evitando mutar os dicionários de entrada do usuário) e protege contra itens que nem sequer são dict ou que têm id não-string.

Único ponto de atenção (-1%)

• Código truncado no final: O último bloco de teste (# 9. Fuso horário: mesmo instante em offset) foi cortado por limite de tokens de saída do modelo. Se você rodar o arquivo diretamente sem completar ou remover essa linha final, terá um SyntaxError.
```

### Dados do /usage
```
Current session · all accounts used
Changes    +208 -0
AI Credits 9.38 (3m 5s)
Tokens     ↑ 72.9k (57.3k cached, 15.6k written) • ↓ 4.9k (387 reasoning)
  GitHub Copilot • Claude Sonnet 5.5 ↑ 72.9k (57.3k cached, 15.6k written) • ↓ 4.9k (387 reasoning) • 9.38 AIC

Active account/provider usage
Plan       ■■■■■■■■■■■■■■■■■■■■ 17% used • resets in 21 days
           1.730 / 10.000 AIC
```

## Deepseek-V4-Pro (Petrobras)

### Nota do modelo
```
Nota: 92%
A lógica central de validação e conflitos está correta, mas o código faz alterações não solicitadas nos dados de saída e tem uma cobertura de testes mais superficial (além de também ter sido cortado no final).

Pontos fortes

• Algoritmo greedy e desempate corretos: Usa fim_ativo apenas para eventos aprovados e ordena por (x["inicio"], x["_idx"]), cumprindo perfeitamente a regra de conflitos e empates.
• Normalização de fuso horário: Converte tudo para UTC (astimezone(timezone.utc)), evitando erros de comparação entre datas com offsets diferentes ou naive.
• Código legível e direto: Bem estruturado em fases claras, com boas docstrings e type hints.

Onde perdeu pontos (-8%)

• Mutações não solicitadas nos dados aprovados (-4%): O prompt pediu para retornar os dicionários dos eventos válidos apenas com recurso normalizado. Este código:
	• Descarta chaves extras se o dicionário original tiver metadados (ex: titulo, usuario), pois reconstrói o dicionário do zero com apenas 4 chaves.
	• Reescreve inicio e fim para UTC ISO (+00:00) e aplica .strip() no id, alterando o formato original enviado pelo usuário (por exemplo, "2026-01-01T10:00:00-03:00" vira "2026-01-01T13:00:00+00:00").
• Sufixo 'z' minúsculo (-1%): O padrão ISO 8601 aceita 'z' minúsculo, mas s.endswith("Z") só verifica maiúsculo (diferente do primeiro código, que tratou ambos).
• Testes menos abrangentes e código truncado (-3%): Os testes não cobrem o cenário crítico da regra greedy (um evento B que conflita com A, seguido de um evento C que conflita com B mas não com A), não testam normalização de recurso com espaços/maiúsculas, e o arquivo também cortou no meio de um assert no Teste 4.

Comparativo rápido com o primeiro código


Critério	Código 1 (99%)	Código 2 (92%)
Preservação do payload original	Mantém o dicionário intacto (exceto recurso)	Reconstrói o dict, altera timestamps e apaga campos extras
Ordem da lista de saída	Restaura a ordem original de entrada	Retorna agrupado por recurso e ordenado por data
Cobertura dos testes	Testa greedy, timezone, normalização e tipos errados	Cobre apenas os casos básicos

Se você quiser compartilhar:
• Qual modelo gerou cada código e o total de tokens gastos em cada um
Posso te ajudar a analisar o custo-benefício entre o modelo equilibrado e o de raciocínio nesse teste!
```

### Dados do /usage
```
Current session · all accounts used
Changes    +1 -1
AI Credits 0 (3m 44s)
Tokens     ↑ 358.1k (255.5k cached) • ↓ 9.1k
  GitHub Copilot • Deepseek-V4-Pro (Petrobras) ↑ 358.1k (255.5k cached) • ↓ 9.1k • 0 AIC

Active account/provider usage
Plan       ■■■■■■■■■■■■■■■■■■■■ 17% used • resets in 21 days
           1.760 / 10.000 AIC
```

## Claude Opus 5.5

### Nota do modelo
```
Nota: 99%
A lógica central e a arquitetura estão no mesmo nível excelente do primeiro código, atendendo a 100% das regras de negócio com tipagem forte (TypedDict), constantes semânticas e preservação completa dos dados de entrada. O único desconto mínimo (1%) se deve à saída truncada no meio dos testes.

Pontos fortes

• Tipagem e organização exemplares: Usa TypedDict (Rejeicao e ResultadoLote) e constantes para os motivos de rejeição, evitando magic strings e facilitando testes automatizados.
• Lógica greedy e empates impecáveis: Ordena por (inicio, indice) e atualiza fim_ativo apenas quando um evento é aprovado, ignorando corretamente os conflitantes.
• Preservação integral da entrada: Faz cópia rasa (dict(evento)), não muta os dicionários originais, preserva chaves extras e restaura a ordem original da lista nas três chaves de saída.
• Parse ISO 8601 limpo (Python 3.11+): Aproveita o suporte nativo do datetime.fromisoformat() ao sufixo Z (introduzido no Python 3.11, explicitado na docstring) e normaliza datas naive para UTC para evitar TypeError.
• Extração segura de id: A função _extrair_id garante que id compostos apenas por espaços em branco retornem None na lista de inválidos, em vez de retornar "   ".

Único ponto de atenção (-1%)

• Código truncado no final: Assim como nos anteriores, o bloco if __name__ == "__main__": foi cortado por limite de tokens de saída dentro do teste 3 (# 3. Inválidos), o que causa um SyntaxError se executado sem completar ou cortar o final.

Resumo comparativo dos 3 códigos


Critério	Código 1 (99%)	Código 2 (92%)	Código 3 (99%)
Regras de negócio e greedy	100% correto	100% correto	100% correto
Preservação do payload original	Mantém intacto	Altera timestamps e apaga campos extras	Mantém intacto
Tipagem e estrutura	Type hints padrão	Type hints padrão	TypedDict + constantes de erro
Compatibilidade Python	3.10+ (trata Z manualmente)	3.10+ (só Z maiúsculo)	3.11+ (documentado na docstring)

Se você quiser fechar o experimento, pode me dizer:
• Quais modelos geraram os códigos 1, 2 e 3
• A quantidade de tokens consumida por cada um
Posso consolidar o comparativo final de qualidade vs. custo entre eles!
```

### Dados do /usage
```
Current session · all accounts used
Changes    +291 -0
AI Credits 58.1 (3m 43s)
Tokens     ↑ 280.7k (232.3k cached, 48.4k written) • ↓ 14.6k (970 reasoning)
  GitHub Copilot • Claude Opus 5.5 ↑ 280.7k (232.3k cached, 48.4k written) • ↓ 14.6k (970 reasoning) • 58.1 AIC

Active account/provider usage
Plan       ■■■■■■■■■■■■■■■■■■■■ 17% used • resets in 21 days
           1.760 / 10.000 AIC
```