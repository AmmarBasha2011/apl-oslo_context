# مكتبة oslo_context للغة APL

مكتبة oslo_context للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `oslo_context`.

## التثبيت

```
عمار مكتبة تحميل oslo_context
```

أو من داخل مشروعك:

```apl
استورد oslo_context
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `oslo_context`، فلازم تكون متسطبة:

```
pip install oslo.context
```

## الكلمات اللي بتضيفها

**14 عنصراً عربياً** (الدوال: 14، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وسلو_كونتيكست_كونتيكست_جلب_ادمين_كونتيكست` | `oslo_context.context.get_admin_context` | دالة |
| `وسلو_كونتيكست_كونتيكست_جلب_كورينت` | `oslo_context.context.get_current` | دالة |
| `وسلو_كونتيكست_كونتيكست_جلب_كونتيكست_فروم_فونكتيون_اند_ارجس` | `oslo_context.context.get_context_from_function_and_args` | دالة |
| `وسلو_كونتيكست_كونتيكست_جينيرات_ريكويست_يد` | `oslo_context.context.generate_request_id` | دالة |
| `وسلو_كونتيكست_كونتيكست_ريكويست_كونتيكست` | `oslo_context.context.RequestContext` | دالة |
| `وسلو_كونتيكست_كونتيكست_ريكويست_كونتيكست_إلى_بوليسي_قيم` | `oslo_context.context.RequestContext.to_policy_values` | دالة |
| `وسلو_كونتيكست_كونتيكست_ريكويست_كونتيكست_إلى_قاموس` | `oslo_context.context.RequestContext.to_dict` | دالة |
| `وسلو_كونتيكست_كونتيكست_ريكويست_كونتيكست_تشيك_هل_ادمين` | `oslo_context.context.RequestContext.check_is_admin` | دالة |
| `وسلو_كونتيكست_كونتيكست_ريكويست_كونتيكست_جلب_تسجيل_قيم` | `oslo_context.context.RequestContext.get_logging_values` | دالة |
| `وسلو_كونتيكست_كونتيكست_ريكويست_كونتيكست_حدّث_ستور` | `oslo_context.context.RequestContext.update_store` | دالة |
| `وسلو_كونتيكست_كونتيكست_ريكويست_كونتيكست_ريداكتيد_انسخ` | `oslo_context.context.RequestContext.redacted_copy` | دالة |
| `وسلو_كونتيكست_كونتيكست_ريكويست_كونتيكست_فروم_قاموس` | `oslo_context.context.RequestContext.from_dict` | دالة |
| `وسلو_كونتيكست_كونتيكست_ريكويست_كونتيكست_فروم_ينفيرون` | `oslo_context.context.RequestContext.from_environ` | دالة |
| `وسلو_كونتيكست_كونتيكست_هل_وسير_كونتيكست` | `oslo_context.context.is_user_context` | دالة |
