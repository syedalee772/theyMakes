-- ============================================================================
-- TheyMakes AI Image Generation Platform - Supabase Production Schema
-- ============================================================================
-- Run this script in the Supabase SQL Editor (https://supabase.com/dashboard/project/_/sql)

-- 1. Enable UUID Extension
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- ----------------------------------------------------------------------------
-- 2. Profiles Table (extends Supabase auth.users)
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS public.profiles (
  id UUID PRIMARY KEY REFERENCES auth.users(id) ON DELETE CASCADE,
  email TEXT NOT NULL,
  username TEXT,
  avatar_url TEXT,
  role TEXT NOT NULL DEFAULT 'user' CHECK (role IN ('user', 'admin')),
  created_at TIMESTAMPTZ NOT NULL DEFAULT timezone('utc'::text, now()),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT timezone('utc'::text, now())
);

-- Index for quick lookup
CREATE INDEX IF NOT EXISTS idx_profiles_role ON public.profiles(role);
CREATE INDEX IF NOT EXISTS idx_profiles_email ON public.profiles(email);

-- ----------------------------------------------------------------------------
-- 3. Memberships Table (Tracks Free vs Pro Tier status)
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS public.memberships (
  user_id UUID PRIMARY KEY REFERENCES public.profiles(id) ON DELETE CASCADE,
  tier TEXT NOT NULL DEFAULT 'free' CHECK (tier IN ('free', 'pro')),
  status TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('active', 'canceled', 'past_due', 'paused')),
  started_at TIMESTAMPTZ NOT NULL DEFAULT timezone('utc'::text, now()),
  expires_at TIMESTAMPTZ,
  updated_at TIMESTAMPTZ NOT NULL DEFAULT timezone('utc'::text, now())
);

CREATE INDEX IF NOT EXISTS idx_memberships_tier ON public.memberships(tier, status);

-- ----------------------------------------------------------------------------
-- 4. Daily Usage Table (Tracks generations per day)
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS public.daily_usage (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID NOT NULL REFERENCES public.profiles(id) ON DELETE CASCADE,
  usage_date DATE NOT NULL DEFAULT CURRENT_DATE,
  generations_count INT NOT NULL DEFAULT 0 CHECK (generations_count >= 0),
  last_generation_at TIMESTAMPTZ DEFAULT timezone('utc'::text, now()),
  UNIQUE (user_id, usage_date)
);

CREATE INDEX IF NOT EXISTS idx_daily_usage_user_date ON public.daily_usage(user_id, usage_date);

-- ----------------------------------------------------------------------------
-- 5. Generations Table (AI image generation history)
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS public.generations (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID NOT NULL REFERENCES public.profiles(id) ON DELETE CASCADE,
  prompt TEXT NOT NULL,
  model_used TEXT NOT NULL,
  aspect_ratio TEXT NOT NULL DEFAULT '1:1',
  image_url TEXT NOT NULL,
  storage_path TEXT,
  is_deleted BOOLEAN NOT NULL DEFAULT false,
  created_at TIMESTAMPTZ NOT NULL DEFAULT timezone('utc'::text, now())
);

CREATE INDEX IF NOT EXISTS idx_generations_user_created ON public.generations(user_id, created_at DESC) WHERE is_deleted = false;

-- ----------------------------------------------------------------------------
-- 6. Credit Transactions Table (Audit trail for credit deductions & refunds)
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS public.credit_transactions (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID NOT NULL REFERENCES public.profiles(id) ON DELETE CASCADE,
  amount INT NOT NULL,
  type TEXT NOT NULL CHECK (type IN ('generation_deduct', 'generation_refund', 'daily_refill', 'admin_adjustment', 'pro_bonus')),
  description TEXT,
  created_at TIMESTAMPTZ NOT NULL DEFAULT timezone('utc'::text, now())
);

CREATE INDEX IF NOT EXISTS idx_credit_transactions_user ON public.credit_transactions(user_id, created_at DESC);

-- ----------------------------------------------------------------------------
-- 7. Saved Prompts Table (User favorites from prompt library)
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS public.saved_prompts (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID NOT NULL REFERENCES public.profiles(id) ON DELETE CASCADE,
  prompt_id TEXT,
  title TEXT NOT NULL,
  prompt_text TEXT NOT NULL,
  image_url TEXT,
  category TEXT,
  created_at TIMESTAMPTZ NOT NULL DEFAULT timezone('utc'::text, now()),
  UNIQUE (user_id, prompt_text)
);

CREATE INDEX IF NOT EXISTS idx_saved_prompts_user ON public.saved_prompts(user_id, created_at DESC);

