# Hugging Face Spaces — نشر V2 كخدمة واحدة (Docker)

أُعدّت 2026-11-28. الحالة: **جاهزة ومُتحقَّق منها محليًا — لم تُنشر حيًّا بعد.**
الخطوة الأخيرة (إنشاء الـ Space) تتم من حساب Hugging Face الخاص بصاحب المشروع.

## ما تم تجهيزه (إضافات فقط، دون حذف أي ملف قائم)

| الملف | الدور |
|---|---|
| `Dockerfile` | صورة متعددة المراحل: بناء الفرونت (Node 20 / Vite) ثم تشغيل FastAPI + الفرونت المبني معًا على المنفذ **7860** |
| `backend/app/hf.py` | نقطة دخول الـ Space: تستورد تطبيق `app.main` دون تغيير وتخدم ملفات الفرونت المبنية بـ `StaticFiles` من نفس الأصل |
| `frontend/.env.production` | `VITE_API_BASE_URL=` (فارغ) ⇒ نداءات API نسبية على نفس الأصل — بلا CORS وبلا خادم ثانٍ |
| `backend/requirements-space.txt` | اعتمادات التشغيل فقط (بدون pytest/httpx) لصورة أخف وإقلاع أسرع |
| `.dockerignore` | يستبعد `node_modules` و`dist` المحلية و`__pycache__` من سياق البناء |
| `README.md` (أعلى الملف) | وسوم Spaces: `sdk: docker` و`app_port: 7860` |

## التحقق المحلي (2026-11-28، على هذه الآلة المشتركة CPU)

Docker غير متاح على الآلة، فتمت المحاكاة الأقرب الموثقة: بناء الفرونت فعليًا
(`npm run build` نجح، والحزمة المبنية **لا تحتوي** `localhost:8000`) ثم تشغيل
نفس أمر الـ Dockerfile ‏`uvicorn app.hf:app --port 7860`:

- `GET /` ⇒ ‏200 — صفحة الفرونت المبنية (`index.html` + أصول `/assets/*.js` ‏200)
- `GET /health` ⇒ ‏200 ‏`{"status":"ok","model_loaded":true}`
- `GET /version` و`/model-info` (12 خاصية، عتبة 0.45) و`/metrics` ⇒ ‏200
- `POST /predict` بمدخلات التطبيق الافتراضية ⇒ احتمال **0.13711849** (Low) —
  مطابق تمامًا لقيمة V1/V2 الموثقة سابقًا؛ وبعينة الاختبارات ⇒ 0.12405283 (Low)،
  مع سائقي SHAP الخمسة — النموذج الحقيقي `churn_pipeline.joblib`.
- زمن الإقلاع حتى أول `/health` ‏200: ‏6.64s (أول تشغيل بارد) ثم 3.49s و2.90s.
  للمقارنة: تطبيق Streamlit (V1) على الباقة المجانية ينام ويحتاج إيقاظًا بطيئًا
  عند أول زيارة؛ هنا الإقلاع ثوانٍ معدودة بعد بناء الصورة، مع التنبيه أن
  Spaces المجانية تنام أيضًا بعد الخمول وبناء الصورة الأول يستغرق دقائق.
- اختبارات الباك إند القائمة: `pytest` ⇒ ‏4 passed (لم تتأثر).

## الخطوة الأخيرة على حساب Hugging Face (تُنفَّذ مع صاحب الحساب)

1. تسجيل الدخول إلى https://huggingface.co بحساب أحمد (إنشاء حساب مجاني إن لم يوجد).
2. **New Space**: الاسم المقترح `marketpulse-churn-v2`، ‏SDK = **Docker**،
   ‏Visibility = Public، ‏Hardware = CPU basic (المجاني).
3. رفع **محتويات مجلد `deployment_v2/`** كما هي إلى جذر الـ Space
   (‏`Dockerfile` و`README.md` في الجذر)، عبر واجهة الويب (Files → Upload)
   أو `git push` إلى مستودع الـ Space:
   `https://huggingface.co/spaces/<username>/marketpulse-churn-v2`
   - يجب تضمين: `backend/` كاملة **بما فيها `backend/artifacts/churn_pipeline.joblib`**،
     و`frontend/` (المصدر فقط).
   - يجب **عدم** رفع: `frontend/node_modules` و`frontend/dist` (تُبنى داخل الصورة).
4. الـ Space يبني الـ Dockerfile تلقائيًا (دقائق أول مرة) ثم يعمل على 7860.
5. التحقق من الرابط الحي: فتح رابط الـ Space والتأكد أن الواجهة تظهر وأن
   مؤشر API في الأعلى «online»، وتجربة تنبؤ واحد.
   الرابط المباشر المتوقع: `https://<username>-marketpulse-churn-v2.hf.space`

ملاحظة: لا توجد أي أسرار أو مفاتيح API في هذه الخدمة — النموذج محلي بالكامل.
