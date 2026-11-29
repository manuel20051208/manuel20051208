<div align="center">

<img src="docs/readme/banner.svg" width="100%" alt="Manuel Ramos, Java backend developer in Barranquilla, Colombia, open to work. I build secure, tested Java APIs and take them all the way to production. Stack: Java 25, Spring Boot 4, PostgreSQL 16, Docker, AWS. Terminal: git push origin main, tests 57 passed, image pushed to GHCR, deployed to AWS EC2, health UP." />

<br>

[![Portfolio](https://img.shields.io/badge/manuel--ramos.vercel.app-fafafa?style=for-the-badge&logo=vercel&logoColor=0a0a0b&labelColor=fafafa&color=fafafa)](https://manuel-ramos.vercel.app)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/manuel-ramos-26065723b)
[![Email](https://img.shields.io/badge/Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:manuelramos09544@gmail.com)

</div>

Backend developer focused on **Java and Spring Boot**. I like the whole trip: designing the API, testing it, packaging it in Docker and running it on AWS. **Open to backend roles, remote or hybrid.**

## Stack

<div align="center">

<img src="https://skillicons.dev/icons?i=java,spring,hibernate,postgres,maven,docker,aws,githubactions&perline=8" alt="Java, Spring Boot, JPA/Hibernate, PostgreSQL, Maven, Docker, AWS, GitHub Actions" />
<br><br>
<img src="https://skillicons.dev/icons?i=nginx,linux,git,nextjs,react,ts,tailwind,vercel&perline=8" alt="Nginx, Linux, Git, Next.js, React, TypeScript, Tailwind CSS, Vercel" />

</div>

## Projects

<img src="docs/readme/projects.svg" width="100%" alt="Project 01, residential: Habita. Fees, bookings and gate access. Wompi payments verified by signed webhook. Live. Project 02, e-commerce: Biz Admin. Multi-vendor store and dashboard. Coupons and second-hand market, PDF and Excel reports. Live. Both in production: Spring Boot API on AWS EC2, Next.js frontend on Vercel." />

<table>
<tr>
<td width="50%" valign="top">

**Habita** · residential complex management

- The server sets the amount and only approves a **Wompi** payment after a signed webhook plus a direct status check.
- **JWT** with rotating refresh tokens and role-based access on every endpoint.
- Docker on AWS EC2 behind Nginx + HTTPS, PostgreSQL on Neon, CI/CD with automatic rollback.

[Live demo](https://my-project-sable-nine.vercel.app) · [Backend](https://github.com/manuel20051208/Habita-Back-End) · [Frontend](https://github.com/manuel20051208/Habita-Front-End)

</td>
<td width="50%" valign="top">

**Biz Admin** · multi-vendor e-commerce

- Coupons and second-hand stock locked per row (`SELECT ... FOR UPDATE`) so two buyers can't take the same thing.
- Dashboard and rankings on PostgreSQL materialized views, hot reads cached with Caffeine.
- Sales reports exported to **PDF and Excel**.

[Live demo](https://application-biz-admin.vercel.app/login) · [Backend](https://github.com/manuel20051208/Api-Project) · [Frontend](https://github.com/manuel20051208/ApplicationBizAdmin)

</td>
</tr>
</table>

## How I ship

<img src="docs/readme/pipeline.svg" width="100%" alt="How I ship: git push to main on my machine, GitHub Actions runs the tests against Postgres 16, GHCR stores the Docker image tagged latest and sha, the deploy step connects by SSH and runs docker compose pull and up, and the Spring Boot API runs on AWS EC2 behind nginx with HTTPS. If a test fails, nothing ships." />

<details>
<summary><b>What's inside the pipeline</b></summary>

<br>

| Step | What it does |
| :-- | :-- |
| Tests | JUnit + Spring Boot tests against a real PostgreSQL 16 service container |
| Image | Multi-stage Docker build: JRE-only runtime, non-root user, health check, JVM tuned for a 1 GB VM |
| Schema | Flyway migrations shipped inside the jar, applied on startup |
| Secrets | Environment variables on the server, short-lived token in CI. Nothing in the repo |

</details>

## Also built

**[claude-code-skills](https://github.com/manuel20051208/claude-code-skills)**: tools I made for my own workflow. UML diagrams generated from the code, tidy draw.io layouts and the monochrome graphics on this page.

## Currently learning

`Advanced SQL` · `NoSQL` · `Virtual threads` · `English B1+ → B2`

## Contact

<table>
<tr>
<td><img src="https://skillicons.dev/icons?i=gmail" width="28" alt="" /></td>
<td><b>Email</b></td>
<td><a href="mailto:manuelramos09544@gmail.com">manuelramos09544@gmail.com</a></td>
</tr>
<tr>
<td><img src="https://skillicons.dev/icons?i=linkedin" width="28" alt="" /></td>
<td><b>LinkedIn</b></td>
<td><a href="https://www.linkedin.com/in/manuel-ramos-26065723b">manuel-ramos-26065723b</a></td>
</tr>
<tr>
<td><img src="https://skillicons.dev/icons?i=vercel" width="28" alt="" /></td>
<td><b>Website</b></td>
<td><a href="https://manuel-ramos.vercel.app">manuel-ramos.vercel.app</a></td>
</tr>
</table>
