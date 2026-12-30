// @ts-check
import { defineConfig } from 'astro/config';
import redirectsIntegration from './integrations/redirects.mjs';

// https://astro.build/config
export default defineConfig({
  site: 'https://tristatetree.com',
  trailingSlash: 'always',
  redirects: {
    '/about': '/about-us/',
    '/contact': '/contact-us/',
    '/home': '/',
    '/index.php': '/',
    '/divi_overlay/form': '/',
    '/services/tree-health-care': '/services/tree-healthcare/',
    '/sitemap_index.xml': '/sitemap.xml',
  },
  integrations: [redirectsIntegration()],
});
