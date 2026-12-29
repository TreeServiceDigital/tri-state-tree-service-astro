import type { APIRoute } from 'astro';
import { pages } from '../data/pages';

const line = (title: string, path: string, description: string) =>
  description ? `- [${title}](${path}): ${description}` : `- [${title}](${path})`;

export const GET: APIRoute = () => {
  const servicePages = pages.filter((page) => page.path.startsWith('/services/'));
  const areaPages = pages.filter((page) => page.path.startsWith('/service-areas/'));
  const archivePages = pages.filter(
    (page) =>
      page.path.startsWith('/blog/') ||
      page.path.startsWith('/category/') ||
      page.path.startsWith('/author/'),
  );
  const grouped = new Set([...servicePages, ...areaPages, ...archivePages].map((page) => page.path));
  const otherPages = pages.filter((page) => !grouped.has(page.path));

  const body = [
    '# Tri-State Tree Service',
    '',
    '> Family-owned tree service in Pensacola, FL since 1983. Tree removal, trimming, stump grinding, land clearing and 24/7 storm response across Northwest Florida and the Alabama Gulf Coast.',
    '',
    '## Contact',
    '- Phone: 850-876-8003',
    '- Email: sales@tristatetree.com',
    '- Address: 6146 Mobile Hwy, Pensacola, FL 32526',
    '- Hours: Open 24/7',
    '- Google Business Profile: https://www.google.com/maps?cid=3094419150989536508',
    '',
    '## Sitemaps',
    '- [XML Sitemap](/sitemap.xml): All crawlable pages on this site.',
    '',
    '## Main pages',
    line(
      'Tree Service in Pensacola, FL | Tri-State Tree Service',
      '/',
      'Family-owned Pensacola tree service since 1983. Tree removal, trimming, stump grinding and 24/7 storm response.',
    ),
    ...otherPages.map((page) => line(page.title, page.path, page.description)),
    '',
    '## Services',
    ...servicePages.map((page) => line(page.title, page.path, page.description)),
    '',
    '## Service areas',
    ...areaPages.map((page) => line(page.title, page.path, page.description)),
    '',
    '## Blog and archives',
    ...archivePages.map((page) => line(page.title, page.path, page.description)),
    '',
  ].join('\n');

  return new Response(body, {
    headers: {
      'Content-Type': 'text/plain; charset=utf-8',
    },
  });
};
