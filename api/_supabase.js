// api/_supabase.js - Shared server-side Supabase client & Auth Helper
try {
  require('dotenv').config({ path: '.env.local' });
  require('dotenv').config();
} catch (e) {}

const { createClient } = require('@supabase/supabase-js');

const supabaseUrl = process.env.SUPABASE_URL || process.env.NEXT_PUBLIC_SUPABASE_URL || '';
const supabaseKey = process.env.SUPABASE_SERVICE_ROLE_KEY || process.env.SUPABASE_ANON_KEY || process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY || '';

let supabaseServerClient = null;

function getSupabaseServer() {
  if (!supabaseUrl || !supabaseKey) {
    return null;
  }
  if (!supabaseServerClient) {
    supabaseServerClient = createClient(supabaseUrl, supabaseKey, {
      auth: { persistSession: false, autoRefreshToken: false }
    });
  }
  return supabaseServerClient;
}

/**
 * Validates the Bearer token from the incoming request Authorization header
 * and returns the authenticated user object, or null.
 */
async function authenticateUser(req) {
  const authHeader = req.headers.authorization || req.headers.Authorization || '';
  if (!authHeader.startsWith('Bearer ')) {
    return null;
  }

  const token = authHeader.substring(7).trim();
  if (!token) return null;

  const supabase = getSupabaseServer();
  if (!supabase) {
    // Development fallback mock user if no Supabase credentials configured yet
    return null;
  }

  try {
    const { data: { user }, error } = await supabase.auth.getUser(token);
    if (error || !user) {
      return null;
    }
    return user;
  } catch (err) {
    console.error('Error validating auth token:', err);
    return null;
  }
}

module.exports = {
  getSupabaseServer,
  authenticateUser,
  supabaseUrl,
  supabaseKey
};
