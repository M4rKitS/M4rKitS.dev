# M4rKitS.dev

> Personal portfolio and freelance services (websites and web apps), in English and Spanish.

![M4rKitS.dev screenshot](./assets/readme-screenshot.jpg)

**Live site:** [m4rkits.dev](https://m4rkits.dev/) · [Español](https://m4rkits.dev/es/)

## About

This is the source of my personal site. It has three parts:

- **Portfolio** (`/`): who I am, what I have learned in the Full Stack master at Conquer Blocks, my projects, my certificates and where I am heading.
- **Services** (`/services/`): a hero that sells why hire me, using real work (client site, apps and Dashboard in an iPhone frame); "What I build", three panels that open one by one with the real projects and their technical stack; projects you can try; "How we work", four steps with a small interactive demo each (chat, quote, live changes, publish); plans and a contact form.
- **Project pages** (`/projects/`): [YaComí](https://m4rkits.dev/projects/yacomi/), [What should I watch?](https://m4rkits.dev/projects/que-veo-ahora/) and [Dashboard](https://m4rkits.dev/projects/dashboard/), with the problem, the technical decisions and links to the live apps and their code. Dashboard is a personal panel that only runs on my machine, so it has a video tour instead of a live demo, and an architecture diagram (layers, technology logos and the connections between them) built in plain HTML and CSS.

English is the main language, at the root, and every page has its Spanish version under `/es/`. No framework and no dependencies to install: plain HTML, CSS and JavaScript, served as static files from Cloudflare Pages.

## Features

- **Bilingual with real URLs**: each page declares its `hreflang` alternates and a canonical address, the sitemap lists both versions and old addresses redirect permanently.
- **Light and dark mode**, remembered in the browser. The change is revealed as a circle that grows from the button, and moving between pages fades the content while the header stays still (browsers with View Transitions; others get a normal switch, and reduced motion turns both off).
- **Privacy by design**: no advertising or tracking cookies, fonts served from the site itself and visit statistics with Cloudflare Web Analytics (cookieless).
- **Demo video** with a desktop and a mobile recording: each screen gets its own, and nothing is downloaded until the visitor presses play.
- **Dashboard video tour** that starts by itself when it comes into view and stops when it leaves, with background music at half volume and its own mute button (no volume slider). If the browser blocks sound until the visitor interacts, it starts muted and the first tap or key press turns the sound on.
- **Knowledge window** ("What I have learned, by area"): six areas, each with its own visual instead of paragraphs: the AI workflow as a four-step flow, a Git branch graph, a small code editor that walks from pseudocode to Python, objects and a rendered page, a table diagram for data and the path from repository to Cloudflare. Tool cards reveal their description on hover. It changes tab by itself and pauses when the pointer is over it.
- **"Measured, not promised"** (home): real Lighthouse scores for this site, switchable between mobile and desktop and between the home and services pages, how much the page weighs, the path every change follows to go live and the safety guarantees. The figures are measurements of the live site, kept in `src/mzviz.py`, and a button repeats the same test on PageSpeed.
- **Projects that play on their own** (home and services): when a project card is open and on screen, its frame plays the real demo (muted, looping) or, for YaComí, fades through real screenshots. Videos are not downloaded until the card is opened and seen; they pause when the card closes, scrolls away or the tab is hidden, and a button pauses them. With reduced motion they wait for play; with data saver or a slow connection they do not play.
- **Christmas decoration** (1 December to 6 January, it switches itself off on the 7th): a Santa hat on the logo, snow that falls over every page and piles up along the top of the menu, and on the home page two wooden signposts (photographic images in `img/navidad/`): the greeting in Finnish, Spanish and English, and Helsinki, Spain and North Pole. Everything hangs from an `xmas` class on `<html>`, so out of season nothing changes. The snow is two small canvases (about 30 frames per second, capped resolution), it does not move with reduced motion or data saver, and no cookies or storage are involved. `?navidad=1` shows it out of season.
- **Certificate viewer**: each certificate with an image opens in a window, with the technology logo in the title bar. The images (WebP) are only downloaded when one is opened.
- **Legal pages** in both languages: legal notice, privacy policy and cookie policy. Last review 2026-12-20, checked against what the live site really does: no cookies, `prop_theme` is the only thing kept in the browser (and only when the visitor switches theme), and the only third-party request is the Cloudflare Web Analytics script. The texts are a careful draft, not legal advice: they should be reviewed by a professional, and the business registration data still has to be added to the legal notice before charging clients.
- **Contact form** with [EmailJS](https://www.emailjs.com/): a notification for me, an automatic reply for the visitor and a thank-you page.
- **Accessible**: keyboard navigation, visible focus, labelled controls, reduced-motion support.
- **Scroll animations** with [GSAP](https://gsap.com/) and ScrollTrigger, self-hosted and loaded after the page: staggered reveals, a progress bar and a marquee. They respect the reduced-motion preference and never hide content if JavaScript fails.
- **Light on the wire**: WebP images in several sizes, one shared stylesheet with long cache, no third-party requests apart from Cloudflare's own analytics (GSAP is served from this site).

## Tech stack

| Layer | Technology |
| --- | --- |
| Structure | HTML5 |
| Styling | CSS3 (custom properties, Grid, Flexbox) |
| Behavior | Vanilla JavaScript |
| Motion | [GSAP](https://gsap.com/) 3 + ScrollTrigger (self-hosted in `vendor/`) |
| Forms | [EmailJS](https://www.emailjs.com/) |
| Hosting | [Cloudflare Pages](https://pages.cloudflare.com/) |
| Analytics | Cloudflare Web Analytics |

## Project structure

```text
.
├── index.html                 # Portfolio (English)
├── services/                  # Services page
├── projects/                  # One page per project
├── legal-notice/ privacy/ cookies/ thanks/
├── es/                        # Spanish version of every page
├── css/                       # Shared stylesheet (content-hashed file name)
├── js/                        # Built JavaScript modules (one entry file per page type)
├── src/                       # Source: page generator (Python) and JavaScript modules
├── img/ fonts/ vendor/        # Images and videos, self-hosted fonts, EmailJS SDK
├── sitemap.xml  robots.txt  llms.txt
└── _headers  _redirects       # Cloudflare Pages configuration
```

## How it is built

The HTML pages are generated by a small Python script in [`src/`](./src) (no dependencies) and committed as static files, so the site itself needs no build step to deploy. The JavaScript is split into one ES module per feature in `src/js/`, and each page loads only the entry file it needs. See [`src/README.md`](./src/README.md).

## Development workflow

I designed and built this site with the help of Claude (Anthropic's AI assistant, through Claude Code). The design decisions are mine, and I review and test every change. I am studying the Full Stack master at Conquer Blocks to understand and maintain the code behind it.

## Local development

No build step is needed to view the site. Clone the repo and serve it with any static file server:

```bash
git clone https://github.com/M4rKitS/M4rKitS.dev.git
cd M4rKitS.dev
python3 -m http.server 8080
```

Then open `http://localhost:8080`.

## Contact

- **Web:** [m4rkits.dev](https://m4rkits.dev/)
- **Email:** contact@m4rkits.dev
- **LinkedIn:** [linkedin.com/in/mrodriguezhdz](https://linkedin.com/in/mrodriguezhdz)
- **GitHub:** [@M4rKitS](https://github.com/M4rKitS)
