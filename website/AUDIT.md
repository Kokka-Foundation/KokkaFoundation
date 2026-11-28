# Authenticity audit record

Read by `kokkaco-sites/platform/scripts/authenticity-audit.mjs`, the Virgil authenticity
audit (`kokkaco-sites/virgil/non-negotiables.md`). Run it on the built site:

```bash
npm run build
cd ~/Documents/KokkaCo_Company_Projects/kokkaco-sites/platform && \
  npm run audit -- --dir ~/Documents/TheKokkaFoundation/website/dist \
  --record ~/Documents/TheKokkaFoundation/website/AUDIT.md
```

- **Archetype:** professional practice (a nonprofit: visitors judge credibility, see the work, make contact)
- **Audit exceptions:** B15 the logo wordmark tucking behind the K on hover is the Kokka & Company house logo motion, shared with kokkaco.com
