Last updated: 2026-12-02

# مكتبة mongomock للغة APL

محاكاة مونجو. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mongomock`.

## التثبيت

```
عمار مكتبة تحميل mongomock
```

أو من داخل مشروعك:

```apl
استورد mongomock
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mongomock`، فلازم تكون متسطبة:

```
pip install mongomock
```

## الكلمات اللي بتضيفها

**171 عنصراً عربياً** (الدوال: 163، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مونجو_موك_اجريجات_بروسيس_بيبيلين` | `mongomock.aggregate.process_pipeline` | دالة |
| `مونجو_موك_اجريجات_فاليدات_ستاج_اسم` | `mongomock.aggregate.validate_stage_name` | دالة |
| `مونجو_موك_اقرأ_بريفيرينسيس_ينسور_اقرأ_بريفيرينك_نوع` | `mongomock.read_preferences.ensure_read_preference_type` | دالة |
| `مونجو_موك_اقرأ_كونسيرن_اقرأ_كونسيرن` | `mongomock.read_concern.ReadConcern` | دالة |
| `مونجو_موك_اكتب_خطأ` | `mongomock.WriteError` | دالة |
| `مونجو_موك_اكتب_كونسيرن_اكتب_كونسيرن` | `mongomock.write_concern.WriteConcern` | دالة |
| `مونجو_موك_بولك_اكتب_خطأ` | `mongomock.BulkWriteError` | دالة |
| `مونجو_موك_بي_مونجو_خطأ` | `mongomock.PyMongoError` | دالة |
| `مونجو_موك_ثريد_RW_قفل` | `mongomock.thread.RWLock` | دالة |
| `مونجو_موك_ثريد_RW_قفل_ريدير` | `mongomock.thread.RWLock.reader` | دالة |
| `مونجو_موك_ثريد_RW_قفل_وريتير` | `mongomock.thread.RWLock.writer` | دالة |
| `مونجو_موك_جريدفس_ينابل_جريدفس_ينتيجراتيون` | `mongomock.gridfs.enable_gridfs_integration` | دالة |
| `مونجو_موك_داتاباس_داتاباس` | `mongomock.database.Database` | دالة |
| `مونجو_موك_داتاباس_داتاباس_أسقط_كوليكتيون` | `mongomock.database.Database.drop_collection` | دالة |
| `مونجو_موك_داتاباس_داتاباس_إنشاء_كوليكتيون` | `mongomock.database.Database.create_collection` | دالة |
| `مونجو_موك_داتاباس_داتاباس_جلب_كوليكتيون` | `mongomock.database.Database.get_collection` | دالة |
| `مونجو_موك_داتاباس_داتاباس_ديريفيرينك` | `mongomock.database.Database.dereference` | دالة |
| `مونجو_موك_داتاباس_داتاباس_رينام_كوليكتيون` | `mongomock.database.Database.rename_collection` | دالة |
| `مونجو_موك_داتاباس_داتاباس_قائمة_كوليكتيون_ناميس` | `mongomock.database.Database.list_collection_names` | دالة |
| `مونجو_موك_داتاباس_داتاباس_قائمة_كوليكتيونس` | `mongomock.database.Database.list_collections` | دالة |
| `مونجو_موك_داتاباس_داتاباس_كوماند` | `mongomock.database.Database.command` | دالة |
| `مونجو_موك_داتاباس_داتاباس_ويث_خيارات` | `mongomock.database.Database.with_options` | دالة |
| `مونجو_موك_دوبليكات_مفتاح_خطأ` | `mongomock.DuplicateKeyError` | دالة |
| `مونجو_موك_ريسولتس_أدرج_كثير_نتيجة` | `mongomock.results.InsertManyResult` | دالة |
| `مونجو_موك_ريسولتس_أدرج_واحد_نتيجة` | `mongomock.results.InsertOneResult` | دالة |
| `مونجو_موك_ريسولتس_احذف_نتيجة` | `mongomock.results.DeleteResult` | دالة |
| `مونجو_موك_ريسولتس_بولك_اكتب_نتيجة` | `mongomock.results.BulkWriteResult` | دالة |
| `مونجو_موك_ريسولتس_حدّث_نتيجة` | `mongomock.results.UpdateResult` | دالة |
| `مونجو_موك_ستور_داتاباس_ستور` | `mongomock.store.DatabaseStore` | دالة |
| `مونجو_موك_ستور_داتاباس_ستور_إنشاء_كوليكتيون` | `mongomock.store.DatabaseStore.create_collection` | دالة |
| `مونجو_موك_ستور_داتاباس_ستور_رينام` | `mongomock.store.DatabaseStore.rename` | دالة |
| `مونجو_موك_ستور_داتاباس_ستور_قائمة_كريتيد_كوليكتيون_ناميس` | `mongomock.store.DatabaseStore.list_created_collection_names` | دالة |
| `مونجو_موك_ستور_سيرفير_ستور` | `mongomock.store.ServerStore` | دالة |
| `مونجو_موك_ستور_سيرفير_ستور_قائمة_كريتيد_داتاباس_ناميس` | `mongomock.store.ServerStore.list_created_database_names` | دالة |
| `مونجو_موك_ستور_كوليكتيون_ستور` | `mongomock.store.CollectionStore` | دالة |
| `مونجو_موك_ستور_كوليكتيون_ستور_أسقط` | `mongomock.store.CollectionStore.drop` | دالة |
| `مونجو_موك_ستور_كوليكتيون_ستور_أسقط_فهرس` | `mongomock.store.CollectionStore.drop_index` | دالة |
| `مونجو_موك_ستور_كوليكتيون_ستور_إنشاء` | `mongomock.store.CollectionStore.create` | دالة |
| `مونجو_موك_ستور_كوليكتيون_ستور_إنشاء_فهرس` | `mongomock.store.CollectionStore.create_index` | دالة |
| `مونجو_موك_فيلتيرينج_بسون_كومبار` | `mongomock.filtering.bson_compare` | دالة |
| `مونجو_موك_فيلتيرينج_بسون_كومبارابل` | `mongomock.filtering.BsonComparable` | دالة |
| `مونجو_موك_فيلتيرينج_تكرار_مفتاح_كانديداتيس` | `mongomock.filtering.iter_key_candidates` | دالة |
| `مونجو_موك_فيلتيرينج_ريجيستير_بارس_يكسبريسيون` | `mongomock.filtering.register_parse_expression` | دالة |
| `مونجو_موك_فيلتيرينج_ريسولف_رتّب_مفتاح` | `mongomock.filtering.resolve_sort_key` | دالة |
| `مونجو_موك_فيلتيرينج_ريسولف_مفتاح` | `mongomock.filtering.resolve_key` | دالة |
| `مونجو_موك_فيلتيرينج_صفّي_ابليس` | `mongomock.filtering.filter_applies` | دالة |
| `مونجو_موك_فيلتيرينج_وبيراتور_يق` | `mongomock.filtering.operator_eq` | دالة |
| `مونجو_موك_كوديك_خيارات_كوديك_خيارات` | `mongomock.codec_options.CodecOptions` | دالة |
| `مونجو_موك_كوديك_خيارات_كوديك_خيارات_ويث_خيارات` | `mongomock.codec_options.CodecOptions.with_options` | دالة |
| `مونجو_موك_كوديك_خيارات_نوع_ريجيستري` | `mongomock.codec_options.TypeRegistry` | دالة |
| `مونجو_موك_كوديك_خيارات_هل_سوبورتيد` | `mongomock.codec_options.is_supported` | دالة |
| `مونجو_موك_كوليكتيون_بولك_اكتب_وبيراتيون` | `mongomock.collection.BulkWriteOperation` | دالة |
| `مونجو_موك_كوليكتيون_بولك_اكتب_وبيراتيون_احذف` | `mongomock.collection.BulkWriteOperation.remove` | دالة |
| `مونجو_موك_كوليكتيون_بولك_اكتب_وبيراتيون_احذف_واحد` | `mongomock.collection.BulkWriteOperation.remove_one` | دالة |
| `مونجو_موك_كوليكتيون_بولك_اكتب_وبيراتيون_حدّث` | `mongomock.collection.BulkWriteOperation.update` | دالة |
| `مونجو_موك_كوليكتيون_بولك_اكتب_وبيراتيون_حدّث_واحد` | `mongomock.collection.BulkWriteOperation.update_one` | دالة |
| `مونجو_موك_كوليكتيون_بولك_اكتب_وبيراتيون_ريبلاك_واحد` | `mongomock.collection.BulkWriteOperation.replace_one` | دالة |
| `مونجو_موك_كوليكتيون_بولك_اكتب_وبيراتيون_ريجيستير_احذف_وب` | `mongomock.collection.BulkWriteOperation.register_remove_op` | دالة |
| `مونجو_موك_كوليكتيون_بولك_اكتب_وبيراتيون_ريجيستير_حدّث_وب` | `mongomock.collection.BulkWriteOperation.register_update_op` | دالة |
| `مونجو_موك_كوليكتيون_بولك_اكتب_وبيراتيون_وبسيرت` | `mongomock.collection.BulkWriteOperation.upsert` | دالة |
| `مونجو_موك_كوليكتيون_بولك_وبيراتيون_بويلدير` | `mongomock.collection.BulkOperationBuilder` | دالة |
| `مونجو_موك_كوليكتيون_بولك_وبيراتيون_بويلدير_أدرج` | `mongomock.collection.BulkOperationBuilder.insert` | دالة |
| `مونجو_موك_كوليكتيون_بولك_وبيراتيون_بويلدير_أضف_أدرج` | `mongomock.collection.BulkOperationBuilder.add_insert` | دالة |
| `مونجو_موك_كوليكتيون_بولك_وبيراتيون_بويلدير_أضف_احذف` | `mongomock.collection.BulkOperationBuilder.add_delete` | دالة |
| `مونجو_موك_كوليكتيون_بولك_وبيراتيون_بويلدير_أضف_حدّث` | `mongomock.collection.BulkOperationBuilder.add_update` | دالة |
| `مونجو_موك_كوليكتيون_بولك_وبيراتيون_بويلدير_أضف_ريبلاك` | `mongomock.collection.BulkOperationBuilder.add_replace` | دالة |
| `مونجو_موك_كوليكتيون_بولك_وبيراتيون_بويلدير_جد` | `mongomock.collection.BulkOperationBuilder.find` | دالة |
| `مونجو_موك_كوليكتيون_بولك_وبيراتيون_بويلدير_يكسيكوت` | `mongomock.collection.BulkOperationBuilder.execute` | دالة |
| `مونجو_موك_كوليكتيون_ريتورن_دوكومينت` | `mongomock.collection.ReturnDocument` | دالة |
| `مونجو_موك_كوليكتيون_فاليدات_اكتب_كونسيرن_بارامس` | `mongomock.collection.validate_write_concern_params` | دالة |
| `مونجو_موك_كوليكتيون_فاليدات_قائمة_ور_مابينج` | `mongomock.collection.validate_list_or_mapping` | دالة |
| `مونجو_موك_كوليكتيون_فاليدات_هل_مابينج` | `mongomock.collection.validate_is_mapping` | دالة |
| `مونجو_موك_كوليكتيون_فاليدات_هل_موتابل_مابينج` | `mongomock.collection.validate_is_mutable_mapping` | دالة |
| `مونجو_موك_كوليكتيون_فاليدات_وك_فور_حدّث` | `mongomock.collection.validate_ok_for_update` | دالة |
| `مونجو_موك_كوليكتيون_فاليدات_وك_فور_ريبلاك` | `mongomock.collection.validate_ok_for_replace` | دالة |
| `مونجو_موك_كوليكتيون_فهرس_موديل` | `mongomock.collection.IndexModel` | دالة |
| `مونجو_موك_كوليكتيون_كورسور` | `mongomock.collection.Cursor` | دالة |
| `مونجو_موك_كوليكتيون_كورسور_أغلق` | `mongomock.collection.Cursor.close` | دالة |
| `مونجو_موك_كوليكتيون_كورسور_أقصى_وقت_مس` | `mongomock.collection.Cursor.max_time_ms` | دالة |
| `مونجو_موك_كوليكتيون_كورسور_التالي` | `mongomock.collection.Cursor.next` | دالة |
| `مونجو_موك_كوليكتيون_كورسور_الو_ديسك_وس` | `mongomock.collection.Cursor.allow_disk_use` | دالة |
| `مونجو_موك_كوليكتيون_كورسور_باتش_حجم` | `mongomock.collection.Cursor.batch_size` | دالة |
| `مونجو_موك_كوليكتيون_كورسور_حد` | `mongomock.collection.Cursor.limit` | دالة |
| `مونجو_موك_كوليكتيون_كورسور_رتّب` | `mongomock.collection.Cursor.sort` | دالة |
| `مونجو_موك_كوليكتيون_كورسور_ريويند` | `mongomock.collection.Cursor.rewind` | دالة |
| `مونجو_موك_كوليكتيون_كورسور_سكيب` | `mongomock.collection.Cursor.skip` | دالة |
| `مونجو_موك_كوليكتيون_كورسور_كلون` | `mongomock.collection.Cursor.clone` | دالة |
| `مونجو_موك_كوليكتيون_كورسور_مميز` | `mongomock.collection.Cursor.distinct` | دالة |
| `مونجو_موك_كوليكتيون_كورسور_هينت` | `mongomock.collection.Cursor.hint` | دالة |
| `مونجو_موك_كوليكتيون_كوليكتيون` | `mongomock.collection.Collection` | دالة |
| `مونجو_موك_كوليكتيون_كوليكتيون_أدرج_كثير` | `mongomock.collection.Collection.insert_many` | دالة |
| `مونجو_موك_كوليكتيون_كوليكتيون_أدرج_واحد` | `mongomock.collection.Collection.insert_one` | دالة |
| `مونجو_موك_كوليكتيون_كوليكتيون_أسقط` | `mongomock.collection.Collection.drop` | دالة |
| `مونجو_موك_كوليكتيون_كوليكتيون_أسقط_فهرس` | `mongomock.collection.Collection.drop_index` | دالة |
| `مونجو_موك_كوليكتيون_كوليكتيون_أسقط_ينديكسيس` | `mongomock.collection.Collection.drop_indexes` | دالة |
| `مونجو_موك_كوليكتيون_كوليكتيون_إنشاء_فهرس` | `mongomock.collection.Collection.create_index` | دالة |
| `مونجو_موك_كوليكتيون_كوليكتيون_إنشاء_ينديكسيس` | `mongomock.collection.Collection.create_indexes` | دالة |
| `مونجو_موك_كوليكتيون_كوليكتيون_اجريجات` | `mongomock.collection.Collection.aggregate` | دالة |
| `مونجو_موك_كوليكتيون_كوليكتيون_اجريجات_راو_باتشيس` | `mongomock.collection.Collection.aggregate_raw_batches` | دالة |
| `مونجو_موك_كوليكتيون_كوليكتيون_احذف_كثير` | `mongomock.collection.Collection.delete_many` | دالة |
| `مونجو_موك_كوليكتيون_كوليكتيون_احذف_واحد` | `mongomock.collection.Collection.delete_one` | دالة |
| `مونجو_موك_كوليكتيون_كوليكتيون_بولك_اكتب` | `mongomock.collection.Collection.bulk_write` | دالة |
| `مونجو_موك_كوليكتيون_كوليكتيون_جد` | `mongomock.collection.Collection.find` | دالة |
| `مونجو_موك_كوليكتيون_كوليكتيون_جد_راو_باتشيس` | `mongomock.collection.Collection.find_raw_batches` | دالة |
| `مونجو_موك_كوليكتيون_كوليكتيون_جد_واحد` | `mongomock.collection.Collection.find_one` | دالة |
| `مونجو_موك_كوليكتيون_كوليكتيون_جد_واحد_اند_احذف` | `mongomock.collection.Collection.find_one_and_delete` | دالة |
| `مونجو_موك_كوليكتيون_كوليكتيون_جد_واحد_اند_حدّث` | `mongomock.collection.Collection.find_one_and_update` | دالة |
| `مونجو_موك_كوليكتيون_كوليكتيون_جد_واحد_اند_ريبلاك` | `mongomock.collection.Collection.find_one_and_replace` | دالة |
| `مونجو_موك_كوليكتيون_كوليكتيون_حدّث_كثير` | `mongomock.collection.Collection.update_many` | دالة |
| `مونجو_موك_كوليكتيون_كوليكتيون_حدّث_واحد` | `mongomock.collection.Collection.update_one` | دالة |
| `مونجو_موك_كوليكتيون_كوليكتيون_ريبلاك_واحد` | `mongomock.collection.Collection.replace_one` | دالة |
| `مونجو_موك_كوليكتيون_كوليكتيون_رينام` | `mongomock.collection.Collection.rename` | دالة |
| `مونجو_موك_كوليكتيون_كوليكتيون_عدد_دوكومينتس` | `mongomock.collection.Collection.count_documents` | دالة |
| `مونجو_موك_كوليكتيون_كوليكتيون_فهرس_ينفورماتيون` | `mongomock.collection.Collection.index_information` | دالة |
| `مونجو_موك_كوليكتيون_كوليكتيون_قائمة_ينديكسيس` | `mongomock.collection.Collection.list_indexes` | دالة |
| `مونجو_موك_كوليكتيون_كوليكتيون_مميز` | `mongomock.collection.Collection.distinct` | دالة |
| `مونجو_موك_كوليكتيون_كوليكتيون_ويث_خيارات` | `mongomock.collection.Collection.with_options` | دالة |
| `مونجو_موك_كوليكتيون_كوليكتيون_يستيماتيد_دوكومينت_عدد` | `mongomock.collection.Collection.estimated_document_count` | دالة |
| `مونجو_موك_كوليكتيون_كوليكتيون_ينيتياليز_ورديريد_بولك_وب` | `mongomock.collection.Collection.initialize_ordered_bulk_op` | دالة |
| `مونجو_موك_كوليكتيون_كوليكتيون_ينيتياليز_ونورديريد_بولك_وب` | `mongomock.collection.Collection.initialize_unordered_bulk_op` | دالة |
| `مونجو_موك_كوليكتيون_ينفاليد` | `mongomock.CollectionInvalid` | دالة |
| `مونجو_موك_كوماند_كورسور_كوماند_كورسور` | `mongomock.command_cursor.CommandCursor` | دالة |
| `مونجو_موك_كوماند_كورسور_كوماند_كورسور_أغلق` | `mongomock.command_cursor.CommandCursor.close` | دالة |
| `مونجو_موك_كوماند_كورسور_كوماند_كورسور_التالي` | `mongomock.command_cursor.CommandCursor.next` | دالة |
| `مونجو_موك_كوماند_كورسور_كوماند_كورسور_باتش_حجم` | `mongomock.command_cursor.CommandCursor.batch_size` | دالة |
| `مونجو_موك_كونفيجوراتيون_خطأ` | `mongomock.ConfigurationError` | دالة |
| `مونجو_موك_مونجو_كلينت_مونجو_كلينت` | `mongomock.mongo_client.MongoClient` | دالة |
| `مونجو_موك_مونجو_كلينت_مونجو_كلينت_أسقط_داتاباس` | `mongomock.mongo_client.MongoClient.drop_database` | دالة |
| `مونجو_موك_مونجو_كلينت_مونجو_كلينت_أغلق` | `mongomock.mongo_client.MongoClient.close` | دالة |
| `مونجو_موك_مونجو_كلينت_مونجو_كلينت_اليف` | `mongomock.mongo_client.MongoClient.alive` | دالة |
| `مونجو_موك_مونجو_كلينت_مونجو_كلينت_بدء_سيسيون` | `mongomock.mongo_client.MongoClient.start_session` | دالة |
| `مونجو_موك_مونجو_كلينت_مونجو_كلينت_جلب_افتراضي_داتاباس` | `mongomock.mongo_client.MongoClient.get_default_database` | دالة |
| `مونجو_موك_مونجو_كلينت_مونجو_كلينت_جلب_داتاباس` | `mongomock.mongo_client.MongoClient.get_database` | دالة |
| `مونجو_موك_مونجو_كلينت_مونجو_كلينت_سيرفير_معلومات` | `mongomock.mongo_client.MongoClient.server_info` | دالة |
| `مونجو_موك_مونجو_كلينت_مونجو_كلينت_قائمة_داتاباس_ناميس` | `mongomock.mongo_client.MongoClient.list_database_names` | دالة |
| `مونجو_موك_نوت_يمبليمينتيد_ريس_فور_فيتور` | `mongomock.not_implemented.raise_for_feature` | دالة |
| `مونجو_موك_نوت_يمبليمينتيد_وارن_عند_فيتور` | `mongomock.not_implemented.warn_on_feature` | دالة |
| `مونجو_موك_نوت_يمبليمينتيد_يجنور_فيتور` | `mongomock.not_implemented.ignore_feature` | دالة |
| `مونجو_موك_هيلبيرس_إنشاء_فهرس_قائمة` | `mongomock.helpers.create_index_list` | دالة |
| `مونجو_موك_هيلبيرس_احذف_قيمة_حسب_دوت` | `mongomock.helpers.delete_value_by_dot` | دالة |
| `مونجو_موك_هيلبيرس_باتش_تاريخ_ووقت_اوارينيس_ين_دوكومينت` | `mongomock.helpers.patch_datetime_awareness_in_document` | دالة |
| `مونجو_موك_هيلبيرس_بارس_وري` | `mongomock.helpers.parse_uri` | دالة |
| `مونجو_موك_هيلبيرس_برينت_ديبريكاتيون_وارنينج` | `mongomock.helpers.print_deprecation_warning` | دالة |
| `مونجو_موك_هيلبيرس_جلب_قيمة_حسب_دوت` | `mongomock.helpers.get_value_by_dot` | دالة |
| `مونجو_موك_هيلبيرس_جلب_كورينت_تيميستامب` | `mongomock.helpers.get_current_timestamp` | دالة |
| `مونجو_موك_هيلبيرس_جين_فهرس_اسم` | `mongomock.helpers.gen_index_name` | دالة |
| `مونجو_موك_هيلبيرس_ضبط_قيمة_حسب_دوت` | `mongomock.helpers.set_value_by_dot` | دالة |
| `مونجو_موك_هيلبيرس_فيلدس_قائمة_إلى_قاموس` | `mongomock.helpers.fields_list_to_dict` | دالة |
| `مونجو_موك_هيلبيرس_قسّم_هوستس` | `mongomock.helpers.split_hosts` | دالة |
| `مونجو_موك_هيلبيرس_ماك_تاريخ_ووقت_تيميزون_اوار_ين_دوكومينت` | `mongomock.helpers.make_datetime_timezone_aware_in_document` | دالة |
| `مونجو_موك_هيلبيرس_مونجودب_إلى_منطقي` | `mongomock.helpers.mongodb_to_bool` | دالة |
| `مونجو_موك_هيلبيرس_هاشديكت` | `mongomock.helpers.hashdict` | دالة |
| `مونجو_موك_هيلبيرس_هاشديكت_اسحب` | `mongomock.helpers.hashdict.pop` | دالة |
| `مونجو_موك_هيلبيرس_هاشديكت_اسحب_عنصراً` | `mongomock.helpers.hashdict.popitem` | دالة |
| `مونجو_موك_هيلبيرس_هاشديكت_امسح` | `mongomock.helpers.hashdict.clear` | دالة |
| `مونجو_موك_هيلبيرس_هاشديكت_حدّث` | `mongomock.helpers.hashdict.update` | دالة |
| `مونجو_موك_هيلبيرس_هاشديكت_ضبط_افتراضي` | `mongomock.helpers.hashdict.setdefault` | دالة |
| `مونجو_موك_هيلبيرس_وتكنو` | `mongomock.helpers.utcnow` | دالة |
| `مونجو_موك_وبجيكت_يد_وبجيكت_يد` | `mongomock.object_id.ObjectId` | دالة |
| `مونجو_موك_وبيراتيون_فيلور` | `mongomock.OperationFailure` | دالة |
| `مونجو_موك_ينفاليد_URI` | `mongomock.InvalidURI` | دالة |
| `مونجو_موك_ينفاليد_اسم` | `mongomock.InvalidName` | دالة |
| `مونجو_موك_ينفاليد_وبيراتيون` | `mongomock.InvalidOperation` | دالة |
| `مونجو_موك_سيرفير_فيرسيون` | `mongomock.SERVER_VERSION` | ثابت |
| `مونجو_موك_كوليكتيون_ريتورن_دوكومينت_AFTER` | `mongomock.collection.ReturnDocument.AFTER` | ثابت |
| `مونجو_موك_كوليكتيون_ريتورن_دوكومينت_قبل` | `mongomock.collection.ReturnDocument.BEFORE` | ثابت |
| `مونجو_موك_مونجو_كلينت_مونجو_كلينت_HOST` | `mongomock.mongo_client.MongoClient.HOST` | ثابت |
| `مونجو_موك_مونجو_كلينت_مونجو_كلينت_PORT` | `mongomock.mongo_client.MongoClient.PORT` | ثابت |
| `مونجو_موك_هيلبيرس_HAVE_بيمونجو` | `mongomock.helpers.HAVE_PYMONGO` | ثابت |
| `مونجو_موك_هيلبيرس_اسيندينج` | `mongomock.helpers.ASCENDING` | ثابت |
| `مونجو_موك_هيلبيرس_ديسيندينج` | `mongomock.helpers.DESCENDING` | ثابت |
