module.exports = (req, res) => {
  res.statusCode = 410;
  res.setHeader('Content-Type', 'text/html; charset=utf-8');
  res.setHeader('X-Robots-Tag', 'noindex');
  res.setHeader('Cache-Control', 'public, max-age=0, s-maxage=86400');
  res.end('<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Page supprimée | Scaling Lab’</title><style>body{margin:0;min-height:100vh;display:grid;place-content:center;gap:18px;padding:24px;background:#06060F;color:#DAD8EE;font:400 18px/1.6 system-ui,sans-serif}h1{margin:0;font-size:34px;line-height:1.1;color:#fff}p{margin:0}a{color:#C8C4FF}</style></head><body><h1>Cette page n’existe plus.</h1><p>Les guides pour monter une agence IA sont <a href="/agences/">par ici</a>.</p></body></html>');
};
