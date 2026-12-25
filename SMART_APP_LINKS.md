# Smart App Links

Share a product’s `/download/` URL in campaigns or social posts. With JavaScript enabled, the page sends iPhone and iPad visitors to the App Store and other visitors to the product landing page. iPadOS desktop mode is detected by the Mac platform value and multiple touch points. With JavaScript disabled, visitors can use either link on the download page.

The download pages contain static Open Graph and X Card metadata. Social platforms control whether and when previews appear. The download URLs use `noindex, follow` and stay out of the sitemap. Keep them crawlable and keep the product landing pages as the canonical URLs.

## Add a product

1. Add an entry to [products.json](tools/smart-app-links/products.json), keyed by its repository directory. Set the app name, description, direct App Store URL, product landing URL, and marketing URL. Use an absolute HTTPS thumbnail URL with its real pixel width and height. Set the thumbnail alt text, palette, and a QR path relative to the download page. Use a landing page that does not redirect back to the download page.
2. Generate a black-on-white SVG with a four-module quiet zone using a local tool such as the Python `qrcode` library. Encode the direct App Store URL. For example, with `qrcode` installed locally:

   ```sh
   qr --factory=qrcode.image.svg.SvgPathFillImage 'https://apps.apple.com/app/id123456789' > PRODUCT/qr-appstore.svg
   ```

3. From the repository root, run `python3 tools/smart-app-links/generate.py PRODUCT` with Python 3.9 or later. This writes `PRODUCT/download/index.html` from the template and configuration. The generated HTML and SVG are served as static files. GitHub Pages does not need the generator or QR library.
4. Add the SVG and caption below the landing page’s existing badge. Follow either existing product’s markup and CSS for the 140 px QR and desktop-only display. Preserve the product’s canonical URL and sitemap entry.
5. Preview and scan the SVG before publishing. Verify routing on iPhone, iPad (including desktop mode), Android, and desktop. Confirm the two fallback links with JavaScript disabled and check the initial HTML for the intended social thumbnail and robots directive.
