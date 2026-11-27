// api/membership.js - Full user profile, membership status, and stats
try {
  require('dotenv').config({ path: '.env.local' });
  require('dotenv').config();
} catch (e) {}

const { getSupabaseServer, authenticateUser } = require('./_supabase');

module.exports = async function handler(req, res) {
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
  if (!supabase) {
    return res.status(503).json({ error: 'Database service not configured' });
  }

  try {
    // 1. Fetch Profile
    const { data: profile } = await supabase
      .from('profiles')
      .select('id, email, username, avatar_url, role, created_at')
      .eq('id', user.id)
      .single();

    // 2. Fetch Membership
    const { data: membership } = await supabase
      .from('memberships')
      .select('tier, status, started_at, expires_at')
      .eq('user_id', user.id)
      .maybeSingle();

    // 3. Fetch Generations Stats
    const { count: totalGenerations } = await supabase
      .from('generations')
      .select('id', { count: 'exact', head: true })
      .eq('user_id', user.id)
      .eq('is_deleted', false);

    // 4. Fetch Saved Prompts Stats
    const { count: totalSavedPrompts } = await supabase
      .from('saved_prompts')
      .select('id', { count: 'exact', head: true })
      .eq('user_id', user.id);

    // 5. Fetch Daily Usage
    const today = new Date().toISOString().split('T')[0];
    const { data: usageData } = await supabase
      .from('daily_usage')
      .select('generations_count')
      .eq('user_id', user.id)
      .eq('usage_date', today)
      .maybeSingle();

    const tier = membership && membership.tier === 'pro' && membership.status === 'active' ? 'pro' : 'free';
    const dailyLimit = tier === 'pro' 
      ? parseInt(process.env.PRO_DAILY_CREDITS || '50', 10) 
      : parseInt(process.env.FREE_DAILY_CREDITS || '3', 10);
    const usedToday = usageData ? usageData.generations_count : 0;

    const adminEmails = (process.env.ADMIN_EMAILS || 'plottwist772@gmail.com')
      .replace(/['"]/g, '')
      .split(',')
      .map(e => e.trim().toLowerCase())
      .filter(Boolean);
    if (!adminEmails.includes('plottwist772@gmail.com')) {
      adminEmails.push('plottwist772@gmail.com');
    }
    const isAdminEmail = Boolean(user.email && adminEmails.includes(user.email.toLowerCase()));
    const effectiveRole = (profile && profile.role === 'admin') || isAdminEmail ? 'admin' : 'user';

    return res.status(200).json({
      success: true,
      profile: {
        id: user.id,
        email: user.email,
        username: (profile && profile.username) || user.email.split('@')[0],
        avatar_url: profile && profile.avatar_url,
        role: effectiveRole,
        joined_at: profile && profile.created_at
      },
      membership: {
        tier,
        status: (membership && membership.status) || 'active',
        expires_at: membership && membership.expires_at,
        daily_limit: dailyLimit,
        used_today: usedToday,
        remaining_credits: Math.max(0, dailyLimit - usedToday)
      },
      stats: {
        total_generations: totalGenerations || 0,
        total_saved_prompts: totalSavedPrompts || 0
      }
    });

  } catch (err) {
    console.error('Error fetching membership profile:', err);
    return res.status(500).json({ error: 'Failed to load membership details' });
  }
};
