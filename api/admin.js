// api/admin.js - Administrator Control & Analytics API
try {
  require('dotenv').config({ path: '.env.local' });
  require('dotenv').config();
} catch (e) {}

const { getSupabaseServer, authenticateUser } = require('./_supabase');

module.exports = async function handler(req, res) {
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Access-Control-Allow-Methods', 'GET, POST, OPTIONS');
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type, Authorization');

  if (req.method === 'OPTIONS') {
    return res.status(200).end();
  }

  // 1. Authenticate & Verify Admin Status
  const user = await authenticateUser(req);
  if (!user) {
    return res.status(401).json({ error: 'Unauthorized. Sign in required.' });
  }

  const adminEmails = (process.env.ADMIN_EMAILS || 'plottwist772@gmail.com')
    .replace(/['"]/g, '')
    .split(',')
    .map(e => e.trim().toLowerCase())
    .filter(Boolean);
  if (!adminEmails.includes('plottwist772@gmail.com')) {
    adminEmails.push('plottwist772@gmail.com');
  }

  const supabase = getSupabaseServer();
  let isAdmin = Boolean(user.email && adminEmails.includes(user.email.toLowerCase()));

  if (!isAdmin && supabase) {
    const { data: profile } = await supabase
      .from('profiles')
      .select('role')
      .eq('id', user.id)
      .single();
    if (profile && profile.role === 'admin') {
      isAdmin = true;
    }
  }

  if (!isAdmin) {
    return res.status(403).json({ error: 'Forbidden', message: 'Administrator privileges required.' });
  }

  // 2. Route Admin Actions
  if (req.method === 'GET') {
    const action = req.query.action || 'overview';

    try {
      if (action === 'overview') {
        // Collect platform metrics
        const { count: totalUsers } = await supabase.from('profiles').select('id', { count: 'exact', head: true });
        const { count: proUsers } = await supabase.from('memberships').select('user_id', { count: 'exact', head: true }).eq('tier', 'pro').eq('status', 'active');
        const { count: totalGenerations } = await supabase.from('generations').select('id', { count: 'exact', head: true });
        
        const today = new Date().toISOString().split('T')[0];
        const { data: todayUsages } = await supabase.from('daily_usage').select('generations_count').eq('usage_date', today);
        const todayGenerations = (todayUsages || []).reduce((acc, row) => acc + (row.generations_count || 0), 0);

        // Fetch recent 10 generations
        const { data: recentGenerations } = await supabase
          .from('generations')
          .select('id, user_id, prompt, model_used, aspect_ratio, created_at')
          .order('created_at', { ascending: false })
          .limit(10);

        // Fetch recent 10 users
        const { data: recentUsers } = await supabase
          .from('profiles')
          .select('id, email, username, role, created_at, memberships(tier, status)')
          .order('created_at', { ascending: false })
          .limit(10);

        return res.status(200).json({
          success: true,
          metrics: {
            total_users: totalUsers || 0,
            pro_users: proUsers || 0,
            total_generations: totalGenerations || 0,
            today_generations: todayGenerations
          },
          recent_generations: recentGenerations || [],
          recent_users: recentUsers || []
        });
      }

      if (action === 'users') {
        const { data: users, error } = await supabase
          .from('profiles')
          .select('id, email, username, role, created_at, memberships(tier, status)')
          .order('created_at', { ascending: false })
          .limit(100);

        if (error) throw error;
        return res.status(200).json({ success: true, users });
      }

      if (action === 'settings') {
        const { data: settings, error } = await supabase.from('app_settings').select('*');
        if (error) throw error;
        return res.status(200).json({ success: true, settings });
      }

    } catch (err) {
      console.error('Admin API error:', err);
      return res.status(500).json({ error: 'Failed to fetch admin data' });
    }
  }

  if (req.method === 'POST') {
    const { action, target_user_id, tier, role, credits_adjustment } = req.body || {};

    try {
      if (action === 'update_membership') {
        if (!target_user_id || !tier) {
          return res.status(400).json({ error: 'Missing target_user_id or tier' });
        }
        await supabase
          .from('memberships')
          .upsert({
            user_id: target_user_id,
            tier: tier,
            status: 'active',
            updated_at: new Date().toISOString()
          });

        return res.status(200).json({ success: true, message: `Updated user membership to ${tier}` });
      }

      if (action === 'adjust_credits') {
        if (!target_user_id || typeof credits_adjustment !== 'number') {
          return res.status(400).json({ error: 'Missing target_user_id or credits_adjustment amount' });
        }

        const today = new Date().toISOString().split('T')[0];
        const { data: current } = await supabase
          .from('daily_usage')
          .select('generations_count')
          .eq('user_id', target_user_id)
          .eq('usage_date', today)
          .maybeSingle();

        const newCount = Math.max(0, ((current && current.generations_count) || 0) - credits_adjustment);

        await supabase
          .from('daily_usage')
          .upsert({
            user_id: target_user_id,
            usage_date: today,
            generations_count: newCount,
            last_generation_at: new Date().toISOString()
          });

        await supabase.from('credit_transactions').insert({
          user_id: target_user_id,
          amount: credits_adjustment,
          type: 'admin_adjustment',
          description: `Admin manual adjustment by ${user.email}`
        });

        return res.status(200).json({ success: true, message: `Adjusted user credit balance` });
      }

      return res.status(400).json({ error: 'Invalid admin action' });
    } catch (err) {
      console.error('Admin update error:', err);
      return res.status(500).json({ error: 'Failed to execute admin action' });
    }
  }

  return res.status(405).json({ error: 'Method not allowed' });
};
