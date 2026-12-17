# piesolar.com

Static site for Pie Solar: home, How solar works, Size a system (calculator), Review a quote (AI prompt builder), Tools.

- Pages are generated from `_build/pages/*.html` by `python3 _build/build.py` (adds the shared header, menu and footer). Edit the page files, run the build, commit the output.
- `assets/` holds the shared CSS and the page scripts.
- Pushing to `main` deploys to cPanel `public_html` through `.github/workflows/deploy.yml` (needs `FTP_SERVER`, `FTP_USERNAME`, `FTP_PASSWORD` secrets).
- Each tool lives in its own repo and deploys to its own folder under `/tools/`. The deploy only touches files this repo uploaded, so it never removes a tool.

- Never deploy a root `.htaccess`: `public_html` also contains the addon domains (piefuerza.com, apvtrust.org, pactumdei.org), and Apache applies the root `.htaccess` to their folders too.
