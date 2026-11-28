<div align="center">

<img src="header.svg" alt="Manuel Ramos - Java Backend Developer" width="100%" />

</div>

Backend developer focused on **Java and Spring Boot**. I build secure, tested APIs and take them all the way to production: Docker, CI/CD and AWS.

📍 Barranquilla, Colombia · **Open to backend roles (remote or hybrid)**

**Stack:** Java · Spring Boot · Spring Security · Spring Data JPA · PostgreSQL · Flyway · Docker · AWS EC2 · Nginx · GitHub Actions · Next.js · TypeScript

## Projects

### Habita: residential complex management

The admin issues monthly fees, residents pay online and book common areas, and guards control who comes in. One system instead of spreadsheets, cash and paper logbooks.

- Online payments with **Wompi**: the server sets the amount and only approves after a signed webhook plus a direct status check.
- **JWT** with rotating refresh tokens and role-based access on every endpoint.
- **In production:** Docker on AWS EC2 behind Nginx + HTTPS, PostgreSQL on Neon, CI/CD with automatic rollback.

[Live demo](https://my-project-sable-nine.vercel.app) · [Backend](https://github.com/manuel20051208/HorizontalSoftware-Back-End) · [Frontend](https://github.com/manuel20051208/HorizontalSoftware-Front-End)

### Biz Admin: multi-vendor e-commerce

Seller dashboard and storefront: products, orders, customers, coupons, inventory and a second-hand marketplace.

- Coupons and second-hand stock locked per row (`SELECT ... FOR UPDATE`) so two buyers can't use the same coupon or take the same item.
- Dashboard and rankings on PostgreSQL views and materialized views, refreshed on a schedule; hot reads cached with Caffeine.
- Sales reports exported to **PDF and Excel**.
- **In production:** every push to `main` runs the tests, builds a Docker image to GHCR and deploys it to AWS EC2.

[Live demo](https://application-biz-admin.vercel.app/login) · [Backend](https://github.com/manuel20051208/Api-Project) · [Frontend](https://github.com/manuel20051208/ApplicationBizAdmin)

### Claude Code skills

Tools I built to speed up my own work: UML diagrams generated from the code, tidy draw.io layouts and README graphics.

[Repository](https://github.com/manuel20051208/claude-code-skills)

## How I ship

- **Tests in CI** against a real PostgreSQL before anything is deployed.
- **Multi-stage Docker builds**: small runtime image, non-root user, health checks, JVM tuned for a 1 GB VM.
- **Schema as code** with Flyway migrations.
- **Secrets out of the repo**: environment variables on the server, short-lived tokens in CI.

## Currently learning

Advanced SQL · NoSQL · Virtual threads · English (B1+ → B2)

<div align="center">

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/manuel-ramos-26065723b)

</div>
