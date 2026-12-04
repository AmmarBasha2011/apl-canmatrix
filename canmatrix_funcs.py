"""مولّد تلقائياً — مكتبة canmatrix لـ APL.

مكتبة canmatrix للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية canmatrix، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CANMATRIX_FUNCS = {
    "كانماتريكس_اربط_اربط_فرام_حسب_سيجنال_بدء_بيت": "canmatrix.join.join_frame_by_signal_start_bit",
    "كانماتريكس_اربط_اربط_فرام_فور_مانوفاكتورير": "canmatrix.join.join_frame_for_manufacturer",
    "كانماتريكس_اربط_رينام_فرام_ويث_ساي_اكرونيم": "canmatrix.join.rename_frame_with_sae_acronym",
    "كانماتريكس_اربط_رينام_فرام_ويث_يد": "canmatrix.join.rename_frame_with_id",
    "كانماتريكس_اربط_قائمة_بجن": "canmatrix.join.list_pgn",
    "كانماتريكس_اربط_يدس_شارينج_سام_بجن": "canmatrix.join.ids_sharing_same_pgn",
    "كانماتريكس_انسخ_انسخ_سيجنال": "canmatrix.copy.copy_signal",
    "كانماتريكس_انسخ_انسخ_فرام": "canmatrix.copy.copy_frame",
    "كانماتريكس_انسخ_انسخ_يكو": "canmatrix.copy.copy_ecu",
    "كانماتريكس_انسخ_انسخ_يكو_ويث_فراميس": "canmatrix.copy.copy_ecu_with_frames",
    "كانماتريكس_اوتوسار_E_2_E_بروبيرتيس_اوتوسار_E_2_E_بروبيرتيس": "canmatrix.AutosarE2EProperties.AutosarE2EProperties",
    "كانماتريكس_اوتوسار_سيك_OC_بروبيرتيس_اوتوسار_سيك_OC_بروبيرتيس": "canmatrix.AutosarSecOCProperties.AutosarSecOCProperties",
    "كانماتريكس_ج_1939_ديكودير_ج_1939_ديكودير": "canmatrix.j1939_decoder.j1939_decoder",
    "كانماتريكس_ج_1939_ديكودير_ج_1939_ديكودير_ديكود": "canmatrix.j1939_decoder.j1939_decoder.decode",
    "كانماتريكس_سجل_سيتوب_لوجير": "canmatrix.log.setup_logger",
    "كانماتريكس_سجل_ضبط_سجل_ليفيل": "canmatrix.log.set_log_level",
    "كانماتريكس_عشري_فاكتوري_عشري_فاكتوري": "canmatrix.FloatFactory.FloatFactory",
    "كانماتريكس_عشري_فاكتوري_عشري_فاكتوري_جلب_عشري": "canmatrix.FloatFactory.FloatFactory.get_float",
    "كانماتريكس_عشري_فاكتوري_عشري_فاكتوري_جلب_عشري_فاكتوري": "canmatrix.FloatFactory.FloatFactory.get_float_factory",
    "كانماتريكس_عشري_فاكتوري_عشري_فاكتوري_ضبط_عشري_فاكتوري": "canmatrix.FloatFactory.FloatFactory.set_float_factory",
    "كانماتريكس_فورماتس_اركسمل_إنشاء_سوب_يليمينت": "canmatrix.formats.arxml.create_sub_element",
    "كانماتريكس_فورماتس_اركسمل_ار_بيتيوردير_هل_ليتل": "canmatrix.formats.arxml.ar_byteorder_is_little",
    "كانماتريكس_فورماتس_اركسمل_اوتوسار_أساس_بلاتفورم_أنواع": "canmatrix.formats.arxml.AutosarBasePlatformTypes",
    "كانماتريكس_فورماتس_اركسمل_اوتوسار_أساس_بلاتفورم_أنواع_داتاتيب_حسب_ريف": "canmatrix.formats.arxml.AutosarBasePlatformTypes.datatype_by_ref",
    "كانماتريكس_فورماتس_اركسمل_اوتوسار_أساس_بلاتفورم_أنواع_ينكودينج_حسب_ريف": "canmatrix.formats.arxml.AutosarBasePlatformTypes.encoding_by_ref",
    "كانماتريكس_فورماتس_اركسمل_بروسيس_يكو": "canmatrix.formats.arxml.process_ecu",
    "كانماتريكس_فورماتس_اركسمل_جلب_أساس_نوع_من_سيجنال": "canmatrix.formats.arxml.get_base_type_of_signal",
    "كانماتريكس_فورماتس_اركسمل_جلب_سيج_بدو_طبّق_نب": "canmatrix.formats.arxml.get_sig_pdu_map_nb",
    "كانماتريكس_فورماتس_اركسمل_جلب_سيج_يبدو_نب": "canmatrix.formats.arxml.get_sig_ipdu_nb",
    "كانماتريكس_فورماتس_اركسمل_جلب_سيجنالجرب_اند_سيجنالس": "canmatrix.formats.arxml.get_signalgrp_and_signals",
    "كانماتريكس_فورماتس_اركسمل_جلب_سيجنالس": "canmatrix.formats.arxml.get_signals",
    "كانماتريكس_فورماتس_اركسمل_جلب_فرام": "canmatrix.formats.arxml.get_frame",
    "كانماتريكس_فورماتس_اركسمل_جلب_فرام_فروم_كونتينير_يبدو": "canmatrix.formats.arxml.get_frame_from_container_ipdu",
    "كانماتريكس_فورماتس_اركسمل_جلب_فرام_فروم_مولتيبليكسيد_يبدو": "canmatrix.formats.arxml.get_frame_from_multiplexed_ipdu",
    "كانماتريكس_فورماتس_اركسمل_جلب_فراميس_نب": "canmatrix.formats.arxml.get_frames_nb",
    "كانماتريكس_فورماتس_اركسمل_جلب_كان_تريجير_نب": "canmatrix.formats.arxml.get_can_trigger_nb",
    "كانماتريكس_فورماتس_اركسمل_حدّث_فرام_ويث_بدو_تريجيرينجس": "canmatrix.formats.arxml.update_frame_with_pdu_triggerings",
    "كانماتريكس_فورماتس_اركسمل_حمّل": "canmatrix.formats.arxml.load",
    "كانماتريكس_فورماتس_اركسمل_ديكود_فليكسري_هيلبير": "canmatrix.formats.arxml.decode_flexray_helper",
    "كانماتريكس_فورماتس_اركسمل_ديكود_كان_هيلبير": "canmatrix.formats.arxml.decode_can_helper",
    "كانماتريكس_فورماتس_اركسمل_ديكود_كومبو_ميثود": "canmatrix.formats.arxml.decode_compu_method",
    "كانماتريكس_فورماتس_اركسمل_ديكود_يثيرنيت_هيلبير": "canmatrix.formats.arxml.decode_ethernet_helper",
    "كانماتريكس_فورماتس_اركسمل_ستور_فرام_تيمينجس": "canmatrix.formats.arxml.store_frame_timings",
    "كانماتريكس_فورماتس_اركسمل_فرّغ": "canmatrix.formats.arxml.dump",
    "كانماتريكس_فورماتس_اركسمل_كونتينتيرس_ار_ليتل_ينديان": "canmatrix.formats.arxml.containters_are_little_endian",
    "كانماتريكس_فورماتس_اركسمل_يركسمل": "canmatrix.formats.arxml.Earxml",
    "كانماتريكس_فورماتس_اركسمل_يركسمل_ار_مسار_إلى_كس_مسار": "canmatrix.formats.arxml.Earxml.ar_path_to_x_path",
    "كانماتريكس_فورماتس_اركسمل_يركسمل_افتح": "canmatrix.formats.arxml.Earxml.open",
    "كانماتريكس_فورماتس_اركسمل_يركسمل_جد": "canmatrix.formats.arxml.Earxml.find",
    "كانماتريكس_فورماتس_اركسمل_يركسمل_جد_تشيلدرين_حسب_مسار": "canmatrix.formats.arxml.Earxml.find_children_by_path",
    "كانماتريكس_فورماتس_اركسمل_يركسمل_جد_ريفيرينسيس_من_نوع": "canmatrix.formats.arxml.Earxml.find_references_of_type",
    "كانماتريكس_فورماتس_اركسمل_يركسمل_جلب_بارينت_ويث_اسم": "canmatrix.formats.arxml.Earxml.get_parent_with_name",
    "كانماتريكس_فورماتس_اركسمل_يركسمل_جلب_تشيلد": "canmatrix.formats.arxml.Earxml.get_child",
    "كانماتريكس_فورماتس_اركسمل_يركسمل_جلب_تشيلدرين": "canmatrix.formats.arxml.Earxml.get_children",
    "كانماتريكس_فورماتس_اركسمل_يركسمل_جلب_ريفيرينكابل_بارينت": "canmatrix.formats.arxml.Earxml.get_referencable_parent",
    "كانماتريكس_فورماتس_اركسمل_يركسمل_جلب_سوب_حسب_اسم": "canmatrix.formats.arxml.Earxml.get_sub_by_name",
    "كانماتريكس_فورماتس_اركسمل_يركسمل_جلب_شورت_اسم": "canmatrix.formats.arxml.Earxml.get_short_name",
    "كانماتريكس_فورماتس_اركسمل_يركسمل_جلب_شورت_اسم_مسار": "canmatrix.formats.arxml.Earxml.get_short_name_path",
    "كانماتريكس_فورماتس_اركسمل_يركسمل_جلب_شورت_اسم_مسار_من_يليمينت": "canmatrix.formats.arxml.Earxml.get_short_name_path_of_element",
    "كانماتريكس_فورماتس_اركسمل_يركسمل_جلب_كل_سوب_حسب_اسم": "canmatrix.formats.arxml.Earxml.get_all_sub_by_name",
    "كانماتريكس_فورماتس_اركسمل_يركسمل_جلب_يكو_ينستانك": "canmatrix.formats.arxml.Earxml.get_ecu_instance",
    "كانماتريكس_فورماتس_اركسمل_يركسمل_جلب_يليمينت_اسم": "canmatrix.formats.arxml.Earxml.get_element_name",
    "كانماتريكس_فورماتس_اركسمل_يركسمل_جلب_يليمينت_ديسك": "canmatrix.formats.arxml.Earxml.get_element_desc",
    "كانماتريكس_فورماتس_اركسمل_يركسمل_سيليكتور": "canmatrix.formats.arxml.Earxml.selector",
    "كانماتريكس_فورماتس_اركسمل_يركسمل_فولو_ريف": "canmatrix.formats.arxml.Earxml.follow_ref",
    "كانماتريكس_فورماتس_اركسمل_يركسمل_فولو_كل_ريف": "canmatrix.formats.arxml.Earxml.follow_all_ref",
    "كانماتريكس_فورماتس_اركسمل_يركسمل_فيل_كاتشيس": "canmatrix.formats.arxml.Earxml.fill_caches",
    "كانماتريكس_فورماتس_اركسمل_يركسمل_فيندال": "canmatrix.formats.arxml.Earxml.findall",
    "كانماتريكس_فورماتس_اركسمل_يفال_نوع_من_سيجنال": "canmatrix.formats.arxml.eval_type_of_signal",
    "كانماتريكس_فورماتس_اركسمل_يكستراكت_كم_فروم_يكوك": "canmatrix.formats.arxml.extract_cm_from_ecuc",
    "كانماتريكس_فورماتس_اركسمل_يكوك_يكستراكت_سيجنال": "canmatrix.formats.arxml.ecuc_extract_signal",
    "كانماتريكس_فورماتس_اركسمل_يليمينت_يكسيستس": "canmatrix.formats.arxml.element_exists",
    "كانماتريكس_فورماتس_جسون_حمّل": "canmatrix.formats.json.load",
    "كانماتريكس_فورماتس_جسون_فرّغ": "canmatrix.formats.json.dump",
    "كانماتريكس_فورماتس_حمّل": "canmatrix.formats.load",
    "كانماتريكس_فورماتس_حمّل_فلات": "canmatrix.formats.load_flat",
    "كانماتريكس_فورماتس_دبف_حمّل": "canmatrix.formats.dbf.load",
    "كانماتريكس_فورماتس_دبف_ديكود_ديفين": "canmatrix.formats.dbf.decode_define",
    "كانماتريكس_فورماتس_دبف_فرّغ": "canmatrix.formats.dbf.dump",
    "كانماتريكس_فورماتس_دبك_إنشاء_اتريبوت_نص": "canmatrix.formats.dbc.create_attribute_string",
    "كانماتريكس_فورماتس_دبك_إنشاء_ديفين": "canmatrix.formats.dbc.create_define",
    "كانماتريكس_فورماتس_دبك_إنشاء_كومينت_نص": "canmatrix.formats.dbc.create_comment_string",
    "كانماتريكس_فورماتس_دبك_تشيك_ديفين": "canmatrix.formats.dbc.check_define",
    "كانماتريكس_فورماتس_دبك_حمّل": "canmatrix.formats.dbc.load",
    "كانماتريكس_فورماتس_دبك_فرّغ": "canmatrix.formats.dbc.dump",
    "كانماتريكس_فورماتس_دبك_فورمات_عشري": "canmatrix.formats.dbc.format_float",
    "كانماتريكس_فورماتس_دبك_نورماليز_اسم": "canmatrix.formats.dbc.normalize_name",
    "كانماتريكس_فورماتس_دومب": "canmatrix.formats.dumpp",
    "كانماتريكس_فورماتس_سكابي_جلب_فمت": "canmatrix.formats.scapy.get_fmt",
    "كانماتريكس_فورماتس_سكابي_سيجنال_فيلد_سطر": "canmatrix.formats.scapy.signal_field_line",
    "كانماتريكس_فورماتس_سكابي_فرّغ": "canmatrix.formats.scapy.dump",
    "كانماتريكس_فورماتس_سيم_إنشاء_سيجنال": "canmatrix.formats.sym.create_signal",
    "كانماتريكس_فورماتس_سيم_إنشاء_ينوم_فروم_سيجنال_قيم": "canmatrix.formats.sym.create_enum_from_signal_values",
    "كانماتريكس_فورماتس_سيم_بارسينج_خطأ": "canmatrix.formats.sym.ParsingError",
    "كانماتريكس_فورماتس_سيم_حمّل": "canmatrix.formats.sym.load",
    "كانماتريكس_فورماتس_سيم_دوبليكات_موكس_يد_خطأ": "canmatrix.formats.sym.DuplicateMuxIdError",
    "كانماتريكس_فورماتس_سيم_فرّغ": "canmatrix.formats.sym.dump",
    "كانماتريكس_فورماتس_سيم_فورمات_عشري": "canmatrix.formats.sym.format_float",
    "كانماتريكس_فورماتس_فرّغ": "canmatrix.formats.dump",
    "كانماتريكس_فورماتس_فيبيكس_إنشاء_اوتبوت_بورت": "canmatrix.formats.fibex.create_output_port",
    "كانماتريكس_فورماتس_فيبيكس_إنشاء_بدو_تريجيرينج": "canmatrix.formats.fibex.create_pdu_triggering",
    "كانماتريكس_فورماتس_فيبيكس_إنشاء_سوب_يليمينت_تي": "canmatrix.formats.fibex.create_sub_element_te",
    "كانماتريكس_فورماتس_فيبيكس_إنشاء_سوب_يليمينت_فكس": "canmatrix.formats.fibex.create_sub_element_fx",
    "كانماتريكس_فورماتس_فيبيكس_إنشاء_سوب_يليمينت_هو": "canmatrix.formats.fibex.create_sub_element_ho",
    "كانماتريكس_فورماتس_فيبيكس_إنشاء_سيجنال_جمّع_يليمينت": "canmatrix.formats.fibex.create_signal_group_element",
    "كانماتريكس_فورماتس_فيبيكس_إنشاء_سيجنال_ريف": "canmatrix.formats.fibex.create_signal_ref",
    "كانماتريكس_فورماتس_فيبيكس_إنشاء_سيجنال_يد": "canmatrix.formats.fibex.create_signal_id",
    "كانماتريكس_فورماتس_فيبيكس_إنشاء_سيجنال_ينستانك": "canmatrix.formats.fibex.create_signal_instance",
    "كانماتريكس_فورماتس_فيبيكس_إنشاء_سيكوك_كونفيجوراتيون": "canmatrix.formats.fibex.create_secoc_configuration",
    "كانماتريكس_فورماتس_فيبيكس_إنشاء_شورت_اسم_ديسك": "canmatrix.formats.fibex.create_short_name_desc",
    "كانماتريكس_فورماتس_فيبيكس_إنشاء_فرام_تريجيرينج": "canmatrix.formats.fibex.create_frame_triggering",
    "كانماتريكس_فورماتس_فيبيكس_إنشاء_فرام_يليمينت": "canmatrix.formats.fibex.create_frame_element",
    "كانماتريكس_فورماتس_فيبيكس_بيتس_إلى_بيت_نص": "canmatrix.formats.fibex.bits_to_byte_str",
    "كانماتريكس_فورماتس_فيبيكس_جلب_أساس_بيانات_نوع": "canmatrix.formats.fibex.get_base_data_type",
    "كانماتريكس_فورماتس_فيبيكس_جلب_سيجنالس_فور_بدو": "canmatrix.formats.fibex.get_signals_for_pdu",
    "كانماتريكس_فورماتس_فيبيكس_جلب_مولتيبليكسينج_أجزاء_ينفوس": "canmatrix.formats.fibex.get_multiplexing_parts_infos",
    "كانماتريكس_فورماتس_فيبيكس_حمّل": "canmatrix.formats.fibex.load",
    "كانماتريكس_فورماتس_فيبيكس_فرّغ": "canmatrix.formats.fibex.dump",
    "كانماتريكس_فورماتس_فيبيكس_في": "canmatrix.formats.fibex.Fe",
    "كانماتريكس_فورماتس_فيبيكس_في_جد_بارينت": "canmatrix.formats.fibex.Fe.find_parent",
    "كانماتريكس_فورماتس_فيبيكس_في_جلب_ديسك_ور_لونجنام": "canmatrix.formats.fibex.Fe.get_desc_or_longname",
    "كانماتريكس_فورماتس_فيبيكس_في_جلب_ريفيرينكابل_بارينت": "canmatrix.formats.fibex.Fe.get_referencable_parent",
    "كانماتريكس_فورماتس_فيبيكس_في_سن": "canmatrix.formats.fibex.Fe.sn",
    "كانماتريكس_فورماتس_فيبيكس_في_سيليكتور": "canmatrix.formats.fibex.Fe.selector",
    "كانماتريكس_فورماتس_كد_إنشاء_سيجنال": "canmatrix.formats.kcd.create_signal",
    "كانماتريكس_فورماتس_كد_بارس_سيجنال": "canmatrix.formats.kcd.parse_signal",
    "كانماتريكس_فورماتس_كد_حمّل": "canmatrix.formats.kcd.load",
    "كانماتريكس_فورماتس_كد_فرّغ": "canmatrix.formats.kcd.dump",
    "كانماتريكس_فورماتس_كسف_اكتب_يكو_ماتريكس": "canmatrix.formats.csv.write_ecu_matrix",
    "كانماتريكس_فورماتس_كسف_فرّغ": "canmatrix.formats.csv.dump",
    "كانماتريكس_فورماتس_كسف_كسف_رو": "canmatrix.formats.csv.CsvRow",
    "كانماتريكس_فورماتس_كسف_كسف_رو_إلى_كسف": "canmatrix.formats.csv.CsvRow.to_csv",
    "كانماتريكس_فورماتس_كسف_كسف_رو_اكتب": "canmatrix.formats.csv.CsvRow.write",
    "كانماتريكس_فورماتس_كسلس_كومون_جلب_سيجنال": "canmatrix.formats.xls_common.get_signal",
    "كانماتريكس_فورماتس_كسلس_كومون_جلب_فرام_معلومات": "canmatrix.formats.xls_common.get_frame_info",
    "كانماتريكس_فورماتس_لودب": "canmatrix.formats.loadp",
    "كانماتريكس_فورماتس_لودب_فلات": "canmatrix.formats.loadp_flat",
    "كانماتريكس_فورماتس_لودس": "canmatrix.formats.loads",
    "كانماتريكس_فورماتس_لودس_فلات": "canmatrix.formats.loads_flat",
    "كانماتريكس_فورماتس_ودكس_اقرأ_بارام": "canmatrix.formats.odx.read_param",
    "كانماتريكس_فورماتس_ودكس_جد_بارام": "canmatrix.formats.odx.find_param",
    "كانماتريكس_فورماتس_ودكس_جلب_ستروكت": "canmatrix.formats.odx.get_struct",
    "كانماتريكس_فورماتس_ودكس_جلب_ودكس_معلومات": "canmatrix.formats.odx.get_odx_info",
    "كانماتريكس_فورماتس_ودكس_حمّل": "canmatrix.formats.odx.load",
    "كانماتريكس_فورماتس_ودكس_ديكود_كومبوميثود": "canmatrix.formats.odx.decode_compumethod",
    "كانماتريكس_فورماتس_ودكس_سطّح_ديد_معلومات": "canmatrix.formats.odx.flatten_did_info",
    "كانماتريكس_فورماتس_ودكس_ودكس_ريدير": "canmatrix.formats.odx.OdxReader",
    "كانماتريكس_فورماتس_ودكس_ودكس_ريدير_افتح": "canmatrix.formats.odx.OdxReader.open",
    "كانماتريكس_فورماتس_ودكس_ودكس_ريدير_جد": "canmatrix.formats.odx.OdxReader.find",
    "كانماتريكس_فورماتس_ودكس_ودكس_ريدير_جلب_شورت_اسم": "canmatrix.formats.odx.OdxReader.get_short_name",
    "كانماتريكس_فورماتس_ودكس_ودكس_ريدير_فيندال": "canmatrix.formats.odx.OdxReader.findall",
    "كانماتريكس_فورماتس_ويريشارك_إنشاء_ديسيكت_سيجنال": "canmatrix.formats.wireshark.create_dissect_signal",
    "كانماتريكس_فورماتس_ويريشارك_جلب_كوريكت_بيتس_فور_سيجنال": "canmatrix.formats.wireshark.get_coorect_bits_for_signal",
    "كانماتريكس_فورماتس_ويريشارك_فرّغ": "canmatrix.formats.wireshark.dump",
    "كانماتريكس_فورماتس_يامل_حمّل": "canmatrix.formats.yaml.load",
    "كانماتريكس_فورماتس_يامل_فرّغ": "canmatrix.formats.yaml.dump",
    "كانماتريكس_كانكلوستير_كان_كلوستير": "canmatrix.cancluster.CanCluster",
    "كانماتريكس_كانكلوستير_كان_كلوستير_بدو_جاتيوي": "canmatrix.cancluster.CanCluster.pdu_gateway",
    "كانماتريكس_كانكلوستير_كان_كلوستير_جلب_بدو_راوتينج_معلومات": "canmatrix.cancluster.CanCluster.get_pdu_routing_info",
    "كانماتريكس_كانكلوستير_كان_كلوستير_جلب_سيجنال_راوتينج_معلومات": "canmatrix.cancluster.CanCluster.get_signal_routing_info",
    "كانماتريكس_كانكلوستير_كان_كلوستير_حدّث": "canmatrix.cancluster.CanCluster.update",
    "كانماتريكس_كانكلوستير_كان_كلوستير_حدّث_سيجنالس": "canmatrix.cancluster.CanCluster.update_signals",
    "كانماتريكس_كانكلوستير_كان_كلوستير_حدّث_فراميس": "canmatrix.cancluster.CanCluster.update_frames",
    "كانماتريكس_كانكلوستير_كان_كلوستير_حدّث_يكوس": "canmatrix.cancluster.CanCluster.update_ecus",
    "كانماتريكس_كانكلوستير_كان_كلوستير_سيجنال_جاتيوي": "canmatrix.cancluster.CanCluster.signal_gateway",
    "كانماتريكس_كلي_كونفيرت_جلب_فورماتس": "canmatrix.cli.convert.get_formats",
    "كانماتريكس_كومبار_بروباجات_تشانجيس": "canmatrix.compare.propagate_changes",
    "كانماتريكس_كومبار_فرّغ_نتيجة": "canmatrix.compare.dump_result",
    "كانماتريكس_كومبار_كومبار_اتريبوتيس": "canmatrix.compare.compare_attributes",
    "كانماتريكس_كومبار_كومبار_دب": "canmatrix.compare.compare_db",
    "كانماتريكس_كومبار_كومبار_ديفين_قائمة": "canmatrix.compare.compare_define_list",
    "كانماتريكس_كومبار_كومبار_سيجنال": "canmatrix.compare.compare_signal",
    "كانماتريكس_كومبار_كومبار_سيجنال_جمّع": "canmatrix.compare.compare_signal_group",
    "كانماتريكس_كومبار_كومبار_فرام": "canmatrix.compare.compare_frame",
    "كانماتريكس_كومبار_كومبار_قيمة_تابل": "canmatrix.compare.compare_value_table",
    "كانماتريكس_كومبار_كومبار_نتيجة": "canmatrix.compare.CompareResult",
    "كانماتريكس_كومبار_كومبار_نتيجة_أضف_تشيلد": "canmatrix.compare.CompareResult.add_child",
    "كانماتريكس_كومبار_كومبار_يكو": "canmatrix.compare.compare_ecu",
    "كانماتريكس_كونفيرت_كونفيرت": "canmatrix.convert.convert",
    "كانماتريكس_كونفيرت_كونفيرت_بدو_كونتينير_إلى_مولتيبليكسيد": "canmatrix.convert.convert_pdu_container_to_multiplexed",
    "كانماتريكس_وتيلس_اربيتراتيون_يد_كونفيرتير": "canmatrix.utils.arbitration_id_converter",
    "كانماتريكس_وتيلس_باك_بيتسترينج": "canmatrix.utils.pack_bitstring",
    "كانماتريكس_وتيلس_جراوبير": "canmatrix.utils.grouper",
    "كانماتريكس_وتيلس_جلب_جكد": "canmatrix.utils.get_gcd",
    "كانماتريكس_وتيلس_جويس_قيمة": "canmatrix.utils.guess_value",
    "كانماتريكس_وتيلس_ديكود_رقم": "canmatrix.utils.decode_number",
    "كانماتريكس_وتيلس_ضبط_اتريبوت_ويث_نوع_كونفيرسيون": "canmatrix.utils.set_attribute_with_type_conversion",
    "كانماتريكس_وتيلس_كوت_اوار_سباك_قسّم": "canmatrix.utils.quote_aware_space_split",
    "كانماتريكس_وتيلس_كوت_اوار_فاصلة_قسّم": "canmatrix.utils.quote_aware_comma_split",
    "كانماتريكس_وتيلس_نورماليز_قيمة_تابل": "canmatrix.utils.normalize_value_table",
    "كانماتريكس_وتيلس_ونباك_بيتسترينج": "canmatrix.utils.unpack_bitstring",
    "كانماتريكس_وتيلس_يسكاب_اوار_قسّم": "canmatrix.utils.escape_aware_split",
    "كانماتريكس_يكسيبتيونس_J_1939_نيدس_يكستينديد_يدينتيفير": "canmatrix.exceptions.J1939NeedsExtendedIdentifier",
    "كانماتريكس_يكسيبتيونس_اربيتراتيون_يد_اوت_من_مدى": "canmatrix.exceptions.ArbitrationIdOutOfRange",
    "كانماتريكس_يكسيبتيونس_استثناء_تيمبلات": "canmatrix.exceptions.ExceptionTemplate",
    "كانماتريكس_يكسيبتيونس_ديكودينج_فرام_طول": "canmatrix.exceptions.DecodingFrameLength",
    "كانماتريكس_يكسيبتيونس_ديكودينج_كومبليكس_مولتيبليكسيد": "canmatrix.exceptions.DecodingComplexMultiplexed",
    "كانماتريكس_يكسيبتيونس_ديكودينج_كونتينير_بدو": "canmatrix.exceptions.DecodingContainerPdu",
    "كانماتريكس_يكسيبتيونس_ستارتبيت_لوير_زيرو": "canmatrix.exceptions.StartbitLowerZero",
    "كانماتريكس_يكسيبتيونس_ميسينج_موكس_سيجنال": "canmatrix.exceptions.MissingMuxSignal",
    "كانماتريكس_يكسيبتيونس_ينكودينج_كومبليكس_مولتيبليكسيد": "canmatrix.exceptions.EncodingComplexMultiplexed",
    "كانماتريكس_يكسيبتيونس_ينكودينج_كونتينير_بدو": "canmatrix.exceptions.EncodingContainerPdu",
}

CANMATRIX_CONSTS = {
}

IMPORT_MODULES = ['canmatrix', 'canmatrix.ArbitrationId', 'canmatrix.AutosarE2EProperties', 'canmatrix.AutosarSecOCProperties', 'canmatrix.DecodedSignal', 'canmatrix.Define', 'canmatrix.Ecu', 'canmatrix.Endpoint', 'canmatrix.FloatFactory', 'canmatrix.Frame', 'canmatrix.Pdu', 'canmatrix.Signal', 'canmatrix.SignalGroup', 'canmatrix.cancluster', 'canmatrix.cli.convert', 'canmatrix.compare', 'canmatrix.convert', 'canmatrix.copy', 'canmatrix.exceptions', 'canmatrix.formats', 'canmatrix.formats.arxml', 'canmatrix.formats.csv', 'canmatrix.formats.dbc', 'canmatrix.formats.dbf', 'canmatrix.formats.fibex', 'canmatrix.formats.json', 'canmatrix.formats.kcd', 'canmatrix.formats.odx', 'canmatrix.formats.scapy', 'canmatrix.formats.sym', 'canmatrix.formats.wireshark', 'canmatrix.formats.xls_common', 'canmatrix.formats.yaml', 'canmatrix.j1939_decoder', 'canmatrix.join', 'canmatrix.log', 'canmatrix.utils']
IMPORT_CHECK = r"(?<![\w.])(?:canmatrix)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CANMATRIX_HELP = [
    "# canmatrix - مكتبة canmatrix للغة APL",
]

_CANMATRIX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _canmatrix_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CANMATRIX_CONSTS:
        return CANMATRIX_CONSTS[word]
    if word in CANMATRIX_FUNCS:
        return CANMATRIX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CANMATRIX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CANMATRIX_TOKEN.sub(_canmatrix_replace, text)
