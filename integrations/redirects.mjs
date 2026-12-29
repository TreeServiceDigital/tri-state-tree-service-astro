const aliasRedirects = {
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

function getRedirect(rawUrl = '/') {
  if (
    rawUrl.startsWith('/@') ||
    rawUrl.startsWith('/src/') ||
    rawUrl.startsWith('/node_modules/') ||
    rawUrl.startsWith('/_')
  ) {
    return null;
  }

  const url = new URL(rawUrl, 'http://localhost');
  const destination = aliasRedirects[url.pathname];
  if (destination) return `${destination}${url.search}`;

  const hasExtension = /\.[a-zA-Z0-9]+$/.test(url.pathname);
  if (!hasExtension && url.pathname !== '/' && !url.pathname.endsWith('/')) {
    return `${url.pathname}/${url.search}`;
  }

  return null;
}

function attachHttpRedirects(httpServer) {
  if (!httpServer || httpServer.__tstRedirectsAttached) return;
  httpServer.__tstRedirectsAttached = true;

  const existing = httpServer.listeners('request').slice();
  httpServer.removeAllListeners('request');
  httpServer.on('request', (req, res) => {
    const destination = getRedirect(req.url || '/');
    if (destination) {
      res.statusCode = 301;
      res.setHeader('Location', destination);
      res.end();
      return;
    }

    for (const listener of existing) {
      listener.call(httpServer, req, res);
    }
  });
}

export default function redirectsIntegration() {
  return {
    name: 'slash-and-alias-redirects',
    hooks: {
      'astro:server:setup': ({ server }) => {
        if (server.httpServer) {
          attachHttpRedirects(server.httpServer);
          return;
        }

        const timer = setInterval(() => {
          if (server.httpServer) {
            clearInterval(timer);
            attachHttpRedirects(server.httpServer);
          }
        }, 10);
      },
    },
  };
}
