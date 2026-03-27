import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";

import api from "../lib/api";
import { useAuth } from "../lib/auth";

export default function OrdersPage() {
  const { user } = useAuth();
  const navigate = useNavigate();
  const [orders, setOrders] = useState([]);
  const [products, setProducts] = useState([]);
  const [form, setForm] = useState({
    seller: "",
    delivery_type: "delivery",
    address: "",
    delivery_fee: "15000",
    items: [{ product: "", quantity: 1 }],
  });

  useEffect(() => {
    api.get("/products/")
      .then((response) => {
        const items = response.data.results || response.data;
        setProducts(items);
        if (items[0]) {
          setForm((current) => ({
            ...current,
            seller: items[0].seller,
            items: [{ product: items[0].id, quantity: 1 }],
          }));
        }
      })
      .catch(() => setProducts([]));
  }, []);

  useEffect(() => {
    if (!user) {
      return;
    }
    api.get("/orders/")
      .then((response) => setOrders(response.data.results || response.data))
      .catch(() => setOrders([]));
  }, [user]);

  async function handleSubmit(e) {
    e.preventDefault();
    if (!user) {
      navigate("/auth");
      return;
    }
    await api.post("/orders/", form);
    const response = await api.get("/orders/");
    setOrders(response.data.results || response.data);
  }

  return (
    <div className="page two-col">
      <section className="panel">
        <p className="eyebrow">Quick order</p>
        <h1>Create order</h1>
        <form className="form" onSubmit={handleSubmit}>
          <select
            className="input"
            value={form.items[0]?.product || ""}
            onChange={(e) => {
              const selected = products.find((product) => product.id === Number(e.target.value));
              setForm({
                ...form,
                seller: selected?.seller || "",
                items: [{ product: Number(e.target.value), quantity: 1 }],
              });
            }}
          >
            {products.map((product) => (
              <option key={product.id} value={product.id}>
                {product.name}
              </option>
            ))}
          </select>
          <input
            className="input"
            type="number"
            min="1"
            value={form.items[0]?.quantity || 1}
            onChange={(e) => setForm({ ...form, items: [{ ...form.items[0], quantity: Number(e.target.value) }] })}
          />
          <input className="input" placeholder="Delivery address" value={form.address} onChange={(e) => setForm({ ...form, address: e.target.value })} />
          <select className="input" value={form.delivery_type} onChange={(e) => setForm({ ...form, delivery_type: e.target.value })}>
            <option value="delivery">Delivery</option>
            <option value="pickup">Pickup</option>
            <option value="carrier">Carrier</option>
          </select>
          <button className="button" type="submit">Place order</button>
        </form>
      </section>
      <section className="panel">
        <p className="eyebrow">Live orders</p>
        <div className="list">
          {orders.map((order) => (
            <article className="list-item" key={order.id}>
              <div>
                <strong>Order #{order.id}</strong>
                <p>{order.address}</p>
              </div>
              <span className="badge">{order.status}</span>
            </article>
          ))}
        </div>
      </section>
    </div>
  );
}
