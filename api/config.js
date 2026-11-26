// api/config.js - Public runtime configuration for client-side Supabase
try {
  require('dotenv').config({ path: '.env.local' });
  require('dotenv').config();
} catch (e) {}

module.exports = async function handler(req, res) {
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Content-Type', 'application/javascript');
  res.setHeader('Cache-Control', 'public, max-age=60, s-maxage=300');

  const supabaseUrl = process.env.NEXT_PUBLIC_SUPABASE_URL || process.env.SUPABASE_URL || '';
  const supabaseAnon = process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY || process.env.SUPABASE_ANON_KEY || '';

  const jsContent = `window.THEYMAKES_CONFIG = Object.assign(window.THEYMAKES_CONFIG || {}, {
  SUPABASE_URL: ${JSON.stringify(supabaseUrl)},
  SUPABASE_ANON_KEY: ${JSON.stringify(supabaseAnon)}
});`;

  return res.status(200).send(jsContent);
};