-- ----------------------------------------------------------------------------
-- 8. Payments Table (Razorpay subscriptions / one-time upgrades)
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS public.payments (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID NOT NULL REFERENCES public.profiles(id) ON DELETE CASCADE,
  razorpay_order_id TEXT UNIQUE,
  razorpay_payment_id TEXT UNIQUE,
  razorpay_signature TEXT,
  amount INT NOT NULL, -- In paisa (₹199 = 19900)
  currency TEXT NOT NULL DEFAULT 'INR',
  plan_tier TEXT NOT NULL DEFAULT 'pro',
  status TEXT NOT NULL DEFAULT 'created' CHECK (status IN ('created', 'authorized', 'captured', 'refunded', 'failed')),
  created_at TIMESTAMPTZ NOT NULL DEFAULT timezone('utc'::text, now())
);

CREATE INDEX IF NOT EXISTS idx_payments_user ON public.payments(user_id, created_at DESC);

-- ----------------------------------------------------------------------------
-- 9. App Settings Table (Dynamic configuration & limits)
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS public.app_settings (
  key TEXT PRIMARY KEY,
  value JSONB NOT NULL,
  description TEXT,
  updated_at TIMESTAMPTZ NOT NULL DEFAULT timezone('utc'::text, now())
);

-- Seed initial settings
INSERT INTO public.app_settings (key, value, description)
VALUES 
  ('free_tier_limits', '{"daily_generations": 3, "models": ["@cf/black-forest-labs/flux-1-schnell"]}', 'Daily generation allowance for Free members'),
  ('pro_tier_limits', '{"daily_generations": 50, "price_inr": 199, "models": ["@cf/black-forest-labs/flux-1-schnell", "@cf/stabilityai/stable-diffusion-xl-base-1.0"]}', 'Daily generation allowance for Pro members'),
  ('maintenance_mode', 'false', 'Global flag to pause AI generation during maintenance')
ON CONFLICT (key) DO NOTHING;

-- ----------------------------------------------------------------------------
-- 10. ROW LEVEL SECURITY (RLS) POLICIES
-- ----------------------------------------------------------------------------
ALTER TABLE public.profiles ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.memberships ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.daily_usage ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.generations ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.credit_transactions ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.saved_prompts ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.payments ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.app_settings ENABLE ROW LEVEL SECURITY;

-- Helper function to check if current user is an admin
CREATE OR REPLACE FUNCTION public.is_admin()
RETURNS BOOLEAN AS $$
BEGIN
  RETURN EXISTS (
    SELECT 1 FROM public.profiles
    WHERE id = auth.uid() AND role = 'admin'
  );
END;
$$ LANGUAGE plpgsql SECURITY DEFINER;

-- Profiles Policies
CREATE POLICY "Users can view own profile" ON public.profiles
  FOR SELECT USING (auth.uid() = id OR public.is_admin());

CREATE POLICY "Users can update own profile" ON public.profiles
  FOR UPDATE USING (auth.uid() = id);

-- Memberships Policies
CREATE POLICY "Users can view own membership" ON public.memberships
  FOR SELECT USING (auth.uid() = user_id OR public.is_admin());

-- Daily Usage Policies
CREATE POLICY "Users can view own daily usage" ON public.daily_usage
  FOR SELECT USING (auth.uid() = user_id OR public.is_admin());

-- Generations Policies
CREATE POLICY "Users can view own non-deleted generations" ON public.generations
  FOR SELECT USING ((auth.uid() = user_id AND is_deleted = false) OR public.is_admin());

CREATE POLICY "Users can update (soft delete) own generations" ON public.generations
  FOR UPDATE USING (auth.uid() = user_id);

CREATE POLICY "Users can delete own generations" ON public.generations
  FOR DELETE USING (auth.uid() = user_id);

-- Credit Transactions Policies
CREATE POLICY "Users can view own credit transactions" ON public.credit_transactions
  FOR SELECT USING (auth.uid() = user_id OR public.is_admin());

-- Saved Prompts Policies
CREATE POLICY "Users can manage own saved prompts" ON public.saved_prompts
  FOR ALL USING (auth.uid() = user_id);

-- Payments Policies
CREATE POLICY "Users can view own payments" ON public.payments
  FOR SELECT USING (auth.uid() = user_id OR public.is_admin());

-- App Settings Policies
CREATE POLICY "Anyone can read app settings" ON public.app_settings
  FOR SELECT USING (true);

CREATE POLICY "Admins can update app settings" ON public.app_settings
  FOR ALL USING (public.is_admin());

