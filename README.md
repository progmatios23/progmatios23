```text
                                                 [RING-0]
                                                 .---.
                                                 |CPU|--> [PML4]
                                                 '---'      |
                                                            v
   ____  ____   ___   ____ __  __    _  _____ ___   [PHYS_ADDR]
  |  _ \|  _ \ / _ \ / ___|  \/  |  / \|_   _|_ _|      |
  | |_) | |_) | | | | |  _| |\/| | / _ \ | |  | |       v
  |  __/|  _ <| |_| | |_| | |  | |/ ___ \| |  | |   [PAGE_FAULT: 0]
  |_|   |_| \_\___/ \____|_|  |_/_/   \_\_| |___|   [CR3: LOADED]

 .-----------------------------------------------------------------------------.
 | (x) (-) (+)                     ~/kernel_space.sys                          |
 |-----------------------------------------------------------------------------|
 |                                                                             |
 | Systems & Low-Level Software Engineer from Brazil.                          |
 |                                                                             |
 | Focus: Windows Kernel Drivers (WDM / KMDF), x64 Virtual Memory,             |
 | PTE Manipulation, Hypervisor Interfaces, Process Internals, Reverse         |
 | Engineering, and High-Throughput Native Systems in C, C++ and Rust.         |
 |                                                                             |
 | Delivery: kernel/RE work and also web, integrations and automation.         |
 |                                                                             |
 | "Ring 0 over Ring 3. Native performance over abstractions."                 |
 | -@progmatios23                                                              |
 |                                                                             |
 '-----------------------------------------------------------------------------'
```

<p><img src="./imgs/headings/stack.svg" alt="01 Stack" width="180" height="44"></p>

<p>
  <img src="./imgs/icons/lang-c.svg" alt="C" title="C" width="60" height="60"
  ><img src="./imgs/icons/lang-cpp.svg" alt="C++" title="C++" width="60" height="60"
  ><img src="./imgs/icons/lang-rust.svg" alt="Rust" title="Rust" width="60" height="60"
  ><img src="./imgs/icons/lang-asm.svg" alt="ASM" title="x86_64 ASM" width="60" height="60"
  ><img src="./imgs/icons/lang-kernel.svg" alt="Ring 0 Kernel" title="Windows Kernel" width="60" height="60"
  ><img src="./imgs/icons/lang-re.svg" alt="Reverse Engineering" title="Reverse Engineering" width="60" height="60"
  ><img src="./imgs/icons/lang-linux.svg" alt="Linux" title="Linux POSIX" width="60" height="60"
  ><img src="./imgs/icons/lang-python.svg" alt="Python" title="Python Tooling" width="60" height="60">
</p>

<p><img src="./imgs/headings/projects.svg" alt="02 Repositories" width="240" height="44"></p>

