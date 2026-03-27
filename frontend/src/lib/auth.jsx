import { createContext, useContext, useEffect, useState } from "react";

import api from "./api";

const AuthContext = createContext(null);

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  async function fetchMe() {
    try {
      const response = await api.get("/auth/me/");
      setUser(response.data);
    } catch {
      setUser(null);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    if (localStorage.getItem("homefix_access")) {
      fetchMe();
    } else {
      setLoading(false);
    }
  }, []);

  async function login(credentials) {
    const response = await api.post("/auth/login/", credentials);
    localStorage.setItem("homefix_access", response.data.access);
    localStorage.setItem("homefix_refresh", response.data.refresh);
    await fetchMe();
  }

  async function register(payload) {
    await api.post("/auth/register/", payload);
    await login({ email: payload.email, password: payload.password });
  }

  function logout() {
    localStorage.removeItem("homefix_access");
    localStorage.removeItem("homefix_refresh");
    setUser(null);
  }

  return (
    <AuthContext.Provider value={{ user, loading, login, register, logout, refreshUser: fetchMe }}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  return useContext(AuthContext);
}
