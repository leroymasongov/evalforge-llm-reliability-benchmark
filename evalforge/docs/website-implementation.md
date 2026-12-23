# Website implementation specification

## Build choice

Astro static site, authored and maintained in-house. Keep the first release deliberately lightweight: no database, no client-side framework, and no analytics until privacy and consent decisions are made. Use Astro pages and shared layouts; use Markdown content collections for research articles once the first article is ready. Official docs: https://docs.astro.build/.

## Information architecture

1. **Home** (`/`): positioning, services, research proof point, contact CTA.
2. **Services** (initially homepage section; promote to `/services` when case studies exist): LLM benchmarking, agent evaluation, RAG evaluation, reliability engineering.
3. **Research** (`/research`): current benchmark status, dimensions, methodology, repository and published reports.
4. **About** (`/about`): mission, independence, working principles, founder profile after approved biography is available.
5. **Insights** (`/insights`): later Astro content collection for technical articles and research notes.
6. **Contact** (`/contact`): business enquiry form with minimal data collection.

## Design system

- Midnight navy `#101B2B`; teal `#18B6A0`; mist `#E7EDF2`; white `#FFFFFF`; body text `#101B2B`.
- Display: Space Grotesk; body: DM Sans (temporary web-safe hosted fonts); technical labels: DM Mono. The original direction was Space Grotesk / Inter / JetBrains Mono; this scaffold uses DM Sans and DM Mono as a practical temporary pairing. Replace only if brand assets are licensed and self-hosted.
- Editorial, restrained, high-contrast, technical. Avoid stock AI imagery and unsupported performance claims.
- Responsive, keyboard navigable, semantic landmarks, visible focus states, reduced-motion support if animation is introduced.

## Pages and required content

- Home: “Prove your AI works.”; clear independence statement; service descriptions; current research CTA; no invented client logos, testimonials, certifications, or benchmark results.
- Research: five benchmark dimensions, dataset version, sample count, methodology, limitations, public repository, latest report. Label pre-release work clearly.
- Services: scope, inputs, deliverables, engagement length, exclusions, and enquiry CTA. Prices should be published only after commercial validation.
- About: practice positioning and research principles; do not imply accreditation.
- Insights: dated posts with author, summary, sources, and correction process.
- Contact: name, business email, company (optional), system type, evaluation challenge. Configure a real form provider and privacy notice before launch.

## Technical requirements

- Static output; deploy to a managed static host (Netlify, Cloudflare Pages, or equivalent) after domain ownership and DNS are confirmed.
- Use `npm run check` and `npm run build` in CI. Add link checking and Lighthouse checks before public launch.
- Add `robots.txt`, sitemap, Open Graph metadata, favicon, privacy notice, and a contact-data retention statement before production.
- Use a real form backend (Netlify Forms or a selected equivalent); the scaffold form is not functional until hosting integration is configured and tested.
- Verify `evalforge.ai` domain ownership/availability before setting canonical URLs. Current config uses it as a placeholder assumption.
- Do not add tracking pixels or non-essential analytics without a privacy review and appropriate consent.

## Launch acceptance

- All routes render at mobile and desktop widths.
- No broken links, placeholder copy, or fake metrics.
- Contact form submission reaches the intended inbox and has spam protection.
- Privacy, terms, and service scope pages reviewed before taking paid engagements.
- Site states the research maturity accurately and links to versioned methodology and limitations.
