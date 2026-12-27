<p align="center">
<a href="https://www.krrishkumar.me/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/studio-dark.webp">
    <img src="./assets/studio-light.webp" width="100%" alt="Krrish Kumar, Backend and AI Engineer. Visit my portfolio.">
  </picture>
</a>
</p>

<p align="center">
  <a href="https://www.krrishkumar.me/work"><strong>Portfolio</strong></a> &nbsp;·&nbsp;
  <a href="https://www.krrishkumar.me/resume.pdf">Résumé</a> &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/krrishkumar125/">LinkedIn</a> &nbsp;·&nbsp;
  <a href="https://x.com/KrrishKumar2028">X</a> &nbsp;·&nbsp;
  <a href="mailto:krrishkumar200803@gmail.com">Email</a>
</p>

I’m **Krrish**, a backend engineer in Delhi NCR. I co-founded [Parivar AI](https://www.parivarai.in/) and built the voice and memory services that let a Hindi or Hinglish conversation continue from chat into a call. [See how the backend works](https://www.krrishkumar.me/work/parivar-ai).

I work mostly in **TypeScript and Node.js**, with PostgreSQL, Redis, queues and LiveKit. I’m open to backend and applied AI roles, including early engineering teams.

## Projects you can try

**[Panna](https://panna-nw8u.onrender.com/) · Reading across languages**<br>
Read a passage in English, then explain it in Hindi. Panna links feedback to the lines you missed. On 30 labelled examples, the first grader matched 27 labels. Rechecking two uncertain answers raised that to 28. [Source](https://github.com/Krrishkumar125/panna) · [Evaluation data](https://github.com/Krrishkumar125/panna/tree/main/eval)

**[Retryproof](https://krrishkumar125.github.io/retryproof/) · Safe retries for MCP tools**<br>
A refund succeeds but the reply disappears. Should the agent retry? My gateway checks the operation’s history first. It passed all 12 scenarios in a controlled crash lab. Direct calls passed 4. [Source](https://github.com/Krrishkumar125/retryproof) · [Case study](https://www.krrishkumar.me/work/retryproof)

**[Munshi](https://krrishkumar125.github.io/munshi/) · A voice ledger for kirana shops**<br>
“Ramesh ko 500” leaves out whether he bought on credit or paid you back. Munshi asks, verifies the amount against your words and shows the balance before you save. [Source](https://github.com/Krrishkumar125/munshi)

**[Clipwake](https://www.krrishkumar.me/clipwake/) · In-browser video editing**<br>
Turn a long recording into captioned clips. Speech recognition and export run locally, so the footage stays on your device.

## Merged upstream

In [DataContract CLI #1863](https://github.com/datacontract/datacontract-cli/pull/1863), I changed how the CLI reads MySQL tables. A maintainer benchmarked **one MAX rule on a million rows and 50 columns**.

| Version | Time | Memory |
| :--- | ---: | ---: |
| Baseline | 10.2 s | 970 MB |
| My PR | 1.2 s | 211 MB |
| With aggregate pushdown | 0.5 s | 208 MB |

[The full benchmark](https://github.com/datacontract/datacontract-cli/pull/1863#issuecomment-7418197580) also covers wider checks, where the timing gains were smaller or absent.

- [Changesets #2382](https://github.com/changesets/changesets/pull/2382) finds the commit that added a file without following its rename history.
- [pg-boss #1064](https://github.com/timgit/pg-boss/pull/1064) waits for a running heartbeat before settling a job batch.
- [Psycopg #1518](https://github.com/psycopg/psycopg/pull/1518) exposes SSL connection attributes through PGconn.

[All merged contributions](https://github.com/search?q=is%3Apr+is%3Amerged+author%3AKrrishkumar125+-user%3AKrrishkumar125&type=pullrequests) · [Open-source archive](https://www.krrishkumar.me/open-source)

## Developer tools

I publish [nine packages on npm](https://www.npmjs.com/~krrishkumar125). Try [claim-once](https://www.npmjs.com/package/claim-once) for competing workers, [llm-pacer](https://www.npmjs.com/package/llm-pacer) for shared model rate limits and [webhook-crash-lab](https://www.npmjs.com/package/webhook-crash-lab) for duplicate and out-of-order deliveries.

<details>
<summary>More packages by task</summary>

- **Queues** · [create-bullmq-app](https://www.npmjs.com/package/create-bullmq-app) and [eslint-plugin-bullmq](https://www.npmjs.com/package/eslint-plugin-bullmq)
- **Webhooks** · [webhook-crash-lab-mcp](https://www.npmjs.com/package/webhook-crash-lab-mcp) and [eslint-plugin-webhook-safety](https://www.npmjs.com/package/eslint-plugin-webhook-safety)
- **Install scripts** · [secret-blast-radius](https://www.npmjs.com/package/secret-blast-radius)
- **Indian identifiers** · [zod-india](https://www.npmjs.com/package/zod-india)

</details>

## Background

Before Parivar AI, I worked on APIs and authorization as a backend intern at Rablo. I studied computer science and engineering at AKGEC, Ghaziabad (2022 to 2026).

[Read my résumé](https://www.krrishkumar.me/resume) · [Get in touch](mailto:krrishkumar200803@gmail.com)
