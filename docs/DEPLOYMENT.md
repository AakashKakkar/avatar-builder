# Deployment

## Vercel

The project uses Vercel’s static hosting and Python Functions.

```bash
npx vercel link
npx vercel
```

Verify the preview:

```bash
npx vercel curl / --deployment YOUR_PREVIEW_URL
npx vercel curl /api/avatar --deployment YOUR_PREVIEW_URL
```

Then deploy to production:

```bash
npx vercel --prod
```

## What is deployed

- `index.html`, `styles.css`, and `src/` are static CDN assets.
- `api/avatar.py` is a Python Function.
- `avatar/avatar_parts/**` is included in the Python function bundle.

No runtime secrets or environment variables are required.

## Post-deploy verification

1. Confirm the catalog loads.
2. Change at least one part and confirm the SVG changes.
3. Download SVG and PNG.
4. Test a 400 response with an invalid part ID.
5. Check the deployment logs for Python import or missing-asset errors.

## Rollback

```bash
npx vercel rollback
```

Or promote a previously verified deployment:

```bash
npx vercel promote PREVIOUS_DEPLOYMENT_URL
```
