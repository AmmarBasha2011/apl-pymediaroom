Last updated: 2026-12-21

# مكتبة pymediaroom للغة APL

مكتبة pymediaroom للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pymediaroom`.

## التثبيت

```
عمار مكتبة تحميل pymediaroom
```

أو من داخل مشروعك:

```apl
استورد pymediaroom
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pymediaroom`، فلازم تكون متسطبة:

```
pip install pymediaroom
```

## الكلمات اللي بتضيفها

**30 عنصراً عربياً** (الدوال: 18، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باي_ميديا_روم_خطأ_بي_ميدياروم_خطأ` | `pymediaroom.error.PyMediaroomError` | دالة |
| `باي_ميديا_روم_ريموت_حالة` | `pymediaroom.remote.State` | دالة |
| `باي_ميديا_روم_ريموت_ديسكوفير` | `pymediaroom.remote.discover` | دالة |
| `باي_ميديا_روم_ريموت_ريموت` | `pymediaroom.remote.Remote` | دالة |
| `باي_ميديا_روم_ريموت_ريموت_تورن_عند` | `pymediaroom.remote.Remote.turn_on` | دالة |
| `باي_ميديا_روم_ريموت_ريموت_تورن_وف` | `pymediaroom.remote.Remote.turn_off` | دالة |
| `باي_ميديا_روم_ريموت_ريموت_ريسولف` | `pymediaroom.remote.Remote.resolv` | دالة |
| `باي_ميديا_روم_ريموت_ريموت_سيند_كمد` | `pymediaroom.remote.Remote.send_cmd` | دالة |
| `باي_ميديا_روم_ريموت_ريموت_نوتيفي_رد_نداء` | `pymediaroom.remote.Remote.notify_callback` | دالة |
| `باي_ميديا_روم_نوتيفي_إنشاء_سوكيت` | `pymediaroom.notify.create_socket` | دالة |
| `باي_ميديا_روم_نوتيفي_ميدياروم_بروتوكول` | `pymediaroom.notify.MediaroomProtocol` | دالة |
| `باي_ميديا_روم_نوتيفي_ميدياروم_بروتوكول_أغلق` | `pymediaroom.notify.MediaroomProtocol.close` | دالة |
| `باي_ميديا_روم_نوتيفي_ميدياروم_بروتوكول_خطأ_ريسيفيد` | `pymediaroom.notify.MediaroomProtocol.error_received` | دالة |
| `باي_ميديا_روم_نوتيفي_ميدياروم_بروتوكول_داتاجرام_ريسيفيد` | `pymediaroom.notify.MediaroomProtocol.datagram_received` | دالة |
| `باي_ميديا_روم_نوتيفي_ميدياروم_بروتوكول_كونيكتيون_لوست` | `pymediaroom.notify.MediaroomProtocol.connection_lost` | دالة |
| `باي_ميديا_روم_نوتيفي_ميدياروم_بروتوكول_كونيكتيون_ماد` | `pymediaroom.notify.MediaroomProtocol.connection_made` | دالة |
| `باي_ميديا_روم_نوتيفي_ميدياروم_نوتيفي` | `pymediaroom.notify.MediaroomNotify` | دالة |
| `باي_ميديا_روم_نوتيفي_ينستال_ميدياروم_بروتوكول` | `pymediaroom.notify.install_mediaroom_protocol` | دالة |
| `باي_ميديا_روم_GEN_ID_فورمات` | `pymediaroom.GEN_ID_FORMAT` | ثابت |
| `باي_ميديا_روم_GET_STATE_مهلة` | `pymediaroom.GET_STATE_TIMEOUT` | ثابت |
| `باي_ميديا_روم_OPEN_كونترول_مهلة` | `pymediaroom.OPEN_CONTROL_TIMEOUT` | ثابت |
| `باي_ميديا_روم_ريموت_GEN_ID_فورمات` | `pymediaroom.remote.GEN_ID_FORMAT` | ثابت |
| `باي_ميديا_روم_ريموت_GET_STATE_مهلة` | `pymediaroom.remote.GET_STATE_TIMEOUT` | ثابت |
| `باي_ميديا_روم_ريموت_OPEN_كونترول_مهلة` | `pymediaroom.remote.OPEN_CONTROL_TIMEOUT` | ثابت |
| `باي_ميديا_روم_ريموت_ريموت_كونترول_PORT` | `pymediaroom.remote.REMOTE_CONTROL_PORT` | ثابت |
| `باي_ميديا_روم_ريموت_كونترول_PORT` | `pymediaroom.REMOTE_CONTROL_PORT` | ثابت |
| `باي_ميديا_روم_نوتيفي_GEN_ID_فورمات` | `pymediaroom.notify.GEN_ID_FORMAT` | ثابت |
| `باي_ميديا_روم_نوتيفي_مهلة` | `pymediaroom.notify.TIMEOUT` | ثابت |
| `باي_ميديا_روم_نوتيفي_ميدياروم_برودكاست_ADDR` | `pymediaroom.notify.MEDIAROOM_BROADCAST_ADDR` | ثابت |
| `باي_ميديا_روم_نوتيفي_ميدياروم_برودكاست_PORT` | `pymediaroom.notify.MEDIAROOM_BROADCAST_PORT` | ثابت |
