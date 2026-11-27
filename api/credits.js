// api/credits.js - Get remaining generation credits & tier status
try {
  require('dotenv').config({ path: '.env.local' });
  require('dotenv').config();
} catch (e) {}

const { getSupabaseServer, authenticateUser } = require('./_supabase');

module.exports = async function handler(req, res) {
  // Set CORS headers
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Access-Control-Allow-Methods', 'GET, OPTIONS');
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type, Authorization');

  if (req.method === 'OPTIONS') {
    return res.status(200).end();
  }

  if (req.method !== 'GET') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  const user = await authenticateUser(req);
  if (!user) {
    return res.status(401).json({ error: 'Unauthorized. Please sign in.' });
  }

  const supabase = getSupabaseServer();
  const freeDailyLimit = parseInt(process.env.FREE_DAILY_CREDITS || '3', 10);
  const proDailyLimit = parseInt(process.env.PRO_DAILY_CREDITS || '50', 10);

  try {
    // 1. Fetch Membership Tier
    let tier = 'free';
    const { data: memberData } = await supabase
      .from('memberships')
      .select('tier, status, expires_at')
      .eq('user_id', user.id)
      .single();

    if (memberData && memberData.tier === 'pro' && memberData.status === 'active') {
      tier = 'pro';
    }

    const dailyLimit = tier === 'pro' ? proDailyLimit : freeDailyLimit;

    // 2. Fetch Today's Daily Usage (UTC Date)
    const today = new Date().toISOString().split('T')[0];
    const { data: usageData } = await supabase
      .from('daily_usage')
      .select('generations_count')
      .eq('user_id', user.id)
      .eq('usage_date', today)
      .maybeSingle();

    const used = usageData ? usageData.generations_count : 0;
    const remaining = Math.max(0, dailyLimit - used);

    // Calculate time until midnight UTC reset
    const now = new Date();
    const midnight = new Date(Date.UTC(now.getUTCFullYear(), now.getUTCMonth(), now.getUTCDate() + 1, 0, 0, 0));
    const secondsUntilReset = Math.floor((midnight - now) / 1000);

    const adminEmails = (process.env.ADMIN_EMAILS || 'plottwist772@gmail.com')
      .replace(/['"]/g, '')
      .split(',')
      .map(e => e.trim().toLowerCase())
      .filter(Boolean);
    if (!adminEmails.includes('plottwist772@gmail.com')) {
      adminEmails.push('plottwist772@gmail.com');
    }
    let isAdmin = Boolean(user.email && adminEmails.includes(user.email.toLowerCase()));
    if (!isAdmin && supabase) {
      const { data: prof } = await supabase.from('profiles').select('role').eq('id', user.id).maybeSingle();
      if (prof && prof.role === 'admin') isAdmin = true;
    }

    return res.status(200).json({
      success: true,
      tier,
      is_admin: isAdmin,
      daily_limit: dailyLimit,
      used_today: used,
      remaining_credits: remaining,
      resets_in_seconds: secondsUntilReset,
      resets_at: midnight.toISOString()
    });
  } catch (error) {
    console.error('Error fetching credits:', error);
    return res.status(500).json({ error: 'Internal server error fetching credits' });
  }
};
