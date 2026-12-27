<a href="https://www.krrishkumar.me">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
  <img src="./assets/hero-dark.svg" width="100%" alt="Krrish Kumar, Backend and AI Engineer. I build the systems behind intelligent products. Status: Parivar AI being redeployed, 9 npm packages shipped, RAG in progress. Open to backend and AI roles." />
</picture>
</a>

<p align="center">
  <kbd><a href="https://www.krrishkumar.me">&nbsp;Portfolio&nbsp;</a></kbd>&nbsp;
  <kbd><a href="https://www.krrishkumar.me/resume.pdf">&nbsp;Résumé&nbsp;</a></kbd>&nbsp;
  <kbd><a href="https://www.linkedin.com/in/krrishkumar125">&nbsp;LinkedIn&nbsp;</a></kbd>&nbsp;
  <kbd><a href="https://x.com/KrrishKumar2028">&nbsp;X&nbsp;</a></kbd>&nbsp;
  <kbd><a href="mailto:krrishkumar200803@gmail.com">&nbsp;Email&nbsp;</a></kbd>
</p>

<p align="center">
  I work on the layer users never see (APIs, queues, and the wiring between services) and ship AI on top of it.<br/>
  Co-founder of <a href="https://www.parivarai.in"><b>Parivar AI</b></a> (launched on Google Play, being redeployed) · 9 open-source npm packages · studying MIT 6.824 and DDIA.
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/stack-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/stack-light.svg" />
  <img src="./assets/stack-dark.svg" width="100%" alt="Stack. Production: Node.js, TypeScript, Express, Fastify, Redis, BullMQ, RabbitMQ, MongoDB, MySQL, Socket.IO, Docker, JWT, Zod, Microservices, LLM APIs. Hands-on: Python, FastAPI, RAG, Embeddings, Vector search, Tool calling, AWS EC2/S3, Nginx, Next.js, React." />
</picture>

## 01 · Selected work

<a href="https://www.parivarai.in">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/parivar-ai.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/parivar-ai-light.svg" />
  <img src="./assets/parivar-ai.svg" width="100%" alt="Parivar AI: launched on Google Play, being redeployed. An AI companion for Indian families: talk to Maa, Papa, or Dadi in Hindi, by chat or voice call. I built the Node.js backend; my co-founder built the Flutter app. Stack: Node.js, LLM APIs, text-to-speech, Flutter." />
</picture>
</a>

<a href="https://github.com/Krrishkumar125/AlgoForge-Backend">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/algoforge-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/algoforge-light.svg" />
  <img src="./assets/algoforge-dark.svg" width="100%" alt="AlgoForge: a LeetCode-style judge. Each submission runs in a fresh Docker container capped at 256 MB with a 2 second output timeout, in Python, Java or C++, and the verdict is pushed live over Socket.IO." />
</picture>
</a>

<a href="https://github.com/Krrishkumar125/RideWave-Real-Time-Ride-Matching-System">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/ridewave-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/ridewave-light.svg" />
  <img src="./assets/ridewave-dark.svg" width="100%" alt="RideWave: real-time ride matching. One GEORADIUS query finds every nearby driver; offers go only to addressed sockets, with zero broadcasts." />
</picture>
</a>

<a href="https://github.com/Krrishkumar125/Airline-Booking-Management-System">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/airline-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/airline-light.svg" />
  <img src="./assets/airline-dark.svg" width="100%" alt="Airline Booking System: five microservices, each owning its models and migrations; email is asynchronous via RabbitMQ so a booking never waits on it." />
</picture>
</a>

<sub>Numbers are properties of the code (service counts, sandbox limits, query shape), read from the source, not traffic or user figures. Links: <a href="https://play.google.com/store/apps/details?id=com.kindredAI.parivar_ai_app">Parivar AI on Google Play</a> · <a href="https://github.com/Krrishkumar125/AlgoForge-Backend">AlgoForge</a> · <a href="https://github.com/Krrishkumar125/RideWave-Real-Time-Ride-Matching-System">RideWave</a> · <a href="https://github.com/Krrishkumar125/Airline-Booking-Management-System">Airline Booking</a></sub>

## 02 · Under the hood

