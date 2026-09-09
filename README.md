# Markase Website

A static, mobile-first website for Markase — built with plain HTML, CSS, and JavaScript (+ GSAP for animation), ready to deploy on GitHub Pages.

## Structure
```
index.html          Homepage
services.html        Full service details
case-studies.html    Full case studies
privacy.html         Privacy Policy
terms.html           Terms of Service
refund.html          Refund Policy
css/style.css        All styling
js/main.js           Nav toggle, scroll reveals, tilt effect, animated counters
assets/logo.png      Markase logo
```

## Deploying to GitHub Pages
1. Create a new GitHub repository (e.g. `markase-website`).
2. Push all files in this folder to the repository's `main` branch (keep the folder structure as-is).
3. In the repo, go to **Settings → Pages**.
4. Under "Build and deployment," set Source to **Deploy from a branch**, branch **main**, folder **/ (root)**.
5. Save — GitHub will give you a URL like `https://yourusername.github.io/markase-website/`.
6. To use your own domain (markase.in): add a file named `CNAME` (no extension) containing just `markase.in` to the root of the repo, then point your domain's DNS to GitHub Pages per GitHub's custom domain documentation.

## Before going live — replace these placeholders
- **Portfolio/case studies:** currently 4 fictional examples (Solstice Dental Care, Nimbus Fitness Studio, The Copper Kettle Cafe, Aurora Boutique) — replace with real client work.
- **Testimonials on the homepage:** currently 4 fictional quotes — replace with real client testimonials before launch.
- **LinkedIn footer link:** currently a placeholder `#` — add the real LinkedIn company page URL.
- **Legal pages:** "Last updated: [date]" placeholders — fill in the actual date, and have the Privacy Policy / Terms / Refund Policy reviewed before publishing.
- **Favicon/logo:** using the existing coral square logo — swap for a higher-resolution export if you have one.

## Notes
- All contact CTAs (Book a Call, WhatsApp, Email) are plain links — no backend or form handler required.
- If you later want an on-site contact form, GitHub Pages can't process form submissions natively — you'd need a service like Formspree or Web3Forms.
