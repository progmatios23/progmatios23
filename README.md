<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./imgs/banner-dark.svg">
  <img src="./imgs/banner-light.svg" alt="progmatios23 — sites, automações e integrações" width="100%">
</picture>

Sites, automações e integrações para quem precisa parar de copiar dado entre painel, planilha e WhatsApp. Entrego com checklist de teste e um README que separa o que roda com mock do que exige token real.

<img src="./imgs/divider.svg" alt="" width="100%">

## O que entrego

**Sites e landing pages** — HTML/CSS/JS sem framework quando a página não pede CMS, formulário com validação, SEO on-page e deploy estático. Confiro em 360 px e 1440 px, navegação por teclado e contraste AA.

**Automação e integrações** — sync de preço e estoque, webhook assinado, bot de WhatsApp ou Telegram e fluxo n8n. CLI com log e `--dry-run` quando o dado é sensível; teste com mock, sem token.

**APIs e painéis internos** — FastAPI, banco, contrato OpenAPI e painel para ver o que rodou. Entrego com log de execução e checklist do que foi testado.

<img src="./imgs/divider.svg" alt="" width="100%">

## Projetos em destaque

Seis repositórios públicos com CI verde. A suíte roda com `pytest` sem token, com OAuth2 e HMAC mockados.

**[booking-platform](https://github.com/progmatios23/booking-platform)** [![CI](https://github.com/progmatios23/booking-platform/actions/workflows/ci.yml/badge.svg)](https://github.com/progmatios23/booking-platform/actions/workflows/ci.yml)
Conflito de horário resolvido no SQL, fuso IANA, Google Calendar por OAuth2 opcional e feed ICS quando não há credencial.
`Python · FastAPI · SQLite` — 71 testes

**[integration-shopee](https://github.com/progmatios23/integration-shopee)** [![CI](https://github.com/progmatios23/integration-shopee/actions/workflows/ci.yml/badge.svg)](https://github.com/progmatios23/integration-shopee/actions/workflows/ci.yml)
Assinatura HMAC na ordem oficial da API v2, refresh do access token que vence em 4 horas e sync de preço/estoque por SKU com push de pedido deduplicado.
`Python · FastAPI · httpx · respx` — 73 testes

**[chatbot-whatsapp-cloud](https://github.com/progmatios23/chatbot-whatsapp-cloud)** [![CI](https://github.com/progmatios23/chatbot-whatsapp-cloud/actions/workflows/ci.yml/badge.svg)](https://github.com/progmatios23/chatbot-whatsapp-cloud/actions/workflows/ci.yml)
`hub.challenge`, HMAC do corpo bruto, roteador de mensagens e fila em disco com retry: o evento não se perde quando o envio falha.
`Python · FastAPI · WhatsApp Cloud API` — 26 testes

**[integration-mercado-livre](https://github.com/progmatios23/integration-mercado-livre)** [![CI](https://github.com/progmatios23/integration-mercado-livre/actions/workflows/ci.yml/badge.svg)](https://github.com/progmatios23/integration-mercado-livre/actions/workflows/ci.yml)
OAuth2 code + refresh, resolução SKU → anúncio, escrita de preço e estoque e webhook que relê o item antes de aplicar no catálogo local.
`Python · FastAPI · httpx · respx` — 26 testes

**[automation-n8n-flows](https://github.com/progmatios23/automation-n8n-flows)** [![CI](https://github.com/progmatios23/automation-n8n-flows/actions/workflows/ci.yml/badge.svg)](https://github.com/progmatios23/automation-n8n-flows/actions/workflows/ci.yml)
Três workflows importáveis sem credencial embutida e um validador que barra nó órfão, webhook sem `path` e expressão quebrada antes do import.
`n8n · Python · Google Sheets/Slack` — 80 testes

**[webhook-toolkit](https://github.com/progmatios23/webhook-toolkit)** [![CI](https://github.com/progmatios23/webhook-toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/progmatios23/webhook-toolkit/actions/workflows/ci.yml)
HMAC SHA-256, janela contra replay, idempotência em SQLite e retry com backoff. É a base que uso nos outros webhooks, sem dependência de framework.
`Python · SQLite` — 43 testes

### Demos para abrir no celular

- **[Landing page: Clínica Horizonte](https://progmatios23.github.io/demo-landing-clinica/)**. Formulário validado com máscara de WhatsApp, FAQ e layout de 360 px a 1440 px.
- **[Site institucional: Ferraz Arquitetura](https://progmatios23.github.io/demo-site-institucional/)**. Tema claro/escuro persistido, menu mobile acessível e processo em 4 etapas.
- **[Painel de Operações](https://progmatios23.github.io/demo-dashboard-operacoes/)**. 4 indicadores, gráfico em canvas, busca, filtro, ordenação e CSV; dados mock.
- **[Loja: Vila Café](https://progmatios23.github.io/demo-checkout-ecommerce/)**. Carrinho persistente, frete grátis acima de R$ 120 e checkout simulado.
- **[API de webhook assinado](https://github.com/progmatios23/demo-api-automacao)**. HMAC, janela de 5 minutos, deduplicação por `event_id` e resposta 202 sem segurar o request. `FastAPI` com suíte que roda sem token.

<img src="./imgs/divider.svg" alt="" width="100%">

## Como trabalho

1. **Escopo escrito.** Leio o fluxo atual e devolvo proposta com etapas numeradas, o que não está incluso, critério de teste e prazo em dias úteis.
2. **Acesso de teste.** Conta sandbox ou amostra dos dados. Sem isso, entrego com mock e a validação real fica com você.
3. **Entrega verificável.** Branch ou staging com README, suíte de teste e checklist do que foi conferido em 360 px, desktop e log.
4. **Handoff.** Código, variáveis documentadas, deploy e repasse curto. Dados de cliente e repositório privado ficam fora do GitHub público.

## Stack

- **Web:** HTML5, CSS3, JavaScript e TypeScript; sem framework quando a página não pede.
- **Back-end:** Python (FastAPI, httpx, pytest), Node.
- **Dados:** PostgreSQL, SQLite.
- **Integrações:** OAuth2, HMAC SHA-256, webhook com retry e idempotência, WhatsApp Cloud API, Mercado Livre, Shopee, Telegram, Google Sheets/Calendar, n8n.
- **Infra:** Docker, GitHub Actions, GitHub Pages.

<img src="./imgs/divider.svg" alt="" width="100%">

## Contato

Abra uma issue com quatro linhas: objetivo, fluxo atual, acessos que você pode fornecer e prazo desejado. Devolvo escopo em etapas, o que não está incluso, como testo e o prazo em dias úteis. Issue é o canal — fica registrado e você acompanha o histórico. Não começo sem acesso de teste e escopo aprovado.

**[Abrir issue de orçamento](https://github.com/progmatios23/webhook-toolkit/issues/new?title=Or%C3%A7amento&body=Objetivo%3A%0A%0AFluxo%20atual%3A%0A%0AAcessos%20que%20posso%20fornecer%3A%0A%0APrazo%20desejado%3A%0A)**

<img src="./imgs/divider.svg" alt="" width="100%">

## Kernel e engenharia reversa

Também trabalho com kernel Windows e análise binária. Os projetos públicos:

- **[NEWKM](https://github.com/progmatios23/NEWKM)** — driver WDM/KMDF com mapeamento manual via kdmapper, manipulação de PTE e CR3, call stack spoofing.
- **[street-decrepytor](https://github.com/progmatios23/street-decrepytor)** — debugger e dumper de processo em Rust/Python, emulação Unicorn e disassembly.
- **[lfi-traversal-lab](https://github.com/progmatios23/lfi-traversal-lab)** — estudo de LFI e path traversal, com canonicalização como defesa.
- **[oh-my-pi-rs](https://github.com/progmatios23/oh-my-pi-rs)** — binário estático em Rust, sem runtime Node.

Ferramentas: C, C++20, Rust, x86_64 ASM, IDA Pro, x64dbg e Ghidra.
