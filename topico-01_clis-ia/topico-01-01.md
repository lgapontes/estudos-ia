# Comparar modelos

Explicação do arquivo topico-01-01.py

## Comparativo dos modelos

| Modelo | Qualidade | Tokens entrada (cache) | Tokens saída | AI Credits | Tempo | AIC por ponto de qualidade | Vale a pena? |
|---|---|---|---|---|---|---|---|
| Claude Sonnet 5.5 | 98% | 67,7k (33,4k cached, 34,3k written) | 408 | 9,32 | 3m 44s | ~0,095 | **Sim** – melhor custo-benefício entre os modelos pagos; resposta completa e precisa. |
| Deepseek-V4-Pro (Petrobras) | 88% | 57,4k (28,2k cached) | 262 | 0 | 4m 15s | 0 | **Sim, para tarefas simples** – gratuito em AIC, mas omite o `TypeError` e os testes; resposta mais rasa. |
| Claude Opus 5.5 | 99% | 66,9k (33,0k cached, 33,9k written) | 494 (61 reasoning) | 18,58 | 2m 18s | ~0,188 | **Não, para esta tarefa** – apenas 1 p.p. melhor que o Sonnet por ~2x o custo; é o mais rápido e traz as limitações (formato único, fuso horário). |

**Conclusão:** o consumo de tokens de entrada é parecido nos três (~57k–68k, dominado pelo contexto da sessão); a diferença de custo vem do preço do modelo. Para tarefas simples como esta, use Sonnet 5.5 (ou Deepseek se o custo for a prioridade); reserve o Opus 5.5 para casos que exijam análise mais profunda.

**O que é AIC?**
AIC significa AI Credits (créditos de IA do GitHub Copilot). É a unidade que o Copilot usa para medir o consumo da sua cota de uso dos modelos.

• Cada modelo gasta uma quantidade diferente por requisição, conforme o preço dele. Por isso o Opus 5.5 gastou 18,58 AIC e o Sonnet 5.5 gastou 9,32 AIC.
• No /usage, o plano aparece como 1.700 / 10.000 AIC (17% usado), com renovação em 21 dias.
• O Deepseek-V4-Pro (Petrobras) aparece com 0 AIC. Ele é um modelo hospedado pela Petrobras e, pelo que o /usage mostra, não consome a cota do plano.

## Claude Sonnet 5.5

A qualidade dessa explicação é de 98%.

### Resposta do modelo
```
O arquivo define a função comparar_datas, que compara duas datas e retorna uma frase dizendo se a primeira é maior, menor ou igual à segunda.

• Entradas aceitas: strings, date ou datetime. As strings usam por padrão o formato DD/MM/AAAA, e você pode passar outro formato pelo parâmetro formato.
• Normalização: a função converte tudo para datetime. Um date vira datetime à meia-noite. Se o tipo não for um desses três, ela lança TypeError.
• Testes: o bloco if __name__ == "__main__": roda cinco exemplos com print. Eles cobrem os casos maior, menor e igual, a mistura de date com datetime e o uso de data com hora.
```

### Dados do /usage
```
Current session · all accounts used
Changes    +0 -0
AI Credits 9.32 (3m 44s)
Tokens     ↑ 67.7k (33.4k cached, 34.3k written) • ↓ 408
  GitHub Copilot • Claude Sonnet 5.5 ↑ 67.7k (33.4k cached, 34.3k written) • ↓ 408 • 9.32 AIC

Active account/provider usage
Plan       ■■■■■■■■■■■■■■■■■■■■ 16% used • resets in 21 days
           1.690 / 10.000 AIC
```

## Deepseek-V4-Pro (Petrobras)

A qualidade dessa resposta é de 88%.

### Resposta do modelo
```
Esse código é um comparador de datas em Python. A função comparar_datas() recebe duas datas (em formato string, date ou datetime) e retorna uma string indicando se a primeira é maior, menor ou igual à segunda.

Funcionalidades principais:

• Aceita strings no formato brasileiro (DD/MM/AAAA) por padrão, com opção de formato customizado (ex.: DD/MM/AAAA HH:MM:SS).
• Aceita também objetos date e datetime do Python diretamente.
• Normaliza todos os tipos para datetime internamente e faz a comparação.

É um exercício didático de um tópico sobre CLIs de IA — um exemplo simples de função utilitária com tipagem, docstring e testes embutidos no bloco if __name__ == "__main__".
```

### Dados do /usage
```
Current session · all accounts used
Changes    +0 -0
AI Credits 0 (4m 15s)
Tokens     ↑ 57.4k (28.2k cached) • ↓ 262
  GitHub Copilot • Deepseek-V4-Pro (Petrobras) ↑ 57.4k (28.2k cached) • ↓ 262 • 0 AIC

Active account/provider usage
Plan       ■■■■■■■■■■■■■■■■■■■■ 17% used • resets in 21 days
           1.700 / 10.000 AIC
```

## Claude Opus 5.5

### Resposta do modelo
```
O script define a função comparar_datas, que compara duas datas e retorna uma frase em português dizendo se a primeira é maior, menor ou igual à segunda.

Como funciona:

• Aceita como entrada str, date ou datetime, e pode misturar os tipos.
• A função interna _normalizar converte tudo para datetime:
  • Strings são lidas com o formato informado. O padrão é o brasileiro, %d/%m/%Y.
  • Um date vira datetime à meia-noite.
• Depois compara os dois valores com > e <.

Bloco __main__: contém 5 exemplos de uso: strings no formato DD/MM/AAAA, objetos date e datetime misturados e um formato personalizado com horas.

Limitações:

• O mesmo formato vale para as duas strings.
• Comparar um datetime com fuso horário e outro sem fuso gera TypeError.
```

### Dados do /usage
```
A qualidade dessa resposta é de 99%.

Current session · all accounts used
Changes    +0 -0
AI Credits 18.58 (2m 18s)
Tokens     ↑ 66.9k (33.0k cached, 33.9k written) • ↓ 494 (61 reasoning)
  GitHub Copilot • Claude Opus 5.5 ↑ 66.9k (33.0k cached, 33.9k written) • ↓ 494 (61 reasoning) • 18.58 AIC

Active account/provider usage
Plan       ■■■■■■■■■■■■■■■■■■■■ 17% used • resets in 21 days
           1.700 / 10.000 AIC
```