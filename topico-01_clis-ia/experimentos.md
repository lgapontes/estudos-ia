# Taferas rodadas em cada CLI

## GitHub Copilot CLI 

### Ver uso do contexto
```
/context
```

### Resumir conversa (economiza tokens)
```
/compact
```

### Pedir alteração de com DIFF

Dicas:

* Cite o arquivo e a função exata.
* Diga explicitamente "só o diff" e "não altere o resto".
* Para aplicar o patch, salve a resposta em mudanca.patch e rode git apply mudanca.patch.

Exemplo:
```
Me dê um exemplo de prompt que pede alteração de um arquivo com diff
Exemplo de prompt:

No arquivo src/services/eventoService.js, a função registrarEvento não valida se a data é nula. Adicione essa validação, lançando um erro com a mensagem "Data obrigatória".

Responda apenas com o diff (formato unified diff), sem reescrever o arquivo inteiro e sem explicações longas. Não altere outras partes do arquivo.
```

## Claude Code
```
```

## OpenAI Codex CLI
```
```