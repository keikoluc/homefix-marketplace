import { useEffect, useState } from "react";

import api from "../lib/api";

export default function ProductsPage() {
  const [products, setProducts] = useState([]);
  const [search, setSearch] = useState("");

  useEffect(() => {
    api.get(`/products/${search ? `?search=${encodeURIComponent(search)}` : ""}`)
      .then((response) => setProducts(response.data.results || response.data))
      .catch(() => setProducts([]));
  }, [search]);

  return (
    <div className="page">
      <section className="section-head standalone">
        <div>
          <p className="eyebrow">Catalog</p>
          <h1>Products</h1>
        </div>
        <input
          className="input search"
          value={search}
          onChange={(e) => setSearch(e.target.value)}
          placeholder="Paint, laminate, lighting..."
        />
      </section>
      <div className="grid cards">
        {products.map((product) => (
          <article className="card" key={product.id}>
            <div className="card-media accent-two" />
            <p className="muted">{product.category_name || "Category"}</p>
            <h3>{product.name}</h3>
            <p>{product.description}</p>
            <div className="stack-row">
              <strong>{product.discounted_price} UZS</strong>
              <span>{product.stock_qty} in stock</span>
            </div>
          </article>
        ))}
      </div>
    </div>
  );
}
