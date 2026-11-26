// api/payments/razorpay.js - Future-Ready Razorpay Integration Adapter
const crypto = require('crypto');
const { getSupabaseServer, authenticateUser } = require('../_supabase');

module.exports = async function handler(req, res) {
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Access-Control-Allow-Methods', 'GET, POST, OPTIONS');
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type, Authorization, X-Razorpay-Signature');

  if (req.method === 'OPTIONS') {
    return res.status(200).end();
  }

  const paymentsEnabled = process.env.PAYMENTS_ENABLED === 'true';
  const razorpayKeyId = process.env.RAZORPAY_KEY_ID;
  const razorpayKeySecret = process.env.RAZORPAY_KEY_SECRET;
  const proPriceInr = parseInt(process.env.PRO_MONTHLY_PRICE_INR || '199', 10);

  const { action } = req.query;

  // 1. Status Check: Check if payments are active or in Coming Soon mode
  if (req.method === 'GET' && action === 'status') {
    return res.status(200).json({
      payments_enabled: paymentsEnabled,
      plan: {
        name: 'TheyMakes Pro',
        price_inr: proPriceInr,
        interval: 'monthly',
        features: [
          '50 AI Image Generations per day',
          'Access to FLUX.1 Schnell & SDXL models',
          'Custom aspect ratios (1:1, 16:9, 9:16, 4:5)',
          'High resolution priority rendering',
          'Unlimited prompt favorites and history'
        ]
      },
      message: paymentsEnabled 
        ? 'Payments are active' 
        : 'Payment gateway integration is ready. Live payments will activate upon adding production merchant keys.'
    });
  }

  // 2. Create Order
  if (req.method === 'POST' && action === 'create-order') {
    if (!paymentsEnabled) {
      return res.status(200).json({
        payments_enabled: false,
        status: 'coming_soon',
        message: 'TheyMakes Pro subscriptions are launching soon! Join the early access waitlist.',
        plan_price_inr: proPriceInr
      });
    }

    const user = await authenticateUser(req);
    if (!user) {
      return res.status(401).json({ error: 'Unauthorized. Sign in required.' });
    }

    if (!razorpayKeyId || !razorpayKeySecret) {
      return res.status(503).json({ error: 'Razorpay API credentials not configured.' });
    }

    try {
      const amountPaisa = proPriceInr * 100;
      const orderPayload = {
        amount: amountPaisa,
        currency: 'INR',
        receipt: `tm_${user.id.substring(0, 8)}_${Date.now()}`,
        notes: {
          user_id: user.id,
          user_email: user.email,
          tier: 'pro'
        }
      };

      // Call Razorpay API to generate order
      const authHeader = 'Basic ' + Buffer.from(`${razorpayKeyId}:${razorpayKeySecret}`).toString('base64');
      const orderResp = await fetch('https://api.razorpay.com/v1/orders', {
        method: 'POST',
        headers: {
          'Authorization': authHeader,
          'Content-Type': 'application/json'
        },
        body: JSON.stringify(orderPayload)
      });

      if (!orderResp.ok) {
        const errText = await orderResp.text();
        return res.status(502).json({ error: 'Razorpay order creation failed', details: errText });
      }

      const orderData = await orderResp.json();

      // Record in Supabase payments table
      const supabase = getSupabaseServer();
      if (supabase) {
        await supabase.from('payments').insert({
          user_id: user.id,
          razorpay_order_id: orderData.id,
          amount: amountPaisa,
          currency: 'INR',
          plan_tier: 'pro',
          status: 'created'
        });
      }

      return res.status(200).json({
        success: true,
        order_id: orderData.id,
        amount: orderData.amount,
        currency: orderData.currency,
        key_id: razorpayKeyId
      });
    } catch (err) {
      console.error('Create order error:', err);
      return res.status(500).json({ error: 'Internal server error creating payment order' });
    }
  }

  // 3. Verify Payment Signature (Client callback)
  if (req.method === 'POST' && action === 'verify-payment') {
    const user = await authenticateUser(req);
    if (!user) {
      return res.status(401).json({ error: 'Unauthorized' });
    }

    const { razorpay_order_id, razorpay_payment_id, razorpay_signature } = req.body || {};
    if (!razorpay_order_id || !razorpay_payment_id || !razorpay_signature) {
      return res.status(400).json({ error: 'Missing payment verification tokens' });
    }

    // Verify HMAC SHA256 Signature
    const expectedSignature = crypto
      .createHmac('sha256', razorpayKeySecret)
      .update(`${razorpay_order_id}|${razorpay_payment_id}`)
      .digest('hex');

    if (expectedSignature !== razorpay_signature) {
      return res.status(400).json({ error: 'Invalid payment signature' });
    }

    // Update payment record & upgrade user to Pro
    const supabase = getSupabaseServer();
    if (supabase) {
      await supabase
        .from('payments')
        .update({
          razorpay_payment_id,
          razorpay_signature,
          status: 'captured'
        })
        .eq('razorpay_order_id', razorpay_order_id);

      // Upgrade membership to Pro for 30 days
      const expiresAt = new Date();
      expiresAt.setDate(expiresAt.getDate() + 30);

      await supabase
        .from('memberships')
        .upsert({
          user_id: user.id,
          tier: 'pro',
          status: 'active',
          started_at: new Date().toISOString(),
          expires_at: expiresAt.toISOString(),
          updated_at: new Date().toISOString()
        });
    }

    return res.status(200).json({
      success: true,
      tier: 'pro',
      message: 'Payment verified successfully! Welcome to TheyMakes Pro.'
    });
  }

  // 4. Webhook Handler
  if (req.method === 'POST' && action === 'webhook') {
    const webhookSecret = process.env.RAZORPAY_WEBHOOK_SECRET;
    const incomingSignature = req.headers['x-razorpay-signature'];

    if (webhookSecret && incomingSignature) {
      const bodyStr = JSON.stringify(req.body);
      const expectedWebhookSig = crypto
        .createHmac('sha256', webhookSecret)
        .update(bodyStr)
        .digest('hex');

      if (expectedWebhookSig !== incomingSignature) {
        return res.status(400).json({ error: 'Invalid webhook signature' });
      }
    }

    // Webhook event received
    console.log('Razorpay webhook event:', req.body.event);
    return res.status(200).json({ status: 'ok' });
  }

  return res.status(400).json({ error: 'Invalid payment request' });
};
