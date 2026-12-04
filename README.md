<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/readme/hero-dark.svg">
  <img src="docs/readme/hero-light.svg" width="100%" alt="Manuel Ramos. Java backend developer in Barranquilla, Colombia. Open to work. Spring Boot APIs for payments, stock and bookings. Tested in CI, deployed to AWS. Every claim below links to the code. 229 endpoints, 24 database migrations across 2 deployed apps.">
</picture>

<br>

### Skilled at:

<p align="center">
  <img src="https://skillicons.dev/icons?i=java,spring,postgres,docker,aws,githubactions,nextjs,ts" alt="Java, Spring Boot, PostgreSQL, Docker, AWS, GitHub Actions, Next.js, TypeScript" />
</p>

<br>

### Habita · residential complex management

Admin, resident and gate-guard portals: monthly fees, online payments, common-area bookings and gate access.

[Live demo](https://my-project-sable-nine.vercel.app) · [Backend](https://github.com/manuel20051208/Habita-Back-End) · [Frontend](https://github.com/manuel20051208/Habita-Front-End)
<br><sub>Spring Boot 4 · PostgreSQL · Next.js 16 · Docker on AWS EC2 · 306 tests</sub>

| Problem | What I built | Proof |
| :-- | :-- | :-- |
| A forged "payment approved" event could mark a fee as paid | Every Wompi webhook is checked against its SHA-256 checksum with a constant-time compare, then the transaction is re-confirmed with Wompi's API | [`FirmaEventosWompi.java`](https://github.com/manuel20051208/Habita-Back-End/blob/ef426911d1f68a729e304ab15dc3d8b07ffbfaf2/src/main/java/unisimon/demo/integration/wompi/FirmaEventosWompi.java#L17-L49) |
| Two residents booking the same area at the same time | Booking and the availability check run the exact same rules: schedule, minimum notice, max duration, quota and overlaps | [`ReservaZonaComunServiceImpl.java`](https://github.com/manuel20051208/Habita-Back-End/blob/ef426911d1f68a729e304ab15dc3d8b07ffbfaf2/src/main/java/unisimon/demo/service/impl/ReservaZonaComunServiceImpl.java#L45-L50) |
| A bad release taking the site down | CI runs the tests, ships the build to the VM, waits for a health check and restores the previous version if it fails | [`deploy.yml`](https://github.com/manuel20051208/Habita-Back-End/blob/ef426911d1f68a729e304ab15dc3d8b07ffbfaf2/.github/workflows/deploy.yml#L115-L150) |

<br>

### Biz Admin · multi-vendor e-commerce

Sellers run their store (products, stock, coupons, second-hand items, services); buyers check out from many vendors in one cart.

[Live demo](https://application-biz-admin.vercel.app/login) · [Backend](https://github.com/manuel20051208/Api-Project) · [Frontend](https://github.com/manuel20051208/ApplicationBizAdmin)
<br><sub>Spring Boot 4 · PostgreSQL 16 · Flyway · Next.js 16 · CI/CD to AWS EC2 · <a href="https://github.com/manuel20051208/Api-Project/actions/runs/47424358193">237 tests passed in CI</a></sub>

| Problem | What I built | Proof |
| :-- | :-- | :-- |
| Two buyers racing for the last unit in stock | The purchase locks the product rows (`PESSIMISTIC_WRITE`) inside one transaction, so stock never goes negative | [`ProductRepository.java`](https://github.com/manuel20051208/Api-Project/blob/2177f0062a9bc11b4edb6b06d967672b2204c0e0/src/main/java/com/apiproject/repositories/general/ProductRepository.java#L77-L79) |
| The same coupon redeemed twice at once | The coupon row is locked `FOR UPDATE` by code before its uses are counted | [`CuponRepository.java`](https://github.com/manuel20051208/Api-Project/blob/2177f0062a9bc11b4edb6b06d967672b2204c0e0/src/main/java/com/apiproject/repositories/admin/CuponRepository.java#L44-L46) |
| Rankings too heavy to compute on every request | Materialized views refreshed `CONCURRENTLY` every 5 minutes, so reads never wait | [`MaterializedViewRefreshService.java`](https://github.com/manuel20051208/Api-Project/blob/2177f0062a9bc11b4edb6b06d967672b2204c0e0/src/main/java/com/apiproject/services/databasefunctions/MaterializedViewRefreshService.java#L23-L33) |

<br>

### How I work

- **Tests gate the deploy.** If `mvn test` fails, no Docker image is built and nothing reaches the server. [See the pipeline](https://github.com/manuel20051208/Api-Project/blob/2177f0062a9bc11b4edb6b06d967672b2204c0e0/.github/workflows/api-project.yml#L59-L60)
- **The schema only changes through migrations.** 24 versioned Flyway scripts across both apps, no hand-edited production database.
- **The design is written down.** UML use cases, classes, sequences and deployment, kept next to the code. [See the diagrams](https://github.com/manuel20051208/Api-Project/tree/main/diagrams)

<br>

### Contact

<p align="left">
  <a href="https://manuel-ramos.vercel.app" title="Portfolio"><img src="https://img.icons8.com/fluency/48/internet.png" width="40" alt="Portfolio"></a>&nbsp;
  <a href="https://www.linkedin.com/in/manuel-ramos-26065723b" title="LinkedIn"><img src="https://img.icons8.com/fluency/48/linkedin.png" width="40" alt="LinkedIn"></a>&nbsp;
  <a href="mailto:manuelramos09544@gmail.com" title="Email"><img src="https://img.icons8.com/fluency/48/gmail-new.png" width="40" alt="Email"></a>&nbsp;
  <a href="https://wa.me/573023600592" title="WhatsApp"><img src="https://img.icons8.com/fluency/48/whatsapp.png" width="40" alt="WhatsApp"></a>&nbsp;
  <a href="https://www.instagram.com/mane_romero08/" title="Instagram"><img src="https://img.icons8.com/fluency/48/instagram-new.png" width="40" alt="Instagram"></a>&nbsp;
  <a href="https://www.facebook.com/manuel.ramosromero.35" title="Facebook"><img src="https://img.icons8.com/fluency/48/facebook-new.png" width="40" alt="Facebook"></a>
</p>
