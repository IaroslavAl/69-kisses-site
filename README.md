# 69 Kisses support

69 Kisses is a card game for adult couples on iPhone: 69 cards on three levels and a kiss on every card you play. This repository publishes the app’s support website and privacy policy on GitHub Pages. Visitors can learn how the game works, read the FAQ, or contact the developer.

[English](https://iaroslaval.github.io/69-kisses-site/en/) · [Русский](https://iaroslaval.github.io/69-kisses-site/ru/)

[Privacy policy](https://iaroslaval.github.io/69-kisses-site/en/privacy/) · [Политика конфиденциальности](https://iaroslaval.github.io/69-kisses-site/ru/privacy/)

## Updating the site

Edit the page text in `tools/build.py` and the privacy policies in `tools/content/privacy-*.html`. From the repository root, rebuild the pages and commit the generated HTML alongside the source changes.

```sh
python3 tools/build.py
```

The site uses paths under `/69-kisses-site/`. To preview it locally, serve the parent directory and open the [local English page](http://localhost:8765/69-kisses-site/en/).

```sh
cd ..
python3 -m http.server 8765
```

When the app starts handling data differently, update both privacy policies and `UPDATED` in `tools/build.py` before that version of the app is released.

## Privacy and assets

- Keep all page resources on this site. The privacy policy commits the site to using no analytics, cookies, external fonts, CDNs, or other third-party requests.
- The icons in `assets/` are the app icon at 64, 180 and 256 px. When CSS or images change, update `ASSET_VERSION` in `tools/build.py`.
- Colours follow the app’s light pink palette: background `#FFF0F2`, accent `#C23D61`, text `#3A1F2B`.
