/**
 * TheyMakes AI Platform - Client-side Supabase Auth & Session Manager
 */
(function() {
  // Public credentials - injected from environment or runtime config
  // In production on Vercel, these can also be loaded via /api/config or window.THEYMAKES_CONFIG
  const DEFAULT_SUPABASE_URL = window.THEYMAKES_CONFIG?.SUPABASE_URL || '';
  const DEFAULT_SUPABASE_ANON = window.THEYMAKES_CONFIG?.SUPABASE_ANON_KEY || '';

  let client = null;
  let currentUser = null;
  let currentProfile = null;
  let authListeners = [];

  function initClient() {
    if (client) return client;
    const url = window.THEYMAKES_CONFIG?.SUPABASE_URL || DEFAULT_SUPABASE_URL;
    const anon = window.THEYMAKES_CONFIG?.SUPABASE_ANON_KEY || DEFAULT_SUPABASE_ANON;
    if (typeof window.supabase !== 'undefined' && url && anon) {
      try {
        client = window.supabase.createClient(url, anon);
        try { localStorage.removeItem('theymakes_demo_user'); } catch(_) {}
      } catch (e) {
        console.warn('Failed to initialize Supabase client:', e);
      }
    }
    return client;
  }

  const AuthManager = {
    getClient: initClient,

    async getSession() {
      const sb = initClient();
      if (!sb) {
        // Return local mock session if in demo mode
        const demo = localStorage.getItem('theymakes_demo_user');
        return demo ? JSON.parse(demo) : null;
      }
      try {
        const { data: { session }, error } = await sb.auth.getSession();
        if (error) throw error;
        return session;
      } catch (err) {
        console.error('Error fetching session:', err);
        return null;
      }
    },

    async getUser() {
      const session = await this.getSession();
      if (!session) return null;
      return session.user || session;
    },

    async getAuthToken() {
      const session = await this.getSession();
      return session?.access_token || 'demo-token';
    },

    async signIn(email, password) {
      const sb = initClient();
      if (!sb) {
        // Demo fallback
        const mockUser = {
          id: 'demo-user-123',
          email,
          user_metadata: { username: email.split('@')[0] },
          access_token: 'demo-token'
        };
        localStorage.setItem('theymakes_demo_user', JSON.stringify({ user: mockUser, access_token: 'demo-token' }));
        this._notifyAuthChange('SIGNED_IN', mockUser);
        return { user: mockUser, error: null };
      }
      const { data, error } = await sb.auth.signInWithPassword({ email, password });
      if (!error && data?.user) {
        this._notifyAuthChange('SIGNED_IN', data.user);
      }
      return { data, error };
    },

    async signUp(email, password, username) {
      const sb = initClient();
      if (!sb) {
        const mockUser = {
          id: 'demo-user-123',
          email,
          user_metadata: { username: username || email.split('@')[0] },
          access_token: 'demo-token'
        };
        localStorage.setItem('theymakes_demo_user', JSON.stringify({ user: mockUser, access_token: 'demo-token' }));
        this._notifyAuthChange('SIGNED_IN', mockUser);
        return { user: mockUser, error: null };
      }
      const { data, error } = await sb.auth.signUp({
        email,
        password,
        options: {
          data: { username: username || email.split('@')[0] }
        }
      });
      if (!error && data?.user) {
        this._notifyAuthChange('SIGNED_IN', data.user);
      }
      return { data, error };
    },

    async signInWithGoogle() {
      const sb = initClient();
      if (!sb) {
        alert('Supabase credentials are required for Google OAuth. Please configure .env');
        return;
      }
      const { data, error } = await sb.auth.signInWithOAuth({
        provider: 'google',
        options: {
          redirectTo: window.location.origin + '/dashboard.html'
        }
      });
      return { data, error };
    },

    async resetPassword(email) {
      const sb = initClient();
      if (!sb) {
        return { error: null, message: 'Password reset link sent (demo)' };
      }
      return await sb.auth.resetPasswordForEmail(email, {
        redirectTo: window.location.origin + '/dashboard.html#reset-password'
      });
    },

    async signOut() {
      const sb = initClient();
      if (sb) {
        await sb.auth.signOut();
      }
      localStorage.removeItem('theymakes_demo_user');
      this._notifyAuthChange('SIGNED_OUT', null);
      window.location.reload();
    },

    onAuthChange(callback) {
      authListeners.push(callback);
      const sb = initClient();
      if (sb) {
        sb.auth.onAuthStateChange((event, session) => {
          callback(event, session?.user || null);
        });
      }
    },

    _notifyAuthChange(event, user) {
      authListeners.forEach(fn => {
        try { fn(event, user); } catch(e) {}
      });
    }
  };

  window.TheyMakesAuth = AuthManager;
})();
