Last updated: 2026-12-08

# مكتبة strictprotocol للغة APL

مكتبة strictprotocol للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `strictprotocol`.

## التثبيت

```
عمار مكتبة تحميل strictprotocol
```

أو من داخل مشروعك:

```apl
استورد strictprotocol
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `strictprotocol`، فلازم تكون متسطبة:

```
pip install strictprotocol
```

## الكلمات اللي بتضيفها

**30 عنصراً عربياً** (الدوال: 27، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ستريكتبروتوكول_ساف_تيبينج_جلب_كالابل_سيجناتور` | `strictprotocol.safe_typing.get_callable_signature` | دالة |
| `ستريكتبروتوكول_ساف_تيبينج_ريسولف_فوروارد_ريف` | `strictprotocol.safe_typing.resolve_forward_ref` | دالة |
| `ستريكتبروتوكول_ساف_تيبينج_ساف_سوبتيب` | `strictprotocol.safe_typing.safe_subtype` | دالة |
| `ستريكتبروتوكول_ساف_تيبينج_ساف_سوبتيب_من_اتحاد` | `strictprotocol.safe_typing.safe_subtype_of_union` | دالة |
| `ستريكتبروتوكول_ساف_تيبينج_ساف_سوبتيب_من_انوتاتيد` | `strictprotocol.safe_typing.safe_subtype_of_annotated` | دالة |
| `ستريكتبروتوكول_ساف_تيبينج_ساف_سوبتيب_من_تيبيفار` | `strictprotocol.safe_typing.safe_subtype_of_typevar` | دالة |
| `ستريكتبروتوكول_ساف_تيبينج_ساف_سوبتيب_من_صف` | `strictprotocol.safe_typing.safe_subtype_of_tuple` | دالة |
| `ستريكتبروتوكول_ساف_تيبينج_ساف_سوبتيب_من_ضبط` | `strictprotocol.safe_typing.safe_subtype_of_set` | دالة |
| `ستريكتبروتوكول_ساف_تيبينج_ساف_سوبتيب_من_فوروارد_ريف` | `strictprotocol.safe_typing.safe_subtype_of_forward_ref` | دالة |
| `ستريكتبروتوكول_ساف_تيبينج_ساف_سوبتيب_من_قائمة` | `strictprotocol.safe_typing.safe_subtype_of_list` | دالة |
| `ستريكتبروتوكول_ساف_تيبينج_ساف_سوبتيب_من_قاموس` | `strictprotocol.safe_typing.safe_subtype_of_dict` | دالة |
| `ستريكتبروتوكول_ساف_تيبينج_ساف_سوبتيب_من_كالابل` | `strictprotocol.safe_typing.safe_subtype_of_callable` | دالة |
| `ستريكتبروتوكول_ساف_تيبينج_ساف_سوبتيب_من_ليتيرال` | `strictprotocol.safe_typing.safe_subtype_of_literal` | دالة |
| `ستريكتبروتوكول_ساف_تيبينج_ساف_سوبتيب_من_نوع` | `strictprotocol.safe_typing.safe_subtype_of_type` | دالة |
| `ستريكتبروتوكول_ساف_تيبينج_ساف_يسينستانك` | `strictprotocol.safe_typing.safe_isinstance` | دالة |
| `ستريكتبروتوكول_ساف_تيبينج_هل_باوند_ميثود` | `strictprotocol.safe_typing.is_bound_method` | دالة |
| `ستريكتبروتوكول_ساف_تيبينج_هل_سيرفيك_كلاس` | `strictprotocol.safe_typing.is_service_class` | دالة |
| `ستريكتبروتوكول_ساف_تيبينج_هل_نوع_وبجيكت` | `strictprotocol.safe_typing.is_type_object` | دالة |
| `ستريكتبروتوكول_ساف_تيبينج_هل_ونباوند_ميثود` | `strictprotocol.safe_typing.is_unbound_method` | دالة |
| `ستريكتبروتوكول_كور_بروتوكول_خطأ` | `strictprotocol.core.ProtocolError` | دالة |
| `ستريكتبروتوكول_كور_تشيك_كلس` | `strictprotocol.core.check_cls` | دالة |
| `ستريكتبروتوكول_كور_تشيك_نمط` | `strictprotocol.core.CheckMode` | دالة |
| `ستريكتبروتوكول_كور_جلب_بيست_يفورت_انوتاتيونس` | `strictprotocol.core.get_best_effort_annotations` | دالة |
| `ستريكتبروتوكول_كور_جلب_فيلد_ميمبيرس` | `strictprotocol.core.get_field_members` | دالة |
| `ستريكتبروتوكول_كور_جلب_كالابل_ميمبيرس` | `strictprotocol.core.get_callable_members` | دالة |
| `ستريكتبروتوكول_كور_صارم_بروتوكول` | `strictprotocol.core.StrictProtocol` | دالة |
| `ستريكتبروتوكول_كور_هل_سيجناتور_كومباتيبل` | `strictprotocol.core.is_signature_compatible` | دالة |
| `ستريكتبروتوكول_كور_تشيك_نمط_LOOSE` | `strictprotocol.core.CheckMode.LOOSE` | ثابت |
| `ستريكتبروتوكول_كور_تشيك_نمط_صارم` | `strictprotocol.core.CheckMode.STRICT` | ثابت |
| `ستريكتبروتوكول_كور_تشيك_نمط_لينينت` | `strictprotocol.core.CheckMode.LENIENT` | ثابت |
