import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";

import api from "../lib/api";
import { useAuth } from "../lib/auth";

export default function QuotesPage() {
  const { user } = useAuth();
  const navigate = useNavigate();
  const [quotes, setQuotes] = useState([]);
  const [form, setForm] = useState({
    title: "",
    area: "",
    address: "",
    details: "",
  });

  useEffect(() => {
    if (!user) {
      return;
    }
    api.get("/quotes/")
      .then((response) => setQuotes(response.data.results || response.data))
      .catch(() => setQuotes([]));
  }, [user]);

  async function handleSubmit(e) {
    e.preventDefault();
    if (!user) {
      navigate("/auth");
      return;
    }
    await api.post("/quotes/", form);
    const response = await api.get("/quotes/");
    setQuotes(response.data.results || response.data);
    setForm({ title: "", area: "", address: "", details: "" });
  }

  return (
    <div className="page two-col">
      <section className="panel">
        <p className="eyebrow">Quote request</p>
        <h1>Project estimate</h1>
        <form className="form" onSubmit={handleSubmit}>
          <input className="input" placeholder="Kitchen renovation" value={form.title} onChange={(e) => setForm({ ...form, title: e.target.value })} />
          <input className="input" placeholder="Area in m2" value={form.area} onChange={(e) => setForm({ ...form, area: e.target.value })} />
          <input className="input" placeholder="Address" value={form.address} onChange={(e) => setForm({ ...form, address: e.target.value })} />
          <textarea className="input textarea" placeholder="What needs to be done?" value={form.details} onChange={(e) => setForm({ ...form, details: e.target.value })} />
          <button className="button" type="submit">Send quote</button>
        </form>
      </section>
      <section className="panel">
        <p className="eyebrow">Your requests</p>
        <div className="list">
          {quotes.map((quote) => (
            <article className="list-item" key={quote.id}>
              <div>
                <strong>{quote.title}</strong>
                <p>{quote.address}</p>
              </div>
              <span className="badge">{quote.status}</span>
            </article>
          ))}
        </div>
      </section>
    </div>
  );
}
