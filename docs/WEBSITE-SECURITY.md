# Website privacy and security

The website uses local assets, no analytics/ad scripts, and an optional
180-day notice preference cookie. No cookie is written by the project script
until Remember this notice is clicked. Continue without saving does not write
storage; Forget preference removes the project cookie. Hosting infrastructure
may still process request data under its own privacy practices.

Cloudflare Pages applies docs/_headers to static responses. GitHub Pages does
not apply that file: HTML CSP and referrer metadata provide a subset there;
frame-ancestors, HSTS, Permissions-Policy and other HTTP-only controls require
host support. Do not describe both hosts as having identical protection.

Before adding analytics, embeds or forms, review the privacy notice, consent
behavior, CSP and data handling. The project maintainer is in Australia and
is preparing a dedicated contact address. Do not claim legal compliance based
only on a banner or these security controls.

Guidance:
- https://www.oaic.gov.au/privacy/your-privacy-rights/your-personal-information/what-is-a-privacy-policy
- https://developers.cloudflare.com/pages/configuration/headers/
