"""مولّد تلقائياً — مكتبة mongomock لـ APL.

محاكاة مونجو.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mongomock، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MONGOMOCK_FUNCS = {
    "مونجو_موك_اجريجات_بروسيس_بيبيلين": "mongomock.aggregate.process_pipeline",
    "مونجو_موك_اجريجات_فاليدات_ستاج_اسم": "mongomock.aggregate.validate_stage_name",
    "مونجو_موك_اقرأ_بريفيرينسيس_ينسور_اقرأ_بريفيرينك_نوع": "mongomock.read_preferences.ensure_read_preference_type",
    "مونجو_موك_اقرأ_كونسيرن_اقرأ_كونسيرن": "mongomock.read_concern.ReadConcern",
    "مونجو_موك_اكتب_خطأ": "mongomock.WriteError",
    "مونجو_موك_اكتب_كونسيرن_اكتب_كونسيرن": "mongomock.write_concern.WriteConcern",
    "مونجو_موك_بولك_اكتب_خطأ": "mongomock.BulkWriteError",
    "مونجو_موك_بي_مونجو_خطأ": "mongomock.PyMongoError",
    "مونجو_موك_ثريد_RW_قفل": "mongomock.thread.RWLock",
    "مونجو_موك_ثريد_RW_قفل_ريدير": "mongomock.thread.RWLock.reader",
    "مونجو_موك_ثريد_RW_قفل_وريتير": "mongomock.thread.RWLock.writer",
    "مونجو_موك_جريدفس_ينابل_جريدفس_ينتيجراتيون": "mongomock.gridfs.enable_gridfs_integration",
    "مونجو_موك_داتاباس_داتاباس": "mongomock.database.Database",
    "مونجو_موك_داتاباس_داتاباس_أسقط_كوليكتيون": "mongomock.database.Database.drop_collection",
    "مونجو_موك_داتاباس_داتاباس_إنشاء_كوليكتيون": "mongomock.database.Database.create_collection",
    "مونجو_موك_داتاباس_داتاباس_جلب_كوليكتيون": "mongomock.database.Database.get_collection",
    "مونجو_موك_داتاباس_داتاباس_ديريفيرينك": "mongomock.database.Database.dereference",
    "مونجو_موك_داتاباس_داتاباس_رينام_كوليكتيون": "mongomock.database.Database.rename_collection",
    "مونجو_موك_داتاباس_داتاباس_قائمة_كوليكتيون_ناميس": "mongomock.database.Database.list_collection_names",
    "مونجو_موك_داتاباس_داتاباس_قائمة_كوليكتيونس": "mongomock.database.Database.list_collections",
    "مونجو_موك_داتاباس_داتاباس_كوماند": "mongomock.database.Database.command",
    "مونجو_موك_داتاباس_داتاباس_ويث_خيارات": "mongomock.database.Database.with_options",
    "مونجو_موك_دوبليكات_مفتاح_خطأ": "mongomock.DuplicateKeyError",
    "مونجو_موك_ريسولتس_أدرج_كثير_نتيجة": "mongomock.results.InsertManyResult",
    "مونجو_موك_ريسولتس_أدرج_واحد_نتيجة": "mongomock.results.InsertOneResult",
    "مونجو_موك_ريسولتس_احذف_نتيجة": "mongomock.results.DeleteResult",
    "مونجو_موك_ريسولتس_بولك_اكتب_نتيجة": "mongomock.results.BulkWriteResult",
    "مونجو_موك_ريسولتس_حدّث_نتيجة": "mongomock.results.UpdateResult",
    "مونجو_موك_ستور_داتاباس_ستور": "mongomock.store.DatabaseStore",
    "مونجو_موك_ستور_داتاباس_ستور_إنشاء_كوليكتيون": "mongomock.store.DatabaseStore.create_collection",
    "مونجو_موك_ستور_داتاباس_ستور_رينام": "mongomock.store.DatabaseStore.rename",
    "مونجو_موك_ستور_داتاباس_ستور_قائمة_كريتيد_كوليكتيون_ناميس": "mongomock.store.DatabaseStore.list_created_collection_names",
    "مونجو_موك_ستور_سيرفير_ستور": "mongomock.store.ServerStore",
    "مونجو_موك_ستور_سيرفير_ستور_قائمة_كريتيد_داتاباس_ناميس": "mongomock.store.ServerStore.list_created_database_names",
    "مونجو_موك_ستور_كوليكتيون_ستور": "mongomock.store.CollectionStore",
    "مونجو_موك_ستور_كوليكتيون_ستور_أسقط": "mongomock.store.CollectionStore.drop",
    "مونجو_موك_ستور_كوليكتيون_ستور_أسقط_فهرس": "mongomock.store.CollectionStore.drop_index",
    "مونجو_موك_ستور_كوليكتيون_ستور_إنشاء": "mongomock.store.CollectionStore.create",
    "مونجو_موك_ستور_كوليكتيون_ستور_إنشاء_فهرس": "mongomock.store.CollectionStore.create_index",
    "مونجو_موك_فيلتيرينج_بسون_كومبار": "mongomock.filtering.bson_compare",
    "مونجو_موك_فيلتيرينج_بسون_كومبارابل": "mongomock.filtering.BsonComparable",
    "مونجو_موك_فيلتيرينج_تكرار_مفتاح_كانديداتيس": "mongomock.filtering.iter_key_candidates",
    "مونجو_موك_فيلتيرينج_ريجيستير_بارس_يكسبريسيون": "mongomock.filtering.register_parse_expression",
    "مونجو_موك_فيلتيرينج_ريسولف_رتّب_مفتاح": "mongomock.filtering.resolve_sort_key",
    "مونجو_موك_فيلتيرينج_ريسولف_مفتاح": "mongomock.filtering.resolve_key",
    "مونجو_موك_فيلتيرينج_صفّي_ابليس": "mongomock.filtering.filter_applies",
    "مونجو_موك_فيلتيرينج_وبيراتور_يق": "mongomock.filtering.operator_eq",
    "مونجو_موك_كوديك_خيارات_كوديك_خيارات": "mongomock.codec_options.CodecOptions",
    "مونجو_موك_كوديك_خيارات_كوديك_خيارات_ويث_خيارات": "mongomock.codec_options.CodecOptions.with_options",
    "مونجو_موك_كوديك_خيارات_نوع_ريجيستري": "mongomock.codec_options.TypeRegistry",
    "مونجو_موك_كوديك_خيارات_هل_سوبورتيد": "mongomock.codec_options.is_supported",
    "مونجو_موك_كوليكتيون_بولك_اكتب_وبيراتيون": "mongomock.collection.BulkWriteOperation",
    "مونجو_موك_كوليكتيون_بولك_اكتب_وبيراتيون_احذف": "mongomock.collection.BulkWriteOperation.remove",
    "مونجو_موك_كوليكتيون_بولك_اكتب_وبيراتيون_احذف_واحد": "mongomock.collection.BulkWriteOperation.remove_one",
    "مونجو_موك_كوليكتيون_بولك_اكتب_وبيراتيون_حدّث": "mongomock.collection.BulkWriteOperation.update",
    "مونجو_موك_كوليكتيون_بولك_اكتب_وبيراتيون_حدّث_واحد": "mongomock.collection.BulkWriteOperation.update_one",
    "مونجو_موك_كوليكتيون_بولك_اكتب_وبيراتيون_ريبلاك_واحد": "mongomock.collection.BulkWriteOperation.replace_one",
    "مونجو_موك_كوليكتيون_بولك_اكتب_وبيراتيون_ريجيستير_احذف_وب": "mongomock.collection.BulkWriteOperation.register_remove_op",
    "مونجو_موك_كوليكتيون_بولك_اكتب_وبيراتيون_ريجيستير_حدّث_وب": "mongomock.collection.BulkWriteOperation.register_update_op",
    "مونجو_موك_كوليكتيون_بولك_اكتب_وبيراتيون_وبسيرت": "mongomock.collection.BulkWriteOperation.upsert",
    "مونجو_موك_كوليكتيون_بولك_وبيراتيون_بويلدير": "mongomock.collection.BulkOperationBuilder",
    "مونجو_موك_كوليكتيون_بولك_وبيراتيون_بويلدير_أدرج": "mongomock.collection.BulkOperationBuilder.insert",
    "مونجو_موك_كوليكتيون_بولك_وبيراتيون_بويلدير_أضف_أدرج": "mongomock.collection.BulkOperationBuilder.add_insert",
    "مونجو_موك_كوليكتيون_بولك_وبيراتيون_بويلدير_أضف_احذف": "mongomock.collection.BulkOperationBuilder.add_delete",
    "مونجو_موك_كوليكتيون_بولك_وبيراتيون_بويلدير_أضف_حدّث": "mongomock.collection.BulkOperationBuilder.add_update",
    "مونجو_موك_كوليكتيون_بولك_وبيراتيون_بويلدير_أضف_ريبلاك": "mongomock.collection.BulkOperationBuilder.add_replace",
    "مونجو_موك_كوليكتيون_بولك_وبيراتيون_بويلدير_جد": "mongomock.collection.BulkOperationBuilder.find",
    "مونجو_موك_كوليكتيون_بولك_وبيراتيون_بويلدير_يكسيكوت": "mongomock.collection.BulkOperationBuilder.execute",
    "مونجو_موك_كوليكتيون_ريتورن_دوكومينت": "mongomock.collection.ReturnDocument",
    "مونجو_موك_كوليكتيون_فاليدات_اكتب_كونسيرن_بارامس": "mongomock.collection.validate_write_concern_params",
    "مونجو_موك_كوليكتيون_فاليدات_قائمة_ور_مابينج": "mongomock.collection.validate_list_or_mapping",
    "مونجو_موك_كوليكتيون_فاليدات_هل_مابينج": "mongomock.collection.validate_is_mapping",
    "مونجو_موك_كوليكتيون_فاليدات_هل_موتابل_مابينج": "mongomock.collection.validate_is_mutable_mapping",
    "مونجو_موك_كوليكتيون_فاليدات_وك_فور_حدّث": "mongomock.collection.validate_ok_for_update",
    "مونجو_موك_كوليكتيون_فاليدات_وك_فور_ريبلاك": "mongomock.collection.validate_ok_for_replace",
    "مونجو_موك_كوليكتيون_فهرس_موديل": "mongomock.collection.IndexModel",
    "مونجو_موك_كوليكتيون_كورسور": "mongomock.collection.Cursor",
    "مونجو_موك_كوليكتيون_كورسور_أغلق": "mongomock.collection.Cursor.close",
    "مونجو_موك_كوليكتيون_كورسور_أقصى_وقت_مس": "mongomock.collection.Cursor.max_time_ms",
    "مونجو_موك_كوليكتيون_كورسور_التالي": "mongomock.collection.Cursor.next",
    "مونجو_موك_كوليكتيون_كورسور_الو_ديسك_وس": "mongomock.collection.Cursor.allow_disk_use",
    "مونجو_موك_كوليكتيون_كورسور_باتش_حجم": "mongomock.collection.Cursor.batch_size",
    "مونجو_موك_كوليكتيون_كورسور_حد": "mongomock.collection.Cursor.limit",
    "مونجو_موك_كوليكتيون_كورسور_رتّب": "mongomock.collection.Cursor.sort",
    "مونجو_موك_كوليكتيون_كورسور_ريويند": "mongomock.collection.Cursor.rewind",
    "مونجو_موك_كوليكتيون_كورسور_سكيب": "mongomock.collection.Cursor.skip",
    "مونجو_موك_كوليكتيون_كورسور_كلون": "mongomock.collection.Cursor.clone",
    "مونجو_موك_كوليكتيون_كورسور_مميز": "mongomock.collection.Cursor.distinct",
    "مونجو_موك_كوليكتيون_كورسور_هينت": "mongomock.collection.Cursor.hint",
    "مونجو_موك_كوليكتيون_كوليكتيون": "mongomock.collection.Collection",
    "مونجو_موك_كوليكتيون_كوليكتيون_أدرج_كثير": "mongomock.collection.Collection.insert_many",
    "مونجو_موك_كوليكتيون_كوليكتيون_أدرج_واحد": "mongomock.collection.Collection.insert_one",
    "مونجو_موك_كوليكتيون_كوليكتيون_أسقط": "mongomock.collection.Collection.drop",
    "مونجو_موك_كوليكتيون_كوليكتيون_أسقط_فهرس": "mongomock.collection.Collection.drop_index",
    "مونجو_موك_كوليكتيون_كوليكتيون_أسقط_ينديكسيس": "mongomock.collection.Collection.drop_indexes",
    "مونجو_موك_كوليكتيون_كوليكتيون_إنشاء_فهرس": "mongomock.collection.Collection.create_index",
    "مونجو_موك_كوليكتيون_كوليكتيون_إنشاء_ينديكسيس": "mongomock.collection.Collection.create_indexes",
    "مونجو_موك_كوليكتيون_كوليكتيون_اجريجات": "mongomock.collection.Collection.aggregate",
    "مونجو_موك_كوليكتيون_كوليكتيون_اجريجات_راو_باتشيس": "mongomock.collection.Collection.aggregate_raw_batches",
    "مونجو_موك_كوليكتيون_كوليكتيون_احذف_كثير": "mongomock.collection.Collection.delete_many",
    "مونجو_موك_كوليكتيون_كوليكتيون_احذف_واحد": "mongomock.collection.Collection.delete_one",
    "مونجو_موك_كوليكتيون_كوليكتيون_بولك_اكتب": "mongomock.collection.Collection.bulk_write",
    "مونجو_موك_كوليكتيون_كوليكتيون_جد": "mongomock.collection.Collection.find",
    "مونجو_موك_كوليكتيون_كوليكتيون_جد_راو_باتشيس": "mongomock.collection.Collection.find_raw_batches",
    "مونجو_موك_كوليكتيون_كوليكتيون_جد_واحد": "mongomock.collection.Collection.find_one",
    "مونجو_موك_كوليكتيون_كوليكتيون_جد_واحد_اند_احذف": "mongomock.collection.Collection.find_one_and_delete",
    "مونجو_موك_كوليكتيون_كوليكتيون_جد_واحد_اند_حدّث": "mongomock.collection.Collection.find_one_and_update",
    "مونجو_موك_كوليكتيون_كوليكتيون_جد_واحد_اند_ريبلاك": "mongomock.collection.Collection.find_one_and_replace",
    "مونجو_موك_كوليكتيون_كوليكتيون_حدّث_كثير": "mongomock.collection.Collection.update_many",
    "مونجو_موك_كوليكتيون_كوليكتيون_حدّث_واحد": "mongomock.collection.Collection.update_one",
    "مونجو_موك_كوليكتيون_كوليكتيون_ريبلاك_واحد": "mongomock.collection.Collection.replace_one",
    "مونجو_موك_كوليكتيون_كوليكتيون_رينام": "mongomock.collection.Collection.rename",
    "مونجو_موك_كوليكتيون_كوليكتيون_عدد_دوكومينتس": "mongomock.collection.Collection.count_documents",
    "مونجو_موك_كوليكتيون_كوليكتيون_فهرس_ينفورماتيون": "mongomock.collection.Collection.index_information",
    "مونجو_موك_كوليكتيون_كوليكتيون_قائمة_ينديكسيس": "mongomock.collection.Collection.list_indexes",
    "مونجو_موك_كوليكتيون_كوليكتيون_مميز": "mongomock.collection.Collection.distinct",
    "مونجو_موك_كوليكتيون_كوليكتيون_ويث_خيارات": "mongomock.collection.Collection.with_options",
    "مونجو_موك_كوليكتيون_كوليكتيون_يستيماتيد_دوكومينت_عدد": "mongomock.collection.Collection.estimated_document_count",
    "مونجو_موك_كوليكتيون_كوليكتيون_ينيتياليز_ورديريد_بولك_وب": "mongomock.collection.Collection.initialize_ordered_bulk_op",
    "مونجو_موك_كوليكتيون_كوليكتيون_ينيتياليز_ونورديريد_بولك_وب": "mongomock.collection.Collection.initialize_unordered_bulk_op",
    "مونجو_موك_كوليكتيون_ينفاليد": "mongomock.CollectionInvalid",
    "مونجو_موك_كوماند_كورسور_كوماند_كورسور": "mongomock.command_cursor.CommandCursor",
    "مونجو_موك_كوماند_كورسور_كوماند_كورسور_أغلق": "mongomock.command_cursor.CommandCursor.close",
    "مونجو_موك_كوماند_كورسور_كوماند_كورسور_التالي": "mongomock.command_cursor.CommandCursor.next",
    "مونجو_موك_كوماند_كورسور_كوماند_كورسور_باتش_حجم": "mongomock.command_cursor.CommandCursor.batch_size",
    "مونجو_موك_كونفيجوراتيون_خطأ": "mongomock.ConfigurationError",
    "مونجو_موك_مونجو_كلينت_مونجو_كلينت": "mongomock.mongo_client.MongoClient",
    "مونجو_موك_مونجو_كلينت_مونجو_كلينت_أسقط_داتاباس": "mongomock.mongo_client.MongoClient.drop_database",
    "مونجو_موك_مونجو_كلينت_مونجو_كلينت_أغلق": "mongomock.mongo_client.MongoClient.close",
    "مونجو_موك_مونجو_كلينت_مونجو_كلينت_اليف": "mongomock.mongo_client.MongoClient.alive",
    "مونجو_موك_مونجو_كلينت_مونجو_كلينت_بدء_سيسيون": "mongomock.mongo_client.MongoClient.start_session",
    "مونجو_موك_مونجو_كلينت_مونجو_كلينت_جلب_افتراضي_داتاباس": "mongomock.mongo_client.MongoClient.get_default_database",
    "مونجو_موك_مونجو_كلينت_مونجو_كلينت_جلب_داتاباس": "mongomock.mongo_client.MongoClient.get_database",
    "مونجو_موك_مونجو_كلينت_مونجو_كلينت_سيرفير_معلومات": "mongomock.mongo_client.MongoClient.server_info",
    "مونجو_موك_مونجو_كلينت_مونجو_كلينت_قائمة_داتاباس_ناميس": "mongomock.mongo_client.MongoClient.list_database_names",
    "مونجو_موك_نوت_يمبليمينتيد_ريس_فور_فيتور": "mongomock.not_implemented.raise_for_feature",
    "مونجو_موك_نوت_يمبليمينتيد_وارن_عند_فيتور": "mongomock.not_implemented.warn_on_feature",
    "مونجو_موك_نوت_يمبليمينتيد_يجنور_فيتور": "mongomock.not_implemented.ignore_feature",
    "مونجو_موك_هيلبيرس_إنشاء_فهرس_قائمة": "mongomock.helpers.create_index_list",
    "مونجو_موك_هيلبيرس_احذف_قيمة_حسب_دوت": "mongomock.helpers.delete_value_by_dot",
    "مونجو_موك_هيلبيرس_باتش_تاريخ_ووقت_اوارينيس_ين_دوكومينت": "mongomock.helpers.patch_datetime_awareness_in_document",
    "مونجو_موك_هيلبيرس_بارس_وري": "mongomock.helpers.parse_uri",
    "مونجو_موك_هيلبيرس_برينت_ديبريكاتيون_وارنينج": "mongomock.helpers.print_deprecation_warning",
    "مونجو_موك_هيلبيرس_جلب_قيمة_حسب_دوت": "mongomock.helpers.get_value_by_dot",
    "مونجو_موك_هيلبيرس_جلب_كورينت_تيميستامب": "mongomock.helpers.get_current_timestamp",
    "مونجو_موك_هيلبيرس_جين_فهرس_اسم": "mongomock.helpers.gen_index_name",
    "مونجو_موك_هيلبيرس_ضبط_قيمة_حسب_دوت": "mongomock.helpers.set_value_by_dot",
    "مونجو_موك_هيلبيرس_فيلدس_قائمة_إلى_قاموس": "mongomock.helpers.fields_list_to_dict",
    "مونجو_موك_هيلبيرس_قسّم_هوستس": "mongomock.helpers.split_hosts",
    "مونجو_موك_هيلبيرس_ماك_تاريخ_ووقت_تيميزون_اوار_ين_دوكومينت": "mongomock.helpers.make_datetime_timezone_aware_in_document",
    "مونجو_موك_هيلبيرس_مونجودب_إلى_منطقي": "mongomock.helpers.mongodb_to_bool",
    "مونجو_موك_هيلبيرس_هاشديكت": "mongomock.helpers.hashdict",
    "مونجو_موك_هيلبيرس_هاشديكت_اسحب": "mongomock.helpers.hashdict.pop",
    "مونجو_موك_هيلبيرس_هاشديكت_اسحب_عنصراً": "mongomock.helpers.hashdict.popitem",
    "مونجو_موك_هيلبيرس_هاشديكت_امسح": "mongomock.helpers.hashdict.clear",
    "مونجو_موك_هيلبيرس_هاشديكت_حدّث": "mongomock.helpers.hashdict.update",
    "مونجو_موك_هيلبيرس_هاشديكت_ضبط_افتراضي": "mongomock.helpers.hashdict.setdefault",
    "مونجو_موك_هيلبيرس_وتكنو": "mongomock.helpers.utcnow",
    "مونجو_موك_وبجيكت_يد_وبجيكت_يد": "mongomock.object_id.ObjectId",
    "مونجو_موك_وبيراتيون_فيلور": "mongomock.OperationFailure",
    "مونجو_موك_ينفاليد_URI": "mongomock.InvalidURI",
    "مونجو_موك_ينفاليد_اسم": "mongomock.InvalidName",
    "مونجو_موك_ينفاليد_وبيراتيون": "mongomock.InvalidOperation",
}

MONGOMOCK_CONSTS = {
    "مونجو_موك_سيرفير_فيرسيون": "mongomock.SERVER_VERSION",
    "مونجو_موك_كوليكتيون_ريتورن_دوكومينت_AFTER": "mongomock.collection.ReturnDocument.AFTER",
    "مونجو_موك_كوليكتيون_ريتورن_دوكومينت_قبل": "mongomock.collection.ReturnDocument.BEFORE",
    "مونجو_موك_مونجو_كلينت_مونجو_كلينت_HOST": "mongomock.mongo_client.MongoClient.HOST",
    "مونجو_موك_مونجو_كلينت_مونجو_كلينت_PORT": "mongomock.mongo_client.MongoClient.PORT",
    "مونجو_موك_هيلبيرس_HAVE_بيمونجو": "mongomock.helpers.HAVE_PYMONGO",
    "مونجو_موك_هيلبيرس_اسيندينج": "mongomock.helpers.ASCENDING",
    "مونجو_موك_هيلبيرس_ديسيندينج": "mongomock.helpers.DESCENDING",
}

IMPORT_MODULES = ['mongomock', 'mongomock.aggregate', 'mongomock.codec_options', 'mongomock.collection', 'mongomock.command_cursor', 'mongomock.database', 'mongomock.filtering', 'mongomock.gridfs', 'mongomock.helpers', 'mongomock.mongo_client', 'mongomock.not_implemented', 'mongomock.object_id', 'mongomock.patch', 'mongomock.read_concern', 'mongomock.read_preferences', 'mongomock.results', 'mongomock.store', 'mongomock.thread', 'mongomock.write_concern']
IMPORT_CHECK = r"(?<![\w.])(?:mongomock)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MONGOMOCK_HELP = [
    "# mongomock - محاكاة مونجو",
]

_MONGOMOCK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mongomock_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MONGOMOCK_CONSTS:
        return MONGOMOCK_CONSTS[word]
    if word in MONGOMOCK_FUNCS:
        return MONGOMOCK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MONGOMOCK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MONGOMOCK_TOKEN.sub(_mongomock_replace, text)
