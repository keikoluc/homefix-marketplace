import { useState } from "react";
import { useNavigate } from "react-router-dom";

import { useAuth } from "../lib/auth";

const initialRegister = {
  email: "",
  password: "",
  first_name: "",
  last_name: "",
  role: "customer",
  preferred_language: "uz",
  seller_profile: {
    business_name: "",
    business_address: "",
    phone: "",
    email: "",
    description: "",
  },
};

export default function AuthPage() {
  const { login, register } = useAuth();
  const navigate = useNavigate();
  const [isRegister, setIsRegister] = useState(false);
  const [loginForm, setLoginForm] = useState({ email: "", password: "" });
  const [registerForm, setRegisterForm] = useState(initialRegister);
  const [error, setError] = useState("");

  async function handleLogin(e) {
    e.preventDefault();
    try {
      setError("");
      await login(loginForm);
      navigate("/profile");
    } catch {
      setError("Login failed");
    }
  }

  async function handleRegister(e) {
    e.preventDefault();
    try {
      setError("");
      await register(registerForm);
      navigate("/profile");
    } catch {
      setError("Registration failed");
    }
  }

  return (
    <div className="centered-page">
      <div className="auth-card">
        <div className="auth-toggle">
          <button className={!isRegister ? "active" : ""} onClick={() => setIsRegister(false)}>
            Login
          </button>
          <button className={isRegister ? "active" : ""} onClick={() => setIsRegister(true)}>
            Register
          </button>
        </div>
        {error ? <p className="error">{error}</p> : null}
        {!isRegister ? (
          <form className="form" onSubmit={handleLogin}>
            <input className="input" placeholder="Email" value={loginForm.email} onChange={(e) => setLoginForm({ ...loginForm, email: e.target.value })} />
            <input className="input" placeholder="Password" type="password" value={loginForm.password} onChange={(e) => setLoginForm({ ...loginForm, password: e.target.value })} />
            <button className="button" type="submit">Login</button>
          </form>
        ) : (
          <form className="form" onSubmit={handleRegister}>
            <input className="input" placeholder="Email" value={registerForm.email} onChange={(e) => setRegisterForm({ ...registerForm, email: e.target.value })} />
            <input className="input" placeholder="Password" type="password" value={registerForm.password} onChange={(e) => setRegisterForm({ ...registerForm, password: e.target.value })} />
            <input className="input" placeholder="First name" value={registerForm.first_name} onChange={(e) => setRegisterForm({ ...registerForm, first_name: e.target.value })} />
            <input className="input" placeholder="Last name" value={registerForm.last_name} onChange={(e) => setRegisterForm({ ...registerForm, last_name: e.target.value })} />
            <select className="input" value={registerForm.role} onChange={(e) => setRegisterForm({ ...registerForm, role: e.target.value })}>
              <option value="customer">Customer</option>
              <option value="seller">Seller</option>
            </select>
            {registerForm.role === "seller" ? (
              <>
                <input
                  className="input"
                  placeholder="Business name"
                  value={registerForm.seller_profile.business_name}
                  onChange={(e) =>
                    setRegisterForm({
                      ...registerForm,
                      seller_profile: {
                        ...registerForm.seller_profile,
                        business_name: e.target.value,
                        email: registerForm.email || registerForm.seller_profile.email,
                      },
                    })
                  }
                />
                <input
                  className="input"
                  placeholder="Business address"
                  value={registerForm.seller_profile.business_address}
                  onChange={(e) =>
                    setRegisterForm({
                      ...registerForm,
                      seller_profile: {
                        ...registerForm.seller_profile,
                        business_address: e.target.value,
                      },
                    })
                  }
                />
                <input
                  className="input"
                  placeholder="Business phone"
                  value={registerForm.seller_profile.phone}
                  onChange={(e) =>
                    setRegisterForm({
                      ...registerForm,
                      seller_profile: {
                        ...registerForm.seller_profile,
                        phone: e.target.value,
                      },
                    })
                  }
                />
                <textarea
                  className="input textarea"
                  placeholder="Business description"
                  value={registerForm.seller_profile.description}
                  onChange={(e) =>
                    setRegisterForm({
                      ...registerForm,
                      seller_profile: {
                        ...registerForm.seller_profile,
                        description: e.target.value,
                      },
                    })
                  }
                />
              </>
            ) : null}
            <button className="button" type="submit">Create account</button>
          </form>
        )}
      </div>
    </div>
  );
}
