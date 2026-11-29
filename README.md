<img src="docs/readme/neofetch.svg" width="100%" alt="Terminal running neofetch. manuel@ramos. Role: Java Backend Developer. Location: Barranquilla, Colombia (UTC-5). Status: open to work, remote or hybrid. Languages: Java, SQL, TypeScript. Backend: Spring Boot 4, Spring Security, JPA. Data: PostgreSQL 16, Flyway, Caffeine. DevOps: Docker, GitHub Actions, AWS EC2, Nginx. Frontend: Next.js 16, React 19, Tailwind. Projects: 2 live in production. Learning: Advanced SQL, NoSQL, Virtual threads. English: B1+ to B2." />

<div align="center">

[![Website](https://img.shields.io/badge/manuel--ramos.vercel.app-0c0c0e?style=for-the-badge&logo=vercel&logoColor=white)](https://manuel-ramos.vercel.app)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/manuel-ramos-26065723b)
[![Email](https://img.shields.io/badge/Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:manuelramos09544@gmail.com)
[![WhatsApp](https://img.shields.io/badge/WhatsApp-25D366?style=for-the-badge&logo=whatsapp&logoColor=white)](https://wa.me/573023600592)

</div>

### `$ ls ~/stack`

<div align="center">

<img src="https://skillicons.dev/icons?i=java,spring,hibernate,postgres,maven,docker,aws,githubactions&perline=8" alt="Java, Spring Boot, JPA/Hibernate, PostgreSQL, Maven, Docker, AWS, GitHub Actions" />
<br><br>
<img src="https://skillicons.dev/icons?i=nginx,linux,git,nextjs,react,ts,tailwind,vercel&perline=8" alt="Nginx, Linux, Git, Next.js, React, TypeScript, Tailwind CSS, Vercel" />

</div>

### `$ ls -l ~/projects`

<img src="docs/readme/projects.svg" width="100%" alt="Terminal: ls -l ~/projects. habita: residential complex management, Spring Boot, Wompi, AWS EC2, live. biz-admin: multi-vendor e-commerce, Spring Boot, Caffeine, GHCR, live. claude-skills: dev tools for my workflow, Python, draw.io, SVG. Highlights: Habita approves a Wompi payment only after a signed webhook plus a direct status check; JWT with rotating refresh tokens and role-based access on every endpoint; Docker on AWS EC2 behind Nginx and HTTPS with CI/CD and automatic rollback. Biz Admin locks coupons and second-hand stock per row with SELECT FOR UPDATE; dashboard on materialized views with hot reads cached in Caffeine; sales reports exported to PDF and Excel." />

| `dir` | demo | backend | frontend |
| :-- | :-- | :-- | :-- |
| `habita/` | [live ↗](https://my-project-sable-nine.vercel.app) | [Habita-Back-End](https://github.com/manuel20051208/Habita-Back-End) | [Habita-Front-End](https://github.com/manuel20051208/Habita-Front-End) |
| `biz-admin/` | [live ↗](https://application-biz-admin.vercel.app/login) | [Api-Project](https://github.com/manuel20051208/Api-Project) | [ApplicationBizAdmin](https://github.com/manuel20051208/ApplicationBizAdmin) |
| `claude-skills/` | — | [claude-code-skills](https://github.com/manuel20051208/claude-code-skills) | — |

### `$ git push origin main`

<img src="docs/readme/pipeline.svg" width="100%" alt="Terminal: git push origin main in api-project. GitHub Actions workflow api-project started. Step 1 of 3, test: mvn test against a Postgres 16 service, 57 passed. Step 2 of 3, build-docker: multi-stage, non-root user, healthcheck, pushed latest and sha tags. Step 3 of 3, deploy-vm: ssh, docker compose pull and up, container healthy. Live on AWS EC2 with nginx and HTTPS. If a test fails, nothing ships." />

<details>
<summary><code>$ cat pipeline --verbose</code></summary>

<br>

| step | what it does |
| :-- | :-- |
| `test` | JUnit + Spring Boot tests against a real PostgreSQL 16 service container |
| `build-docker` | Multi-stage build: JRE-only runtime, non-root user, health check, JVM tuned for a 1 GB VM |
| `schema` | Flyway migrations shipped inside the jar, applied on startup |
| `secrets` | Environment variables on the server, short-lived token in CI. Nothing in the repo |

</details>

### `$ cat ~/contact`

```yaml
email:    manuelramos09544@gmail.com
whatsapp: +57 302 360 0592
linkedin: linkedin.com/in/manuel-ramos-26065723b
website:  manuel-ramos.vercel.app
status:   open to work  # remote / hybrid
```
