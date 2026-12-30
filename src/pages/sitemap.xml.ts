import type { APIRoute } from 'astro';
import { pages } from '../data/pages';

const escapeXml = (value: string) =>
  value.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

export const GET: APIRoute = ({ site }) => {
  const liveOrigin = (site?.origin || 'https://tristatetree.com').replace(/\/$/, '');
  const paths = ['/', ...pages.map((page) => page.path)];
  const uniquePaths = [...new Set(paths)];
  const urls = uniquePaths
    .map((path) => `  <url>\n    <loc>${escapeXml(`${liveOrigin}${path}`)}</loc>\n  </url>`)
    .join('\n');

  const body = `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls}\n</urlset>\n`;

  return new Response(body, {
    headers: {
      'Content-Type': 'application/xml; charset=utf-8',
    },
  });
};
