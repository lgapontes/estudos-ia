# Configurar leitura e escrita automática no GitHub Copilot CLI

Para permitir que o GitHub Copilot CLI leia e altere arquivos automaticamente sem pedir confirmação a cada passo, você pode configurar as permissões diretamente na inicialização, dentro de uma sessão ativa ou de forma persistente.

Por padrão, a leitura de arquivos dentro do diretório atual já é automática, mas a escrita/edição exige permissão. Veja as formas de automatizar isso:

---

### 1. Apenas para leitura e escrita de arquivos (Recomendado)

Se você quer automatizar apenas a criação e edição de arquivos, mas ainda quer aprovar comandos de terminal (`shell`), inicie a CLI com a flag `--allow-tool`:

```bash
copilot --allow-tool=write
```

* **Para restringir a uma pasta específica:** use `copilot --allow-tool='write(src/**)'`.
* **Para permitir também comandos Git sem perguntar:** combine as regras, como em `copilot --allow-tool=write --allow-tool='shell(git:*)'`.

---

### 2. Aprovação total para a sessão (Modo YOLO)

Se você está em um repositório controlado e quer liberar leitura, escrita, caminhos externos e comandos de terminal sem nenhuma interrupção, inicie com `--allow-all` (ou seu apelido `--yolo`):

```bash
copilot --allow-all
```
*(Ou `copilot --yolo`)*

Para deixar isso ativo por padrão no seu terminal sem precisar digitar a flag toda vez, defina a variável de ambiente no seu perfil do PowerShell ou terminal:

* **Windows (PowerShell):** `$env:COPILOT_ALLOW_ALL = "true"`
* **Linux/macOS:** `export COPILOT_ALLOW_ALL=true`

---

### 3. Durante uma sessão interativa já aberta

Se você já iniciou o `copilot` normalmente e quer mudar o comportamento na hora:

* **Comando de permissões:** Digite `/permissions allow-all` no chat para liberar todas as ferramentas na sessão atual (ou `/permissions assisted` para que o próprio modelo aprove automaticamente ações consideradas seguras).
* **Aprovação permanente por diretório:** Quando o Copilot pedir permissão para editar um arquivo pela primeira vez, escolha a opção de **aprovar sempre para este diretório/sessão**. O Copilot salva essa preferência no arquivo `~/.copilot/permissions-config.json` para os próximos usos naquela pasta.
* **Modo Autopilot:** Pressione `Shift + Tab` até ativar o modo **Autopilot** (ou digite `/autopilot`). Ele perguntará como lidar com permissões e permitirá habilitar tudo de uma vez para executar tarefas completas sem pausas.

---

### Dica de segurança

Mesmo usando `--allow-all`, regras explícitas de bloqueio sempre têm prioridade. Se quiser automatizar tudo, mas impedir que o agente faça `git push` ou apague pastas sozinho, combine as flags:

```bash
copilot --allow-all --deny-tool='shell(git push)' --deny-tool='shell(rm:*)'
```

Mais detalhes sobre regras e filtros estão na [documentação oficial de permissões do GitHub Copilot CLI](https://github.com).
