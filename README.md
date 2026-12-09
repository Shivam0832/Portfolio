# Shivam Shinde · Portfolio

**Live:** https://shivam0832.github.io/Portfolio/

An engineering-notebook portfolio: blueprint blue for what I build, red pen for what I break.

- **Work:** ThreatWeave, MedStore, AgriSetu AI, QuantLab, Consignly and Libra, each with its own case study page under `projects/`
- **Findings log:** security bugs I found and fixed in my own code
- **Tools I use:** select a tool to see which projects use it
- **Shell:** try `help`, `projects`, `open threatweave`, `sudo hire-me`
- **Résumé:** `resume/` shows two editions (software engineering and cloud support), each printable and downloadable as a one-page PDF

The previous 3D WebGL version lives at [`classic/`](https://shivam0832.github.io/Portfolio/classic/).

## Editing

All content lives in `tools/content.py`. Change it, then rebuild the pages:

```bash
python3 tools/build.py
```

This writes `index.html`, `projects/*/index.html` and `resume/index.html`. Styles are in `assets/site.css` and behaviour in `assets/site.js`. There are no dependencies and no build tools beyond Python 3, and fonts are self-hosted in `assets/fonts/` (SIL Open Font License).

To refresh the cloud-support PDF after editing, open `resume/?edition=cloud` in a browser and print to PDF (A4, no margins), saving over `Shivam_Shinde_Resume_Cloud_Support.pdf`.

Respects `prefers-reduced-motion`, works with a keyboard, and works on phones.