-- ----------------------------------------------------------------------------
-- 11. AUTOMATIC PROFILE & MEMBERSHIP CREATION ON AUTH SIGNUP
-- ----------------------------------------------------------------------------
CREATE OR REPLACE FUNCTION public.handle_new_user()
RETURNS TRIGGER AS $$
DECLARE
  v_username TEXT;
BEGIN
  -- Extract initial username from email if not provided in raw_user_meta_data
  v_username := COALESCE(
    NEW.raw_user_meta_data->>'username',
    split_part(NEW.email, '@', 1)
  );

  -- Insert profile
  INSERT INTO public.profiles (id, email, username, avatar_url, role)
  VALUES (
    NEW.id,
    NEW.email,
    v_username,
    NEW.raw_user_meta_data->>'avatar_url',
    'user'
  )
  ON CONFLICT (id) DO NOTHING;

  -- Insert free membership
  INSERT INTO public.memberships (user_id, tier, status)
  VALUES (NEW.id, 'free', 'active')
  ON CONFLICT (user_id) DO NOTHING;

  RETURN NEW;
END;
$$ LANGUAGE plpgsql SECURITY DEFINER;

DROP TRIGGER IF EXISTS on_auth_user_created ON auth.users;
CREATE TRIGGER on_auth_user_created
  AFTER INSERT ON auth.users
  FOR EACH ROW EXECUTE FUNCTION public.handle_new_user();

-- ----------------------------------------------------------------------------
-- 12. ATOMIC CREDIT VERIFICATION & DEDUCTION PROCEDURE
-- ----------------------------------------------------------------------------
CREATE OR REPLACE FUNCTION public.deduct_generation_credit(
  p_user_id UUID,
  p_max_daily INT
)
RETURNS JSONB AS $$
DECLARE
  v_today DATE := CURRENT_DATE;
  v_current_count INT;
  v_remaining INT;
BEGIN
  -- Ensure row exists for today
  INSERT INTO public.daily_usage (user_id, usage_date, generations_count, last_generation_at)
  VALUES (p_user_id, v_today, 0, timezone('utc'::text, now()))
  ON CONFLICT (user_id, usage_date) DO NOTHING;

  -- Lock and fetch current usage
  SELECT generations_count INTO v_current_count
  FROM public.daily_usage
  WHERE user_id = p_user_id AND usage_date = v_today
  FOR UPDATE;

  -- Check limit
  IF v_current_count >= p_max_daily THEN
    RETURN jsonb_build_object(
      'allowed', false,
      'error', 'Daily limit reached',
      'used', v_current_count,
      'limit', p_max_daily,
      'remaining', 0
    );
  END IF;

  -- Deduct credit (increment usage count)
  UPDATE public.daily_usage
  SET generations_count = generations_count + 1,
      last_generation_at = timezone('utc'::text, now())
  WHERE user_id = p_user_id AND usage_date = v_today;

  v_remaining := p_max_daily - (v_current_count + 1);

  -- Record audit transaction
  INSERT INTO public.credit_transactions (user_id, amount, type, description)
  VALUES (p_user_id, -1, 'generation_deduct', 'AI Image generation credit deducted');

  RETURN jsonb_build_object(
    'allowed', true,
    'used', v_current_count + 1,
    'limit', p_max_daily,
    'remaining', v_remaining
  );
END;
$$ LANGUAGE plpgsql SECURITY DEFINER;

-- ----------------------------------------------------------------------------
-- 13. REFUND PROCEDURE ON FAILED GENERATION
-- ----------------------------------------------------------------------------
CREATE OR REPLACE FUNCTION public.refund_generation_credit(
  p_user_id UUID,
  p_reason TEXT DEFAULT 'Generation failed'
)
RETURNS VOID AS $$
DECLARE
  v_today DATE := CURRENT_DATE;
BEGIN
  UPDATE public.daily_usage
  SET generations_count = GREATEST(0, generations_count - 1)
  WHERE user_id = p_user_id AND usage_date = v_today;

  INSERT INTO public.credit_transactions (user_id, amount, type, description)
  VALUES (p_user_id, 1, 'generation_refund', p_reason);
END;
$$ LANGUAGE plpgsql SECURITY DEFINER;

-- ----------------------------------------------------------------------------
-- 14. SUPABASE STORAGE BUCKET CONFIGURATION NOTE
-- ----------------------------------------------------------------------------
-- Please create two buckets in Supabase Dashboard -> Storage:
-- 1. "generated-images" (Public or Private with signed URL access)
-- 2. "avatars" (Public)