A composite of the systems above. Every solid block runs in at least one of them; the dashed one is in progress.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontFamily": "ui-monospace, SFMono-Regular, Menlo, monospace", "fontSize": "13px", "primaryColor": "#171716", "primaryTextColor": "#E7E5E4", "primaryBorderColor": "#3A3935", "lineColor": "#FB923C", "secondaryColor": "#1C1C1A", "tertiaryColor": "#1C1C1A"}}}%%
flowchart LR
  C(["Client<br/>app · browser"]) --> G["API Gateway<br/>auth · rate limit"]
  G --> A["Auth<br/>JWT · bcrypt"]
  G --> S["Services<br/>Node.js · TypeScript"]
  S --> DB[("MongoDB · MySQL")]
  S --> R[("Redis<br/>GEO · queues")]
  S --> Q[["Queue<br/>RabbitMQ · BullMQ"]]
  Q --> W["Workers<br/>email · sandboxed runs"]
  S --> AI["AI services<br/>LLM · voice · vision"]
  AI --> L["LLM APIs"]
  AI -.-> V[("Vector DB")]
```

<details>
  <summary><b>RideWave</b> · request path</summary>
  <br/>

  ```mermaid
  %%{init: {"theme": "base", "themeVariables": {"fontFamily": "ui-monospace, SFMono-Regular, Menlo, monospace", "fontSize": "13px", "actorBkg": "#171716", "actorBorder": "#3A3935", "actorTextColor": "#E7E5E4", "actorLineColor": "#57534E", "signalColor": "#FB923C", "signalTextColor": "#8A8580", "sequenceNumberColor": "#121211"}}}%%
  sequenceDiagram
    autonumber
    participant P as Passenger
    participant API as Express API
    participant R as Redis GEO
    participant S as Socket.IO
    participant D as Drivers
    P->>API: POST /booking (JWT)
    API->>API: compute fare, save booking as pending
    API->>R: GEORADIUS
    R-->>API: nearby driver IDs
    API->>S: emit newBooking to those sockets only
    S-->>D: ride offer
    D->>API: accept
    API->>S: withdraw offer from the other drivers
  ```
  *A monolith on purpose: one process was enough, so it stayed one.*
</details>

<details>
  <summary><b>Airline Booking</b> · request path</summary>
  <br/>

  ```mermaid
  %%{init: {"theme": "base", "themeVariables": {"fontFamily": "ui-monospace, SFMono-Regular, Menlo, monospace", "fontSize": "13px", "actorBkg": "#171716", "actorBorder": "#3A3935", "actorTextColor": "#E7E5E4", "actorLineColor": "#57534E", "signalColor": "#FB923C", "signalTextColor": "#8A8580", "sequenceNumberColor": "#121211"}}}%%
  sequenceDiagram
    autonumber
    participant C as Client
    participant G as API Gateway
    participant A as Auth Service
    participant B as Booking Service
    participant Q as RabbitMQ
    participant M as Reminder Service
    C->>G: request + x-access-token
    G->>A: verify JWT
    A-->>G: valid
    G->>B: forward (rate-limited)
    B->>B: reserve seats (Sequelize on MySQL)
    B->>Q: publish booking event
    B-->>C: respond immediately
    Q->>M: consume event
    M->>M: send email (Nodemailer)
  ```
  Related repos: [API Gateway](https://github.com/Krrishkumar125/API_GATEWAY) · [Auth Service](https://github.com/Krrishkumar125/Auth_Service)
</details>

<details>
  <summary><b>AlgoForge</b> · request path</summary>
  <br/>

  ```mermaid
  %%{init: {"theme": "base", "themeVariables": {"fontFamily": "ui-monospace, SFMono-Regular, Menlo, monospace", "fontSize": "13px", "actorBkg": "#171716", "actorBorder": "#3A3935", "actorTextColor": "#E7E5E4", "actorLineColor": "#57534E", "signalColor": "#FB923C", "signalTextColor": "#8A8580", "sequenceNumberColor": "#121211"}}}%%
  sequenceDiagram
    autonumber
    participant C as Client
    participant S as Submission Service
    participant Q as BullMQ (Redis)
    participant E as Evaluator
    participant D as Docker sandbox
    participant W as Socket Service
    C->>S: submit code
    S->>S: save as pending
    S->>Q: enqueue on SubmissionQueue
    Q->>E: job
    E->>D: fresh container per run (256 MB, 2 s)
    D-->>E: output
    E->>W: verdict
    W-->>C: pushed live, no polling
  ```
</details>

### More systems

| Project | What it is | Stack |
|:--|:--|:--|
| [Auth Service](https://github.com/Krrishkumar125/Auth_Service) | Sign-up and login service with secure tokens | Node.js · Express · MySQL |
| [API Gateway](https://github.com/Krrishkumar125/API_GATEWAY) | Front door for the airline services: rate limits and auth checks | Node.js · Express · http-proxy-middleware |

## 03 · Nine packages on npm

Small tools for problems I kept hitting in backend work. Versions below are live from npm. All on [npm](https://www.npmjs.com/~krrishkumar125).

<table>
<tr>
<td width="33%" valign="top">
<a href="https://github.com/Krrishkumar125/webhook-crash-lab">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/pkg-webhook-crash-lab-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/pkg-webhook-crash-lab-light.svg" />
  <img src="./assets/pkg-webhook-crash-lab-dark.svg" width="100%" alt="webhook-crash-lab: Crash-test webhook handlers with duplicate, concurrent, out-of-order and forged deliveries." />
</picture>
</a>
<br/>
<a href="https://www.npmjs.com/package/webhook-crash-lab"><img src="https://img.shields.io/npm/v/webhook-crash-lab?style=flat-square&color=FB923C&labelColor=1C1C1A&label=npm" alt="webhook-crash-lab version on npm" /></a>
</td>
<td width="33%" valign="top">
<a href="https://github.com/Krrishkumar125/webhook-crash-lab-mcp">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/pkg-webhook-crash-lab-mcp-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/pkg-webhook-crash-lab-mcp-light.svg" />
  <img src="./assets/pkg-webhook-crash-lab-mcp-dark.svg" width="100%" alt="webhook-crash-lab-mcp: MCP server that runs the crash lab from your editor and re-runs until the handler survives." />
</picture>
</a>
<br/>
<a href="https://www.npmjs.com/package/webhook-crash-lab-mcp"><img src="https://img.shields.io/npm/v/webhook-crash-lab-mcp?style=flat-square&color=FB923C&labelColor=1C1C1A&label=npm" alt="webhook-crash-lab-mcp version on npm" /></a>
</td>
<td width="33%" valign="top">
<a href="https://github.com/Krrishkumar125/secret-blast-radius">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/pkg-secret-blast-radius-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/pkg-secret-blast-radius-light.svg" />
  <img src="./assets/pkg-secret-blast-radius-dark.svg" width="100%" alt="secret-blast-radius: See which credentials a malicious npm install could steal, then get an ordered rotation plan." />
</picture>
</a>
<br/>
<a href="https://www.npmjs.com/package/secret-blast-radius"><img src="https://img.shields.io/npm/v/secret-blast-radius?style=flat-square&color=FB923C&labelColor=1C1C1A&label=npm" alt="secret-blast-radius version on npm" /></a>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://github.com/Krrishkumar125/claim-once">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/pkg-claim-once-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/pkg-claim-once-light.svg" />
  <img src="./assets/pkg-claim-once-dark.svg" width="100%" alt="claim-once: Run a side effect at most once per key across workers: leases, fencing tokens, in_doubt state." />
</picture>
</a>
<br/>
<a href="https://www.npmjs.com/package/claim-once"><img src="https://img.shields.io/npm/v/claim-once?style=flat-square&color=FB923C&labelColor=1C1C1A&label=npm" alt="claim-once version on npm" /></a>
</td>
<td width="33%" valign="top">
<a href="https://github.com/Krrishkumar125/llm-pacer">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/pkg-llm-pacer-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/pkg-llm-pacer-light.svg" />
  <img src="./assets/pkg-llm-pacer-dark.svg" width="100%" alt="llm-pacer: One shared RPM, TPM and concurrency budget for LLM API calls across every worker." />
</picture>
</a>
<br/>
<a href="https://www.npmjs.com/package/llm-pacer"><img src="https://img.shields.io/npm/v/llm-pacer?style=flat-square&color=FB923C&labelColor=1C1C1A&label=npm" alt="llm-pacer version on npm" /></a>
</td>
<td width="33%" valign="top">
<a href="https://github.com/Krrishkumar125/zod-india">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/pkg-zod-india-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/pkg-zod-india-light.svg" />
  <img src="./assets/pkg-zod-india-dark.svg" width="100%" alt="zod-india: Zod schemas for GSTIN, PAN, Aadhaar, IFSC and UPI, with checksums and lakh/crore." />
</picture>
</a>
<br/>
<a href="https://www.npmjs.com/package/zod-india"><img src="https://img.shields.io/npm/v/zod-india?style=flat-square&color=FB923C&labelColor=1C1C1A&label=npm" alt="zod-india version on npm" /></a>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://github.com/Krrishkumar125/create-bullmq-app">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/pkg-create-bullmq-app-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/pkg-create-bullmq-app-light.svg" />
  <img src="./assets/pkg-create-bullmq-app-dark.svg" width="100%" alt="create-bullmq-app: Scaffold a BullMQ + TypeScript service: Hono, Express or Fastify, workers, Bull Board." />
</picture>
</a>
<br/>
<a href="https://www.npmjs.com/package/create-bullmq-app"><img src="https://img.shields.io/npm/v/create-bullmq-app?style=flat-square&color=FB923C&labelColor=1C1C1A&label=npm" alt="create-bullmq-app version on npm" /></a>
</td>
<td width="33%" valign="top">
<a href="https://github.com/Krrishkumar125/eslint-plugin-bullmq">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/pkg-eslint-plugin-bullmq-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/pkg-eslint-plugin-bullmq-light.svg" />
  <img src="./assets/pkg-eslint-plugin-bullmq-dark.svg" width="100%" alt="eslint-plugin-bullmq: Lint rules for BullMQ production pitfalls: error listeners, connections, jobId dedupe." />
</picture>
</a>
<br/>
<a href="https://www.npmjs.com/package/eslint-plugin-bullmq"><img src="https://img.shields.io/npm/v/eslint-plugin-bullmq?style=flat-square&color=FB923C&labelColor=1C1C1A&label=npm" alt="eslint-plugin-bullmq version on npm" /></a>
</td>
<td width="33%" valign="top">
<a href="https://github.com/Krrishkumar125/eslint-plugin-webhook-safety">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/pkg-eslint-plugin-webhook-safety-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/pkg-eslint-plugin-webhook-safety-light.svg" />
  <img src="./assets/pkg-eslint-plugin-webhook-safety-dark.svg" width="100%" alt="eslint-plugin-webhook-safety: Lint rules for webhook handlers: raw body, signature checks and idempotency." />
</picture>
</a>
<br/>
<a href="https://www.npmjs.com/package/eslint-plugin-webhook-safety"><img src="https://img.shields.io/npm/v/eslint-plugin-webhook-safety?style=flat-square&color=FB923C&labelColor=1C1C1A&label=npm" alt="eslint-plugin-webhook-safety version on npm" /></a>
</td>
</tr>
</table>

## 04 · Merged upstream

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/merged-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/merged-light.svg" />
  <img src="./assets/merged-dark.svg" width="100%" alt="Merged upstream pull requests: changesets #2382; pg-boss #1064 and #1024; graphile/worker #649; psycopg #1518; h3 #1705; datacontract-cli #1863; hol-guard #5695, secret-blast-radius command extension, shipped in v3.60.0; postgres.js #1315; mikro-orm #8498, #8506 and #8527; hol-guard #6868." />
</picture>

<sub>Read them: <a href="https://github.com/changesets/changesets/pull/2382">changesets #2382</a> · <a href="https://github.com/timgit/pg-boss/pull/1064">pg-boss #1064</a> · <a href="https://github.com/graphile/worker/pull/649">graphile/worker #649</a> · <a href="https://github.com/psycopg/psycopg/pull/1518">psycopg #1518</a> · <a href="https://github.com/h3js/h3/pull/1705">h3 #1705</a> · <a href="https://github.com/datacontract/datacontract-cli/pull/1863">datacontract-cli #1863</a> · <a href="https://github.com/timgit/pg-boss/pull/1024">pg-boss #1024</a> · <a href="https://github.com/hashgraph-online/hol-guard/pull/5695">hol-guard #5695</a> · <a href="https://github.com/porsager/postgres/pull/1315">postgres.js #1315</a> · <a href="https://github.com/mikro-orm/mikro-orm/pull/8498">mikro-orm #8498</a> · <a href="https://github.com/mikro-orm/mikro-orm/pull/8506">#8506</a> · <a href="https://github.com/mikro-orm/mikro-orm/pull/8527">#8527</a> · <a href="https://github.com/hashgraph-online/hol-guard/pull/6868">hol-guard #6868</a>. In review: <a href="https://github.com/payloadcms/payload/pull/18956">Payload #18956</a> · <a href="https://github.com/graphile/worker/pull/648">graphile/worker #648</a> · <a href="https://github.com/typicode/json-server/pull/1781">json-server #1781</a></sub>

## 05 · Experience

| When | Role | Highlights |
|:--|:--|:--|
| Dec 2025 to now | **Co-founder, Backend/AI** · Parivar AI | Built the Node.js AI backend (Gemini → OpenAI → Groq fallback, pgvector memory, LiveKit voice calls); launched on Google Play, now being redeployed |
| Oct to Dec 2025 | **Backend Developer Intern** · Rablo | REST APIs in Node.js + MongoDB; JWT auth and access control on every protected route; monolith refactored into controller/service layers |
| 2022 to 2026 | **B.Tech, CSE (AI/ML)** · AKGEC, Ghaziabad | |

## 06 · Skills, by evidence

**Production** = used in shipped products or public working systems · **Hands-on** = actively building with it

| Area | Production | Hands-on |
|:--|:--|:--|
| **Backend** | Node.js · Express · Fastify · REST API design · Microservices · API gateway · JWT/bcrypt · Socket.IO · Rate limiting · Zod | FastAPI |
| **Data** | MongoDB/Mongoose · MySQL/Sequelize · Redis · SQL | ChromaDB |
| **Distributed systems** | RabbitMQ · BullMQ · Event-driven messaging · Async job pipelines · Geospatial queries · Sandboxed execution | |
| **AI engineering** | LLM API integration · Prompt engineering · Conversation management · Text-to-speech · Image input to LLMs | Embeddings · Retrieval pipelines · Structured outputs (Pydantic) · Tool calling |
| **Infrastructure** | Docker/dockerode · Winston logging · Bull Board · Git · Postman | AWS EC2/S3 · Nginx |

**Languages:** JavaScript · TypeScript · C++ · Python *(hands-on)* · **Product surface:** Flutter · Next.js · React · Tailwind CSS

## 07 · AI engineering, on a backend foundation

Same rules as the backend work: behind a service boundary, measured, and honest about maturity.

| Shipped | Building | Next |
|:--|:--|:--|
| **AI in a shipped product** | **AI grounded in your data** | **AI you can trust in production** |
| LLM APIs · Prompt design · Conversation management · Text-to-speech · Image input | RAG · Embeddings · Vector search · Structured outputs · FastAPI · Tool calling | Agents · LangGraph · MCP · Evaluations · Guardrails · LLMOps |

<sub>The full maturity-labelled AI skill map (49 items) is on <a href="https://www.krrishkumar.me/#ai">krrishkumar.me</a>.</sub>

## 08 · How I build

1. **Latency is a feature.** If the user doesn't need to wait for it, it goes on a queue. Emails, code runs, and AI calls happen in the background.
2. **Design for failure.** One slow dependency should delay a task, not break the product.
3. **Measure before optimising.** Numbers decide what to fix; guessing usually fixes the wrong thing.
4. **Simple beats clever.** A monolith where one process is enough, a service split where ownership demands it. Same for AI: fewer moving parts, checked outputs.

<br/>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Krrishkumar125/Krrishkumar125/output/github-snake-dark.svg" />
  <img width="100%" alt="Animation of a snake eating my GitHub contribution graph" src="https://raw.githubusercontent.com/Krrishkumar125/Krrishkumar125/output/github-snake.svg" />
</picture>

<br/>

<a href="mailto:krrishkumar200803@gmail.com">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/contact-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/contact-light.svg" />
  <img src="./assets/contact-dark.svg" width="100%" alt="Let's build something that works at scale. Email krrishkumar200803@gmail.com; I reply within a day. Open to backend, AI and founding-engineer roles." />
</picture>
</a>

<p align="center">
  <a href="mailto:krrishkumar200803@gmail.com">Email</a> ·
  <a href="https://www.krrishkumar.me">Portfolio</a> ·
  <a href="https://www.krrishkumar.me/resume">Résumé</a> ·
  <a href="https://www.linkedin.com/in/krrishkumar125">LinkedIn</a> ·
  <a href="https://x.com/KrrishKumar2028">X</a>
</p>
