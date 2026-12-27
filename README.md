# bittercoder.net

Source for https://www.bittercoder.net. The blog lives in `bittercoder/bittercoder.github.io`.

    python3 build.py                      # writes docs/
    python3 -m http.server -d docs 8000   # preview

Edit `content.py` for text, talks and projects. A new project needs an entry in `PROJECTS` and a
drawing in `ART` in `build.py`. Set `show=False` to hide one.

Pushing to `main` builds and deploys through `.github/workflows/pages.yml`. The custom domain is set
in the repository's Pages settings, so no `CNAME` file is needed.
