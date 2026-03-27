import { useEffect, useState } from "react";
import { Navigate } from "react-router-dom";

import api from "../lib/api";
import { useAuth } from "../lib/auth";

export default function ProfilePage() {
  const { user, refreshUser } = useAuth();
  const [form, setForm] = useState({
    first_name: "",
    last_name: "",
    phone: "",
    region: "",
    district: "",
    address: "",
    preferred_language: "uz",
  });

  useEffect(() => {
    if (user) {
      setForm({
        first_name: user.first_name || "",
        last_name: user.last_name || "",
        phone: user.phone || "",
        region: user.region || "",
        district: user.district || "",
        address: user.address || "",
        preferred_language: user.preferred_language || "uz",
      });
    }
  }, [user]);

  if (!user) {
    return <Navigate to="/auth" replace />;
  }

  async function handleSubmit(e) {
    e.preventDefault();
    await api.patch("/auth/me/", form);
    await refreshUser();
  }

  return (
    <div className="page two-col">
      <section className="panel">
        <p className="eyebrow">Account</p>
        <h1>{user.email}</h1>
        <p>Role: {user.role}</p>
        <p>Verified: {user.is_verified ? "Yes" : "No"}</p>
      </section>
      <section className="panel">
        <p className="eyebrow">Edit profile</p>
        <form className="form" onSubmit={handleSubmit}>
          <input className="input" value={form.first_name} onChange={(e) => setForm({ ...form, first_name: e.target.value })} placeholder="First name" />
          <input className="input" value={form.last_name} onChange={(e) => setForm({ ...form, last_name: e.target.value })} placeholder="Last name" />
          <input className="input" value={form.phone} onChange={(e) => setForm({ ...form, phone: e.target.value })} placeholder="Phone" />
          <input className="input" value={form.region} onChange={(e) => setForm({ ...form, region: e.target.value })} placeholder="Region" />
          <input className="input" value={form.district} onChange={(e) => setForm({ ...form, district: e.target.value })} placeholder="District" />
          <textarea className="input textarea" value={form.address} onChange={(e) => setForm({ ...form, address: e.target.value })} placeholder="Address" />
          <button className="button" type="submit">Save changes</button>
        </form>
      </section>
    </div>
  );
}
