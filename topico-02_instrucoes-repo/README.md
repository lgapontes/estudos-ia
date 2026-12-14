# Topico 02 - Instrucoes persistentes

## Comandos para verificar se o Git está ignorando um arquivo
```
git check-ignore -v backend\.env
```

Ele vai exibir a linha do .gitignore que faz ignorar o arquivo

```
C:\dev\repositories\estudos-ia\topico-02_instrucoes-repo\modelo>git check-ignore -v backend\.env
.gitignore:153:.env     "backend\\.env"
```

## Ponto de restauração no Git

### Criar um ponto de restauração
```
git add .
git commit -m "Ponto de restauração: antes da refatoração"
git tag -a v1.0-seguro -m "Versão estável antes de mudanças"
```

### Descartar alterações não commitadas em arquivos e voltar ao último commit

Desfaz alterações em arquivos versionados:
```
git restore .
```

Lista os arquivos novos que seriam apagados; se a lista estiver correta, repita sem o -n
```
git clean -fd -n .
```

## Algumas boas práticas em Python

### Funções com type hints e docstring curta em português.

Isso é uma instrução (muito comum em prompts para IA ou padrões de código em Python) pedindo que as funções sejam escritas com indicações de tipos nos parâmetros/retorno e com uma documentação resumida no idioma português.

Veja o que cada parte significa na prática:
- Funções com type hints: indicar o tipo esperado de cada argumento e do valor de retorno usando a sintaxe de anotações de tipo (ex.: def somar(a: int, b: int) -> int:). Isso ajuda no autocomplete do editor e em ferramentas de checagem estática (como mypy ou pyright), sem travar a execução em tempo de rodar.
- Docstring curta em português: incluir uma string de documentação logo abaixo da assinatura da função ("""..."""), escrita em português, explicando de forma direta o que a função faz, seus parâmetros e o retorno — sem enrolação ou seções gigantes.

Exemplo:
```
def calcular_desconto(valor: float, percentual: float) -> float:
    """Retorna o valor final após aplicar o percentual de desconto."""
    return valor * (1 - percentual / 100)
```