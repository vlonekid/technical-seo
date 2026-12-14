<div dir="rtl">

# ۰۹ — سئوی فنی

**قابل‌خزش، قابل‌فهم، قابل‌اعتماد.**

این مهارت لایه‌ی فنی سئو را پوشش می‌دهد: عنوان و توضیحات، ساختار هدینگ، canonical، robots و sitemap، ریدایرکت‌ها، داده‌های ساخت‌یافته (Product، Breadcrumb، Organization)، Open Graph و مهاجرت ایمن URLها.

بخشی از مجموعه‌ی **۱۳ مهارت ساخت سایت** — بخش ۰۹ از ۱۳.

## چه چیزی پوشش می‌دهد؟

- چک‌لیست متادیتا و ساختار صفحه
- کنترل‌های ایندکس: `noindex`، robots.txt، sitemap
- نقشه‌ی ریدایرکت ۳۰۱ برای مهاجرت
- اسکیمای Product، BreadcrumbList، Organization و WebSite
- `hreflang` و متادیتای RTL
- نکات مخصوص وردپرس و ووکامرس (فیلترها، محصولات، متادیتای تکراری)
- خطاهای رایج و چک‌لیست انتشار

## اسکریپت

```bash
python scripts/seo_lint.py --base http://localhost/vapeland --pages / /shop/ /product/vp-101/
```

## فایل‌ها

| فایل | کاربرد |
|---|---|
| `SKILL.md` | دستور اصلی برای عامل |
| `references/technical-seo.md` | مرجع کامل، نمونه‌ی اسکیما، پلی‌بوک مهاجرت |
| `templates/redirect-map.csv` | قالب نقشه‌ی ریدایرکت |
| `scripts/seo_lint.py` | بررسی سریع متادیتا و ساختار صفحات |

## نصب

```powershell
.\install.ps1
```

```bash
bash install.sh
```

سپس در OpenCode:

```text
@technical-seo
```

## لایسنس

MIT

</div>
