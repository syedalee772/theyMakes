# TheyMakes — AI Platform Deployment & Setup Guide

This guide walks you through deploying your upgraded **TheyMakes AI Image Generation Platform** to Vercel with free hosting and setting up Supabase, Cloudflare Workers AI, and future Razorpay payments.

---

## Architecture Overview

- **Frontend**: High-performance static HTML5 + Modern CSS + Vanilla JS with Glassmorphism aesthetic, theme persistence (Dark/Light), split-view studio modal, and non-stop infinite marquee.
- **Backend API**: Node.js Serverless Functions (`/api/*`) running natively on Vercel:
  - `/api/generate.js`: Secure AI image generator communicating with Cloudflare Workers AI.
  - `/api/credits.js`: Real-time daily usage and credit balance manager.
  - `/api/membership.js`: User profile, tier status (Free / Pro), and statistics.
  - `/api/admin.js`: Administrator controls, metrics, and credit adjustments.
  - `/api/payments/razorpay.js`: Future-ready Razorpay payment adapter with HMAC SHA256 signature verification.
- **Database & Auth**: Supabase (PostgreSQL with Row Level Security, Supabase Auth, Storage).
- **AI Provider**: Cloudflare Workers AI (FLUX.1 Schnell `@cf/black-forest-labs/flux-1-schnell` with free daily tier).

---

## 1. Supabase Setup (Free Tier)

1. Create a free account at [Supabase.com](https://supabase.com).
2. Create a new project (e.g. `theymakes-ai`).
3. Open the **SQL Editor** from the left navigation.
4. Copy the entire contents of [`supabase_schema.sql`](supabase_schema.sql) and click **Run**.
   - This sets up all 8 tables (`profiles`, `memberships`, `daily_usage`, `generations`, `credit_transactions`, `saved_prompts`, `payments`, `app_settings`), indexes, RLS security policies, and the automatic signup trigger.
5. Create Storage Buckets:
   - Navigate to **Storage** in Supabase.
   - Create a bucket named `generated-images` (make it Public or Private).
   - Create a bucket named `avatars` (make it Public).
6. Copy your API Keys:
   - Go to **Project Settings** -> **API**.
   - Note down:
     - `Project URL`
     - `anon public` key
     - `service_role secret` key (Backend only — never expose to users).

---

## 2. Cloudflare Workers AI Setup (Free Tier)

1. Sign up or log in at [dash.cloudflare.com](https://dash.cloudflare.com).
2. In the dashboard, click **Workers & Pages** -> **Overview**.
3. On the right sidebar, copy your **Account ID**.
4. Create an API Token:
   - Go to [dash.cloudflare.com/profile/api-tokens](https://dash.cloudflare.com/profile/api-tokens).
   - Click **Create Token** -> use **Create Custom Token**.
   - Name: `TheyMakes-AI-Worker`.
   - Permissions: Select **Account** -> **Workers AI** -> **Edit** (or Read).
   - Click **Continue to summary** and **Create Token**.
   - Copy the generated API Token.

---

## 3. Vercel Deployment (Step-by-Step)

### Option A: Via GitHub (Recommended)
1. Push your repository to your GitHub account:
   ```bash
   git add .
   git commit -m "Deploy TheyMakes AI Platform"
   git push origin main
   ```
2. Log in to [Vercel](https://vercel.com) and click **Add New...** -> **Project**.
3. Import your GitHub repository.
4. In **Project Settings** -> **Environment Variables**, add the following keys from `.env.example`:
   - `SUPABASE_URL` = `https://your-project-id.supabase.co`
   - `SUPABASE_ANON_KEY` = `your_anon_key`
   - `SUPABASE_SERVICE_ROLE_KEY` = `your_service_role_key`
   - `NEXT_PUBLIC_SUPABASE_URL` = `https://your-project-id.supabase.co`
   - `NEXT_PUBLIC_SUPABASE_ANON_KEY` = `your_anon_key`
   - `CLOUDFLARE_ACCOUNT_ID` = `your_cloudflare_account_id`
   - `CLOUDFLARE_API_TOKEN` = `your_cloudflare_api_token`
   - `DEFAULT_AI_MODEL` = `@cf/black-forest-labs/flux-1-schnell`
   - `FREE_DAILY_CREDITS` = `3`
   - `PRO_DAILY_CREDITS` = `50`
   - `PRO_MONTHLY_PRICE_INR` = `199`
   - `ADMIN_EMAILS` = `your-email@domain.com`
   - `PAYMENTS_ENABLED` = `false`
5. Click **Deploy**. Vercel will build and assign you a free production URL: `https://your-project.vercel.app`.

### Option B: Via Vercel CLI
```bash
npm install -g vercel
vercel login
vercel
vercel --prod
```

---

## 4. Vercel Commercial Terms & Monetization Advisory

> [!IMPORTANT]
> **Vercel Hobby Plan vs Vercel Pro Plan:**
> - **Vercel Hobby (Free)**: Officially designated for personal, non-commercial, hobby, or portfolio websites.
> - **TheyMakes Launch Mode**: Currently, `PAYMENTS_ENABLED="false"`, meaning users can test the Free plan (3 credits/day), browse prompts, and join the Pro early access waitlist. This is **100% compliant** with Vercel's Hobby plan.
> - **Commercial Activation**: Once you set `PAYMENTS_ENABLED="true"` and begin collecting real subscription revenue (₹199/month) via Razorpay, Vercel's Terms of Service require upgrading to **Vercel Pro ($20/month per member)**.
> - **Alternative Free Commercial Option**: If you do not wish to pay $20/month to Vercel when monetizing, you can host the frontend and serverless endpoints on **Cloudflare Pages + Cloudflare Workers**, which allows commercial transactions on its free plan.

---

## 5. Activating Live Razorpay Payments (When Ready)

The payment architecture in [`api/payments/razorpay.js`](api/payments/razorpay.js) is 100% complete with HMAC SHA256 cryptographic verification. To activate live payments in the future:

1. Create a merchant account at [Razorpay.com](https://razorpay.com).
2. Generate your **Key ID** and **Key Secret** in Dashboard -> Settings -> API Keys.
3. In your Vercel Environment Variables:
   - Change `PAYMENTS_ENABLED` to `"true"`.
   - Set `RAZORPAY_KEY_ID` to your live key `rzp_live_...`.
   - Set `RAZORPAY_KEY_SECRET` to your live secret.
4. Redeploy or restart Vercel. The "Upgrade to Pro" button will automatically switch from the Early Access modal to live Razorpay checkout!
