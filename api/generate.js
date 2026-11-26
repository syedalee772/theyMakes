// api/generate.js - Secure AI Image Generation Serverless Endpoint
try {
  require('dotenv').config({ path: '.env.local' });
  require('dotenv').config();
} catch (e) {}

const { getSupabaseServer, authenticateUser } = require('./_supabase');

module.exports = async function handler(req, res) {
  // Set CORS headers
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Access-Control-Allow-Methods', 'POST, OPTIONS');
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type, Authorization');

  if (req.method === 'OPTIONS') {
    return res.status(200).end();
  }

  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  // 1. Authenticate User
  const user = await authenticateUser(req);
  if (!user) {
    return res.status(401).json({
      error: 'Unauthorized',
      message: 'You must be signed in to generate images. Please log in or create a free account.'
    });
  }

  const {
    prompt,
    aspect_ratio = '1:1',
    negative_prompt = '',
    style = 'default',
    model = process.env.DEFAULT_AI_MODEL || '@cf/black-forest-labs/flux-1-schnell'
  } = req.body || {};

  const ALLOWED_MODELS = [
    '@cf/black-forest-labs/flux-1-schnell',
    '@cf/stabilityai/stable-diffusion-xl-base-1.0',
    '@cf/bytedance/stable-diffusion-xl-lightning'
  ];
  const selectedModel = ALLOWED_MODELS.includes(model)
    ? model
    : (process.env.DEFAULT_AI_MODEL || '@cf/black-forest-labs/flux-1-schnell');

  if (!prompt || typeof prompt !== 'string' || !prompt.trim()) {
    return res.status(400).json({ error: 'Validation Error', message: 'Prompt is required.' });
  }

  const trimmedPrompt = prompt.trim();
  const supabase = getSupabaseServer();
  const freeDailyLimit = parseInt(process.env.FREE_DAILY_CREDITS || '3', 10);
  const proDailyLimit = parseInt(process.env.PRO_DAILY_CREDITS || '50', 10);

  // 2. Check Membership Tier
  let tier = 'free';
  if (supabase) {
    const { data: memberData } = await supabase
      .from('memberships')
      .select('tier, status')
      .eq('user_id', user.id)
      .single();

    if (memberData && memberData.tier === 'pro' && memberData.status === 'active') {
      tier = 'pro';
    }
  }

  const dailyLimit = tier === 'pro' ? proDailyLimit : freeDailyLimit;
  const today = new Date().toISOString().split('T')[0];

  // 3. Atomically check and deduct credit before initiating heavy AI generation
  let creditDeducted = false;
  let remainingCredits = dailyLimit;

  if (supabase) {
    try {
      // Ensure row exists for today
      await supabase
        .from('daily_usage')
        .insert({ user_id: user.id, usage_date: today, generations_count: 0 })
        .select()
        .maybeSingle();
    } catch (_) {
      // row might already exist
    }

    // Read current count
    const { data: currentUsage, error: usageErr } = await supabase
      .from('daily_usage')
      .select('generations_count')
      .eq('user_id', user.id)
      .eq('usage_date', today)
      .single();

    const usedCount = (currentUsage && currentUsage.generations_count) || 0;

    if (usedCount >= dailyLimit) {
      return res.status(429).json({
        error: 'Daily Limit Reached',
        message: tier === 'pro'
          ? `You have reached your daily Pro limit of ${dailyLimit} generations. Resets at midnight UTC.`
          : `You have reached your Free daily limit of ${dailyLimit} generations. Upgrade to Pro for 50 daily generations!`,
        tier,
        used: usedCount,
        limit: dailyLimit,
        remaining: 0
      });
    }

    // Increment usage
    const { error: incErr } = await supabase
      .from('daily_usage')
      .update({
        generations_count: usedCount + 1,
        last_generation_at: new Date().toISOString()
      })
      .eq('user_id', user.id)
      .eq('usage_date', today);

    if (incErr) {
      console.error('Failed to reserve credit:', incErr);
      return res.status(500).json({ error: 'Database Error', message: 'Could not reserve generation credit.' });
    }

    creditDeducted = true;
    remainingCredits = Math.max(0, dailyLimit - (usedCount + 1));

    // Audit log
    await supabase.from('credit_transactions').insert({
      user_id: user.id,
      amount: -1,
      type: 'generation_deduct',
      description: `AI Image generation (${model})`
    });
  }

  // 4. Request Generation from Cloudflare Workers AI
  const cfAccountId = process.env.CLOUDFLARE_ACCOUNT_ID;
  const cfApiToken = process.env.CLOUDFLARE_API_TOKEN;

  if (!cfAccountId || !cfApiToken || cfAccountId === 'your_cloudflare_account_id') {
    // Cloudflare Workers AI credentials missing - refund reserved credit
    if (creditDeducted && supabase) {
      await refundCredit(supabase, user.id, today, 'Cloudflare AI credentials not configured in environment');
    }
    return res.status(503).json({
      error: 'AI Provider Not Configured',
      message: 'Cloudflare Workers AI credentials are not configured. Please set CLOUDFLARE_ACCOUNT_ID and CLOUDFLARE_API_TOKEN in Vercel environment variables.',
      instructions: '1. Log in to Cloudflare Dashboard -> Workers & Pages -> Overview to get Account ID.\n2. Create an API token with Workers AI read/edit permissions.\n3. Add CLOUDFLARE_ACCOUNT_ID and CLOUDFLARE_API_TOKEN to .env or Vercel settings.'
    });
  }

  try {
    // Determine style & aspect ratio prompt augmentation
    let enhancedPrompt = trimmedPrompt;
    if (style && style !== 'default') {
      enhancedPrompt += `, ${style} style`;
    }
    if (aspect_ratio && aspect_ratio !== '1:1') {
      enhancedPrompt += `, aspect ratio ${aspect_ratio}, masterpiece, highly detailed`;
    }

    // Call Cloudflare Workers AI
    const cfUrl = `https://api.cloudflare.com/client/v4/accounts/${cfAccountId}/ai/run/${selectedModel}`;
    
    // Cloudflare Workers AI request body
    const isFastModel = selectedModel.includes('schnell') || selectedModel.includes('lightning');
    const aiRequestBody = {
      prompt: enhancedPrompt,
      num_steps: isFastModel ? 4 : 20
    };

    if (!selectedModel.includes('flux') && negative_prompt && negative_prompt.trim()) {
      aiRequestBody.negative_prompt = negative_prompt.trim();
    }

    const aiResponse = await fetch(cfUrl, {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${cfApiToken}`,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(aiRequestBody)
    });

    if (!aiResponse.ok) {
      const errText = await aiResponse.text();
      console.error('Cloudflare Workers AI Error:', aiResponse.status, errText);

      // Refund credit
      if (creditDeducted && supabase) {
        await refundCredit(supabase, user.id, today, `Cloudflare AI API Error: ${aiResponse.status}`);
      }

      return res.status(502).json({
        error: 'Generation Failed',
        message: `Cloudflare Workers AI returned an error: ${aiResponse.statusText}. Your credit was not deducted.`,
        details: errText
      });
    }

    // Handle Image Output
    // Cloudflare Workers AI image models can return binary image stream or JSON with { result: { image: base64 } }
    let imageDataUrl = '';
    const contentType = aiResponse.headers.get('content-type') || '';

    if (contentType.includes('application/json')) {
      const jsonData = await aiResponse.json();
      if (jsonData.result && jsonData.result.image) {
        imageDataUrl = `data:image/jpeg;base64,${jsonData.result.image}`;
      } else {
        throw new Error('Unexpected JSON format from AI provider');
      }
    } else {
      // Binary image response
      const buffer = await aiResponse.arrayBuffer();
      const base64Image = Buffer.from(buffer).toString('base64');
      const mime = contentType.includes('png') ? 'image/png' : 'image/jpeg';
      imageDataUrl = `data:${mime};base64,${base64Image}`;
    }

    // 5. Store generation in database & optionally Supabase Storage
    let generationId = null;
    let storagePath = null;

    if (supabase) {
      const genRecord = {
        user_id: user.id,
        prompt: trimmedPrompt,
        model_used: model,
        aspect_ratio,
        image_url: imageDataUrl, // Direct base64 or storage public URL
        storage_path: storagePath
      };

      const { data: savedGen, error: saveErr } = await supabase
        .from('generations')
        .insert(genRecord)
        .select('id')
        .single();

      if (!saveErr && savedGen) {
        generationId = savedGen.id;
      }
    }

    return res.status(200).json({
      success: true,
      image_url: imageDataUrl,
      generation_id: generationId,
      remaining_credits: remainingCredits,
      tier,
      aspect_ratio,
      model
    });

  } catch (genError) {
    console.error('Unexpected error during generation:', genError);

    // Refund credit on exception
    if (creditDeducted && supabase) {
      await refundCredit(supabase, user.id, today, genError.message || 'Server exception during generation');
    }

    return res.status(500).json({
      error: 'Internal Error',
      message: 'An unexpected error occurred while generating your image. Your credit was not deducted.'
    });
  }
};

/**
 * Helper to rollback daily usage count and log refund transaction
 */
async function refundCredit(supabase, userId, todayDate, reason) {
  try {
    const { data: currentUsage } = await supabase
      .from('daily_usage')
      .select('generations_count')
      .eq('user_id', userId)
      .eq('usage_date', todayDate)
      .maybeSingle();

    if (currentUsage && currentUsage.generations_count > 0) {
      await supabase
        .from('daily_usage')
        .update({ generations_count: currentUsage.generations_count - 1 })
        .eq('user_id', userId)
        .eq('usage_date', todayDate);

      await supabase.from('credit_transactions').insert({
        user_id: userId,
        amount: 1,
        type: 'generation_refund',
        description: `Refund: ${reason}`
      });
    }
  } catch (err) {
    console.error('Failed to refund credit:', err);
  }
}
