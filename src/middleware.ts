import { defineMiddleware } from 'astro:middleware';

const redirects: Record<string, string> = {
  '/about': '/about-us/',
  '/about/': '/about-us/',
  '/contact': '/contact-us/',
  '/contact/': '/contact-us/',
  '/home': '/',
  '/home/': '/',
  '/index.php': '/',
  '/index.php/': '/',
  '/divi_overlay/form': '/',
  '/divi_overlay/form/': '/',
  '/services/tree-health-care': '/services/tree-healthcare/',
  '/services/tree-health-care/': '/services/tree-healthcare/',
  '/sitemap_index.xml': '/sitemap.xml',
  '/sitemap_index.xml/': '/sitemap.xml',
};

export const onRequest = defineMiddleware((context, next) => {
  const { pathname, search } = context.url;
  const destination = redirects[pathname];
  if (destination) {
    return context.redirect(`${destination}${search}`, 301);
  }

  const hasExtension = /\.[a-zA-Z0-9]+$/.test(pathname);
  if (!hasExtension && pathname !== '/' && !pathname.endsWith('/')) {
    return context.redirect(`${pathname}/${search}`, 301);
  }

  return next();
});
