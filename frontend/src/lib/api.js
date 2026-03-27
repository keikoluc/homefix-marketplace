import axios from "axios";

const api = axios.create({
  baseURL: "/api",
});

api.interceptors.request.use((config) => {
  const access = localStorage.getItem("homefix_access");
  const language = localStorage.getItem("homefix_language") || "uz";
  if (access) {
    config.headers.Authorization = `Bearer ${access}`;
  }
  config.headers["Accept-Language"] = language;
  return config;
});

api.interceptors.response.use(
  (response) => response,
  async (error) => {
    const originalRequest = error.config;
    if (error.response?.status === 401 && !originalRequest._retry) {
      originalRequest._retry = true;
      const refresh = localStorage.getItem("homefix_refresh");
      if (!refresh) {
        return Promise.reject(error);
      }
      try {
        const response = await axios.post("/api/auth/refresh/", { refresh });
        localStorage.setItem("homefix_access", response.data.access);
        originalRequest.headers.Authorization = `Bearer ${response.data.access}`;
        return api(originalRequest);
      } catch (refreshError) {
        localStorage.removeItem("homefix_access");
        localStorage.removeItem("homefix_refresh");
        return Promise.reject(refreshError);
      }
    }
    return Promise.reject(error);
  }
);

export default api;
