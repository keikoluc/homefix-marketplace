import i18n from "i18next";
import { initReactI18next } from "react-i18next";

const resources = {
  uz: {
    translation: {
      brand: "HomeFix",
      heroTitle: "Uy ta'miri uchun haqiqiy marketplace",
      heroText: "Material toping, quote oling, buyurtma bering va yetkazib berishni boshqaring.",
      products: "Mahsulotlar",
      featured: "Tavsiya etilgan mahsulotlar",
      quotes: "So'rovlar",
      orders: "Buyurtmalar",
      profile: "Profil",
      login: "Kirish",
      register: "Ro'yxatdan o'tish",
      logout: "Chiqish",
      sellers: "Ishonchli sellerlar",
      quoteCta: "Remontingiz uchun bepul quote oling",
      price: "Narx",
      status: "Holat",
      addQuote: "Quote yuborish",
      language: "Til",
      welcome: "Xush kelibsiz"
    }
  },
  en: {
    translation: {
      brand: "HomeFix",
      heroTitle: "A real marketplace for home improvement",
      heroText: "Find materials, request quotes, place orders and manage delivery.",
      products: "Products",
      featured: "Featured products",
      quotes: "Quotes",
      orders: "Orders",
      profile: "Profile",
      login: "Login",
      register: "Register",
      logout: "Logout",
      sellers: "Trusted sellers",
      quoteCta: "Request a free quote for your renovation",
      price: "Price",
      status: "Status",
      addQuote: "Send quote",
      language: "Language",
      welcome: "Welcome"
    }
  },
  ru: {
    translation: {
      brand: "HomeFix",
      heroTitle: "Настоящий маркетплейс для ремонта дома",
      heroText: "Находите материалы, запрашивайте сметы, оформляйте заказы и доставку.",
      products: "Товары",
      featured: "Рекомендуемые товары",
      quotes: "Сметы",
      orders: "Заказы",
      profile: "Профиль",
      login: "Вход",
      register: "Регистрация",
      logout: "Выход",
      sellers: "Надежные продавцы",
      quoteCta: "Получите бесплатную смету для ремонта",
      price: "Цена",
      status: "Статус",
      addQuote: "Отправить смету",
      language: "Язык",
      welcome: "Добро пожаловать"
    }
  }
};

i18n.use(initReactI18next).init({
  resources,
  lng: localStorage.getItem("homefix_language") || "uz",
  fallbackLng: "uz",
  interpolation: {
    escapeValue: false,
  },
});

export default i18n;
