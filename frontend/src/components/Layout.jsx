import { Link, NavLink, Outlet } from "react-router-dom";
import { useTranslation } from "react-i18next";

import { useAuth } from "../lib/auth";

export default function Layout() {
  const { t, i18n } = useTranslation();
  const { user, logout } = useAuth();

  function changeLanguage(language) {
    localStorage.setItem("homefix_language", language);
    i18n.changeLanguage(language);
    window.location.reload();
  }

  return (
    <div className="shell">
      <header className="topbar">
        <Link className="brand" to="/">
          <span className="brand-mark">HF</span>
          <div>
            <strong>{t("brand")}</strong>
            <p>Build better. Faster.</p>
          </div>
        </Link>
        <nav className="nav">
          <NavLink to="/products">{t("products")}</NavLink>
          <NavLink to="/quotes">{t("quotes")}</NavLink>
          <NavLink to="/orders">{t("orders")}</NavLink>
          {user ? <NavLink to="/profile">{t("profile")}</NavLink> : null}
        </nav>
        <div className="actions">
          <select
            className="lang"
            defaultValue={localStorage.getItem("homefix_language") || "uz"}
            onChange={(e) => changeLanguage(e.target.value)}
          >
            <option value="uz">UZ</option>
            <option value="en">EN</option>
            <option value="ru">RU</option>
          </select>
          {user ? (
            <button className="ghost" onClick={logout}>
              {t("logout")}
            </button>
          ) : (
            <Link className="button" to="/auth">
              {t("login")}
            </Link>
          )}
        </div>
      </header>
      <main>
        <Outlet />
      </main>
    </div>
  );
}
