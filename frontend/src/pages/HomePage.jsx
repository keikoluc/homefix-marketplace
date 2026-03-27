import { Link } from "react-router-dom";
import { useEffect, useState } from "react";
import { useTranslation } from "react-i18next";

import api from "../lib/api";

export default function HomePage() {
  const { t } = useTranslation();
  const [products, setProducts] = useState([]);

  useEffect(() => {
    api.get("/products/?is_featured=true")
      .then((response) => setProducts(response.data.results || response.data))
      .catch(() => setProducts([]));
  }, []);

  return (
    <div className="page">
      <section className="hero">
        <div>
          <p className="eyebrow">{t("sellers")}</p>
          <h1>{t("heroTitle")}</h1>
          <p className="hero-copy">{t("heroText")}</p>
          <div className="hero-actions">
            <Link className="button" to="/products">{t("products")}</Link>
            <Link className="ghost" to="/quotes/new">{t("addQuote")}</Link>
          </div>
        </div>
        <div className="stats-card">
          <span>24/7</span>
          <strong>Delivery + Quote Support</strong>
          <p>JWT auth, seller catalog va real order flow tayyor.</p>
        </div>
      </section>

      <section className="section">
        <div className="section-head">
          <h2>{t("featured")}</h2>
          <Link to="/products">View all</Link>
        </div>
        <div className="grid cards">
          {products.map((product) => (
            <article className="card" key={product.id}>
              <div className="card-media" />
              <p className="muted">{product.category_name || "Category"}</p>
              <h3>{product.name}</h3>
              <p>{product.description}</p>
              <div className="card-meta">
                <strong>{product.discounted_price} UZS</strong>
                <span>{product.seller_name}</span>
              </div>
            </article>
          ))}
        </div>
      </section>
    </div>
  );
}