| Repository | Domain | Language | Architecture & Features |
| :--- | :--- | :--- | :--- |
| **[NEWKM](https://github.com/progmatios23/NEWKM)** | Windows Kernel Driver | `C++` / `C` | WDM, manual mapping via kdmapper, PTE manipulation, CR3 traversal, synthetic call stack spoofing |
| **[street-decrepytor](https://github.com/progmatios23/street-decrepytor)** | Reverse Engineering Suite | `Rust` / `Python` | Native Rust debugger engine, process memory dumper, Unicorn engine emulation, binary disassembly |
| **[lfi-traversal-lab](https://github.com/progmatios23/lfi-traversal-lab)** | Systems Security Research | `Python` | Path traversal research, null-byte truncation breakdown, WAF evasion normalization, canonicalization defense |
| **[oh-my-pi-rs](https://github.com/progmatios23/oh-my-pi-rs)** | Native Systems Rework | `Rust` | Single static binary architecture, zero-Node runtime, minimal memory footprint |
| **[Street-decryter](https://github.com/progmatios23/Street-decryter)** | Disassembler & Debugger | `C++` | IDA-style listing, x64dbg-style engine, PE/ELF/Mach-O parsers, built-in MCP server |

<p><img src="./imgs/headings/kernel.svg" alt="03 Kernel / Internals" width="280" height="44"></p>

* **Kernel & Driver Development**
  * Windows Kernel Architecture (WDM / KMDF), manual mapping via vulnerable signed drivers (kdmapper).
  * x64 Virtual Memory Translation: Page Table Entry (PTE) modifications, CR3 directory base walking, direct physical RAM access.
  * Synthetic Call Stack Spoofing: evading kernel stack walking heuristics and anti-cheat thread inspection.
  * Driver Signature Enforcement (DSE) bypasses and kernel object manipulation (DKOM).

* **Reverse Engineering & Binary Analysis**
  * Dynamic debugging, static disassembly, and decompilation (IDA Pro, x64dbg, Ghidra).
  * Binary formats: PE32/PE32+, ELF64, Mach-O, section headers, relocations, export/import directory parsing.
  * Hooking methodologies: IAT/EAT patching, inline detours, hardware breakpoint routing, memory page guarding (`PAGE_GUARD`).

* **High-Throughput Systems Software**
  * Performance engineering in modern Rust and C++20 with zero-allocation models.
  * Network transport, socket multiplexing, and TLS fingerprint replication (BoringSSL, JA3/JA4).

<p><img src="./imgs/headings/freelance.svg" alt="04 Freelance" width="240" height="44"></p>

Além de kernel e engenharia reversa, atendo demanda de web e automação: landing
page que precisa converter, site institucional, painel interno e integração entre
sistemas que hoje são copiados à mão.

**O que entrego**

| Frente | Entrega | Como verifico |
| :--- | :--- | :--- |
| Sites e landing pages | HTML/CSS responsivo, formulário com validação, SEO on-page, deploy estático | 360 px e 1440 px, navegação por teclado, Lighthouse |
| Automação | CLI ou script que substitui a planilha manual, com log e `--dry-run` | execução em cópia dos dados, diff antes/depois |
| Integrações | OAuth2, webhook assinado, fila com retry, WhatsApp, Telegram, Google Sheets | `pytest` com mock: a suíte roda sem token |
| APIs e painéis | FastAPI, banco, endpoints documentados, painel de operação | contrato OpenAPI e teste de carga curto |

**Integrações com código público**

| Repositório | Integração | O que está implementado |
| :--- | :--- | :--- |
| **[integration-mercado-livre](https://github.com/progmatios23/integration-mercado-livre)** | Mercado Livre | OAuth2 code + refresh, sync de preço/estoque por SKU, webhook FastAPI, 26 testes com `respx` |
| **[integration-shopee](https://github.com/progmatios23/integration-shopee)** | Shopee Open Platform | assinatura HMAC da API v2, refresh de access token em 4h, preço/estoque por SKU, push de pedido com deduplicação, 73 testes |
| **[chatbot-whatsapp-cloud](https://github.com/progmatios23/chatbot-whatsapp-cloud)** | WhatsApp Cloud API | `hub.challenge`, HMAC do corpo bruto, roteador de mensagens, fila JSONL com retry, 26 testes |
| **[integration-telegram-sheets](https://github.com/progmatios23/integration-telegram-sheets)** | Telegram + Google Sheets | bot em polling ou webhook, parsing de pedido, append via service account, 36 testes |
| **[automation-n8n-flows](https://github.com/progmatios23/automation-n8n-flows)** | n8n + WhatsApp/Sheets/CRM | três workflows importáveis (lead, pedido pago, relatório diário), validador que barra nó órfão e credencial embutida, 80 testes |
| **[booking-platform](https://github.com/progmatios23/booking-platform)** | Agenda + Google Calendar | grade de slots por fuso, conflito em SQL atômico, cancelamento, OAuth2 com mock, ICS RFC 5545, 71 testes |
| **[webhook-toolkit](https://github.com/progmatios23/webhook-toolkit)** | Base para qualquer webhook | HMAC SHA-256, janela de tempo, idempotência SQLite, backoff, helpers FastAPI/Flask, 43 testes |

Nestes sete repositórios o `pytest` roda sem credencial: HMAC, OAuth2, refresh de
token e webhook estão implementados com mock e cada README diz qual parte exige
token real para funcionar.

**Demos de web**

- **[Landing page — Clínica Horizonte](https://progmatios23.github.io/demo-landing-clinica/)**:
  captação com formulário validado, máscara de WhatsApp, FAQ e layout de 360 px a 1440 px.
- **[Site institucional — Ferraz Arquitetura](https://progmatios23.github.io/demo-site-institucional/)**:
  layout editorial, tema claro/escuro persistido e menu mobile acessível.
- **[Painel de Operações](https://progmatios23.github.io/demo-dashboard-operacoes/)**:
  4 indicadores, gráfico em canvas, busca, filtro, ordenação e exportação CSV.
- **[Loja demo — Vila Café](https://progmatios23.github.io/demo-checkout-ecommerce/)**:
  catálogo, carrinho persistente, frete grátis e checkout simulado.
- **[API + automação — webhook assinado](https://github.com/progmatios23/demo-api-automacao)**:
  recebe evento com HMAC, valida janela de tempo, evita duplicidade e responde 202.

**Stack** — Python (FastAPI, httpx, pytest), JavaScript/TypeScript, HTML/CSS,
PostgreSQL/SQLite, Docker e GitHub Actions. Se o projeto já existe em outra stack,
adapto o que está lá em vez de reescrever.

**Como contratar** — abra uma issue em qualquer repositório com objetivo, fluxo
atual, acessos que você pode fornecer e prazo desejado. Respondo com escopo em
etapas numeradas, o que não está incluso, como testo e o prazo em dias úteis. Não
começo sem acesso de teste e escopo aprovado. Repositório privado e dados de
cliente ficam fora do GitHub público.

<p><img src="./imgs/headings/contact.svg" alt="05 Connect" width="200" height="44"></p>
Add Me>  " ejog710kj "|usario discord -

<p>
  <a href="https://github.com/progmatios23"><img src="./imgs/icons/icon-git.svg" alt="GitHub: @progmatios23" title="GitHub: @progmatios23" width="60" height="60"></a>
</p>

```text
 progmatios23@ntoskrnl ~ % exit
 logout
 Saving ring0 session... completed.

 [Process completed]▌
```
