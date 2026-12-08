"""مولّد تلقائياً — مكتبة connector_sdk_types لـ APL.

مكتبة connector_sdk_types للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية connector_sdk_types، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CONNECTOR_SDK_TYPES_FUNCS = {
    "كونيكتور_سدك_أنواع_سيرياليزيرس_فيلد_انوتاتيد_فيلد": "connector_sdk_types.serializers.field.AnnotatedField",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_فيلد_ديسكريميناتور": "connector_sdk_types.serializers.field.Discriminator",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_فيلد_سيكريت_فيلد": "connector_sdk_types.serializers.field.SecretField",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_فيلد_سيمانتيك_نوع": "connector_sdk_types.serializers.field.SemanticType",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_فيلد_فيلد_نوع": "connector_sdk_types.serializers.field.FieldType",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_فيلد_هيدين_فيلد": "connector_sdk_types.serializers.field.HiddenField",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_ينوم_أساس_ينوم": "connector_sdk_types.serializers.enum.BaseEnum",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_ينوم_أساس_ينوم_فاليد_ميمبيرس": "connector_sdk_types.serializers.enum.BaseEnum.valid_members",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_ينوم_أساس_ينوم_قيم": "connector_sdk_types.serializers.enum.BaseEnum.values",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_ينوم_أساس_ينوم_يملك_قيمة": "connector_sdk_types.serializers.enum.BaseEnum.has_value",
    "كونيكتور_سدك_أنواع_وي_بروب_اجريجات_بروب_ستاتوس": "connector_sdk_types.oai.probe.aggregate_probe_status",
    "كونيكتور_سدك_أنواع_وي_بروب_افتراضي_بروب_خطأ_مابير": "connector_sdk_types.oai.probe.default_probe_error_mapper",
    "كونيكتور_سدك_أنواع_وي_بروب_بروب_اكاونت_لابيل": "connector_sdk_types.oai.probe.probe_account_label",
    "كونيكتور_سدك_أنواع_وي_بروب_بروب_تشيك_سبيك": "connector_sdk_types.oai.probe.ProbeCheckSpec",
    "كونيكتور_سدك_أنواع_وي_بروب_بروب_سيسيون": "connector_sdk_types.oai.probe.ProbeSession",
    "كونيكتور_سدك_أنواع_وي_بروب_بروب_سيسيون_افتح": "connector_sdk_types.oai.probe.ProbeSession.open",
    "كونيكتور_سدك_أنواع_وي_بروب_بروب_سيسيون_افتح_تزامن": "connector_sdk_types.oai.probe.ProbeSession.open_sync",
    "كونيكتور_سدك_أنواع_وي_بروب_بروب_سيسيون_ريكوير_ريكويست": "connector_sdk_types.oai.probe.ProbeSession.require_request",
    "كونيكتور_سدك_أنواع_وي_بروب_بروب_سيسيون_وس": "connector_sdk_types.oai.probe.ProbeSession.use",
    "كونيكتور_سدك_أنواع_وي_بروب_بروب_سيسيون_وس_تزامن": "connector_sdk_types.oai.probe.ProbeSession.use_sync",
    "كونيكتور_سدك_أنواع_وي_بروب_بروب_عينة_اسوسياتيون": "connector_sdk_types.oai.probe.probe_sample_association",
    "كونيكتور_سدك_أنواع_وي_بروب_بروب_عينة_اكاونت": "connector_sdk_types.oai.probe.probe_sample_account",
    "كونيكتور_سدك_أنواع_وي_بروب_بروب_عينة_كابابيليتي_إعداد": "connector_sdk_types.oai.probe.probe_sample_capability_config",
    "كونيكتور_سدك_أنواع_وي_بروب_بروب_عينة_كوستوم_اتريبوتيس": "connector_sdk_types.oai.probe.probe_sample_custom_attributes",
    "كونيكتور_سدك_أنواع_وي_بروب_بروب_عينة_ينتيتليمينت": "connector_sdk_types.oai.probe.probe_sample_entitlement",
    "كونيكتور_سدك_أنواع_وي_بروب_بروب_فيلور_ميساج": "connector_sdk_types.oai.probe.probe_failure_message",
    "كونيكتور_سدك_أنواع_وي_بروب_بروب_كابابيليتي_إعداد_تشيك": "connector_sdk_types.oai.probe.probe_capability_config_check",
    "كونيكتور_سدك_أنواع_وي_بروب_سكيبيد_بروب_تشيك": "connector_sdk_types.oai.probe.skipped_probe_check",
    "كونيكتور_سدك_أنواع_وي_بروب_شغّل_بروب": "connector_sdk_types.oai.probe.run_probe",
    "كونيكتور_سدك_أنواع_وي_بروب_شغّل_بروب_تزامن": "connector_sdk_types.oai.probe.run_probe_sync",
    "كونيكتور_سدك_أنواع_وي_بروب_منقضي_مس": "connector_sdk_types.oai.probe.elapsed_ms",
    "كونيكتور_سدك_أنواع_وي_بروب_ونسوبورتيد_بروب_تشيك": "connector_sdk_types.oai.probe.unsupported_probe_check",
    "كونيكتور_سدك_أنواع_وي_فينجيربرينت_ريكويست_فينجيربرينت": "connector_sdk_types.oai.fingerprint.request_fingerprint",
    "كونيكتور_سدك_أنواع_وي_كابابيليتي_اوث_ريكويست": "connector_sdk_types.oai.capability.AuthRequest",
    "كونيكتور_سدك_أنواع_وي_كابابيليتي_ريكويست": "connector_sdk_types.oai.capability.Request",
    "كونيكتور_سدك_أنواع_وي_مودوليس_اكسيس_جراف_روليس_مودول_أنواع_اكسيس_جراف_روليس_سيتينجس": "connector_sdk_types.oai.modules.access_graph_rules_module_types.AccessGraphRulesSettings",
    "كونيكتور_سدك_أنواع_وي_مودوليس_بروب_مودول_أنواع_بروب_سيتينجس": "connector_sdk_types.oai.modules.probe_module_types.ProbeSettings",
    "كونيكتور_سدك_أنواع_وي_مودوليس_بروب_مودول_أنواع_بروب_سيتينجس_افتراضي": "connector_sdk_types.oai.modules.probe_module_types.ProbeSettings.default",
    "كونيكتور_سدك_أنواع_وي_مودوليس_بروب_مودول_أنواع_بروب_سيتينجس_ديسابليد": "connector_sdk_types.oai.modules.probe_module_types.ProbeSettings.disabled",
    "كونيكتور_سدك_أنواع_وي_مودوليس_بروب_مودول_أنواع_بروب_سيتينجس_مانوال": "connector_sdk_types.oai.modules.probe_module_types.ProbeSettings.manual",
    "كونيكتور_سدك_أنواع_وي_مودوليس_كريدينتيالس_مودول_أنواع_O_اوث_إعداد": "connector_sdk_types.oai.modules.credentials_module_types.OAuthConfig",
    "كونيكتور_سدك_أنواع_وي_مودوليس_كريدينتيالس_مودول_أنواع_اوث_موديل": "connector_sdk_types.oai.modules.credentials_module_types.AuthModel",
    "كونيكتور_سدك_أنواع_وي_مودوليس_كريدينتيالس_مودول_أنواع_كريدينتيال_إعداد": "connector_sdk_types.oai.modules.credentials_module_types.CredentialConfig",
    "كونيكتور_سدك_أنواع_وي_مودوليس_كريدينتيالس_مودول_أنواع_كريدينتيالس_سيتينجس": "connector_sdk_types.oai.modules.credentials_module_types.CredentialsSettings",
    "كونيكتور_سدك_أنواع_وي_مودوليس_كريدينتيالس_مودول_أنواع_كريدينتيالس_سيتينجس_افتراضي": "connector_sdk_types.oai.modules.credentials_module_types.CredentialsSettings.default",
    "كونيكتور_سدك_أنواع_وي_مودوليس_كريدينتيالس_مودول_أنواع_يمبتي_سيتينجس": "connector_sdk_types.oai.modules.credentials_module_types.EmptySettings",
    "كونيكتور_سدك_أنواع_وي_مودوليس_كونفيجوريد_كابابيليتيس_أنواع_كونفيجوريد_كابابيليتيس": "connector_sdk_types.oai.modules.configured_capabilities_types.ConfiguredCapabilities",
    "كونيكتور_سدك_أنواع_وي_مودوليس_معدل_ليميتينج_أنواع_معدل_حد_إعداد": "connector_sdk_types.oai.modules.rate_limiting_types.RateLimitConfig",
    "كونيكتور_سدك_أنواع_وي_مودوليس_معدل_ليميتينج_أنواع_معدل_حد_إعداد_أساس": "connector_sdk_types.oai.modules.rate_limiting_types.RateLimitConfigBase",
    "كونيكتور_سدك_أنواع_وي_مودوليس_معدل_ليميتينج_أنواع_معدل_حد_إعداد_افتراضي": "connector_sdk_types.oai.modules.rate_limiting_types.RateLimitConfig.default",
    "كونيكتور_سدك_أنواع_وي_مودوليس_معدل_ليميتينج_أنواع_معدل_حد_إعداد_وفيروريت": "connector_sdk_types.oai.modules.rate_limiting_types.RateLimitConfig.overwrite",
    "كونيكتور_سدك_أنواع_وي_مودوليس_معدل_ليميتينج_أنواع_معدل_حد_بوليسي_ساورك": "connector_sdk_types.oai.modules.rate_limiting_types.RateLimitPolicySource",
    "كونيكتور_سدك_أنواع_وي_مودوليس_معدل_ليميتينج_أنواع_معدل_حد_ستراتيجي": "connector_sdk_types.oai.modules.rate_limiting_types.RateLimitStrategy",
    "كونيكتور_سدك_أنواع_وي_مودوليس_معدل_ليميتينج_أنواع_معدل_حد_يكستراكتور": "connector_sdk_types.oai.modules.rate_limiting_types.RateLimitExtractor",
    "كونيكتور_سدك_أنواع_وي_مودوليس_معدل_ليميتينج_أنواع_معدل_حد_يكستراكتور_ريسبونس": "connector_sdk_types.oai.modules.rate_limiting_types.RateLimitExtractorResponse",
    "كونيكتور_سدك_أنواع_وي_مودوليس_معدل_ليميتينج_أنواع_معدل_حد_يكستراكتور_يكستراكت": "connector_sdk_types.oai.modules.rate_limiting_types.RateLimitExtractor.extract",
    "كونيكتور_سدك_أنواع_وي_مودوليس_وث_مودول_أنواع_O_اوث_ريكويست": "connector_sdk_types.oai.modules.oauth_module_types.OAuthRequest",
    "كونيكتور_سدك_أنواع_وي_مودوليس_وث_مودول_أنواع_O_اوث_سيتينجس": "connector_sdk_types.oai.modules.oauth_module_types.OAuthSettings",
    "كونيكتور_سدك_أنواع_وي_مودوليس_وث_مودول_أنواع_O_اوث_فلو_نوع": "connector_sdk_types.oai.modules.oauth_module_types.OAuthFlowType",
    "كونيكتور_سدك_أنواع_وي_مودوليس_وث_مودول_أنواع_O_اوث_كابابيليتيس": "connector_sdk_types.oai.modules.oauth_module_types.OAuthCapabilities",
    "كونيكتور_سدك_أنواع_وي_مودوليس_وث_مودول_أنواع_ريكويست_بيانات_نوع": "connector_sdk_types.oai.modules.oauth_module_types.RequestDataType",
    "كونيكتور_سدك_أنواع_وي_مودوليس_وث_مودول_أنواع_ريكويست_ميثود": "connector_sdk_types.oai.modules.oauth_module_types.RequestMethod",
    "كونيكتور_سدك_أنواع_وي_مودوليس_وث_مودول_أنواع_كلينت_اوثينتيكاتيون_ميثود": "connector_sdk_types.oai.modules.oauth_module_types.ClientAuthenticationMethod",
    "كونيكتور_سدك_أنواع_وي_مودوليس_يتسم_مودول_أنواع_تيكيت_معلومات": "connector_sdk_types.oai.modules.itsm_module_types.TicketInfo",
    "كونيكتور_سدك_أنواع_وي_مودوليس_يتسم_مودول_أنواع_يتسم_سيتينجس": "connector_sdk_types.oai.modules.itsm_module_types.ItsmSettings",
    "كونيكتور_سدك_أنواع_وي_وتيلس_كابابيليتي_ليفيل_جلب_كابابيليتي_ليفيل_فروم_اسم": "connector_sdk_types.oai.utils.capability_level.get_capability_level_from_name",
    "كونيكتور_سدك_أنواع_يرورس_ميتاداتا_بويلد_ميتاداتا": "connector_sdk_types.errors.metadata.build_metadata",
}

CONNECTOR_SDK_TYPES_CONSTS = {
    "كونيكتور_سدك_أنواع_LIMIT_سيلينج": "connector_sdk_types.LIMIT_CEILING",
    "كونيكتور_سدك_أنواع_ريكويستس_PER_نافذة_سيلينج": "connector_sdk_types.REQUESTS_PER_WINDOW_CEILING",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_فيلد_سيمانتيك_نوع_AWS_ROLE_ARN": "connector_sdk_types.serializers.field.SemanticType.AWS_ROLE_ARN",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_فيلد_سيمانتيك_نوع_AWS_يكستيرنال_ID": "connector_sdk_types.serializers.field.SemanticType.AWS_EXTERNAL_ID",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_فيلد_سيمانتيك_نوع_ENUM_مابينج": "connector_sdk_types.serializers.field.SemanticType.ENUM_MAPPING",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_فيلد_سيمانتيك_نوع_KEY_PAIR": "connector_sdk_types.serializers.field.SemanticType.KEY_PAIR",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_فيلد_سيمانتيك_نوع_NON_HUMAN_اكاونت_ID": "connector_sdk_types.serializers.field.SemanticType.NON_HUMAN_ACCOUNT_ID",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_فيلد_سيمانتيك_نوع_ابليكاتيون_ID": "connector_sdk_types.serializers.field.SemanticType.APPLICATION_ID",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_فيلد_سيمانتيك_نوع_ابليكاتيون_ينستانك_ID": "connector_sdk_types.serializers.field.SemanticType.APPLICATION_INSTANCE_ID",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_فيلد_سيمانتيك_نوع_اكاونت_ID": "connector_sdk_types.serializers.field.SemanticType.ACCOUNT_ID",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_فيلد_سيمانتيك_نوع_اوكسيلياري_اكاونت_ID": "connector_sdk_types.serializers.field.SemanticType.AUXILIARY_ACCOUNT_ID",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_فيلد_سيمانتيك_نوع_باسورد": "connector_sdk_types.serializers.field.SemanticType.PASSWORD",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_فيلد_سيمانتيك_نوع_تيكيت_ID": "connector_sdk_types.serializers.field.SemanticType.TICKET_ID",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_فيلد_سيمانتيك_نوع_تيكيت_ترانسيتيون_ID": "connector_sdk_types.serializers.field.SemanticType.TICKET_TRANSITION_ID",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_فيلد_سيمانتيك_نوع_تيكيت_ستاتوس_ID": "connector_sdk_types.serializers.field.SemanticType.TICKET_STATUS_ID",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_فيلد_سيمانتيك_نوع_تيكيت_كومينت_ID": "connector_sdk_types.serializers.field.SemanticType.TICKET_COMMENT_ID",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_فيلد_سيمانتيك_نوع_تينانت_ID": "connector_sdk_types.serializers.field.SemanticType.TENANT_ID",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_فيلد_سيمانتيك_نوع_ريساورك_ID": "connector_sdk_types.serializers.field.SemanticType.RESOURCE_ID",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_فيلد_سيمانتيك_نوع_ريساورك_TYPE": "connector_sdk_types.serializers.field.SemanticType.RESOURCE_TYPE",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_فيلد_سيمانتيك_نوع_سيرفيك_اكاونت_كلينت_ID": "connector_sdk_types.serializers.field.SemanticType.SERVICE_ACCOUNT_CLIENT_ID",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_فيلد_سيمانتيك_نوع_كريدينتيال_ID": "connector_sdk_types.serializers.field.SemanticType.CREDENTIAL_ID",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_فيلد_سيمانتيك_نوع_كوستوم_اتريبوتيس": "connector_sdk_types.serializers.field.SemanticType.CUSTOM_ATTRIBUTES",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_فيلد_سيمانتيك_نوع_يديمبوتينسي_KEY": "connector_sdk_types.serializers.field.SemanticType.IDEMPOTENCY_KEY",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_فيلد_سيمانتيك_نوع_ينتيتليمينت_ID": "connector_sdk_types.serializers.field.SemanticType.ENTITLEMENT_ID",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_فيلد_سيمانتيك_نوع_ينتيتليمينت_TYPE": "connector_sdk_types.serializers.field.SemanticType.ENTITLEMENT_TYPE",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_فيلد_فيلد_نوع_MULTI_LINES": "connector_sdk_types.serializers.field.FieldType.MULTI_LINES",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_فيلد_فيلد_نوع_سيكريت": "connector_sdk_types.serializers.field.FieldType.SECRET",
    "كونيكتور_سدك_أنواع_سيرياليزيرس_فيلد_فيلد_نوع_هيدين": "connector_sdk_types.serializers.field.FieldType.HIDDEN",
    "كونيكتور_سدك_أنواع_ماكسيموم_ريتريس": "connector_sdk_types.MAXIMUM_RETRIES",
    "كونيكتور_سدك_أنواع_وي_LIMIT_سيلينج": "connector_sdk_types.oai.LIMIT_CEILING",
    "كونيكتور_سدك_أنواع_وي_ريكويستس_PER_نافذة_سيلينج": "connector_sdk_types.oai.REQUESTS_PER_WINDOW_CEILING",
    "كونيكتور_سدك_أنواع_وي_ماكسيموم_ريتريس": "connector_sdk_types.oai.MAXIMUM_RETRIES",
    "كونيكتور_سدك_أنواع_وي_مودوليس_LIMIT_سيلينج": "connector_sdk_types.oai.modules.LIMIT_CEILING",
    "كونيكتور_سدك_أنواع_وي_مودوليس_ريكويستس_PER_نافذة_سيلينج": "connector_sdk_types.oai.modules.REQUESTS_PER_WINDOW_CEILING",
    "كونيكتور_سدك_أنواع_وي_مودوليس_كريدينتيالس_مودول_أنواع_اوث_موديل_BASIC": "connector_sdk_types.oai.modules.credentials_module_types.AuthModel.BASIC",
    "كونيكتور_سدك_أنواع_وي_مودوليس_كريدينتيالس_مودول_أنواع_اوث_موديل_EMPTY": "connector_sdk_types.oai.modules.credentials_module_types.AuthModel.EMPTY",
    "كونيكتور_سدك_أنواع_وي_مودوليس_كريدينتيالس_مودول_أنواع_اوث_موديل_JWT": "connector_sdk_types.oai.modules.credentials_module_types.AuthModel.JWT",
    "كونيكتور_سدك_أنواع_وي_مودوليس_كريدينتيالس_مودول_أنواع_اوث_موديل_KEY_PAIR": "connector_sdk_types.oai.modules.credentials_module_types.AuthModel.KEY_PAIR",
    "كونيكتور_سدك_أنواع_وي_مودوليس_كريدينتيالس_مودول_أنواع_اوث_موديل_OAUTH": "connector_sdk_types.oai.modules.credentials_module_types.AuthModel.OAUTH",
    "كونيكتور_سدك_أنواع_وي_مودوليس_كريدينتيالس_مودول_أنواع_اوث_موديل_OAUTH_كلينت_كريدينتيالس": "connector_sdk_types.oai.modules.credentials_module_types.AuthModel.OAUTH_CLIENT_CREDENTIALS",
    "كونيكتور_سدك_أنواع_وي_مودوليس_كريدينتيالس_مودول_أنواع_اوث_موديل_TOKEN": "connector_sdk_types.oai.modules.credentials_module_types.AuthModel.TOKEN",
    "كونيكتور_سدك_أنواع_وي_مودوليس_كريدينتيالس_مودول_أنواع_اوث_موديل_سيرفيك_اكاونت": "connector_sdk_types.oai.modules.credentials_module_types.AuthModel.SERVICE_ACCOUNT",
    "كونيكتور_سدك_أنواع_وي_مودوليس_كريدينتيالس_مودول_أنواع_اوث_موديل_وث1": "connector_sdk_types.oai.modules.credentials_module_types.AuthModel.OAUTH1",
    "كونيكتور_سدك_أنواع_وي_مودوليس_ماكسيموم_ريتريس": "connector_sdk_types.oai.modules.MAXIMUM_RETRIES",
    "كونيكتور_سدك_أنواع_وي_مودوليس_معدل_ليميتينج_أنواع_FIXED_DECAY_FLOOR": "connector_sdk_types.oai.modules.rate_limiting_types.FIXED_DECAY_FLOOR",
    "كونيكتور_سدك_أنواع_وي_مودوليس_معدل_ليميتينج_أنواع_LIMIT_سيلينج": "connector_sdk_types.oai.modules.rate_limiting_types.LIMIT_CEILING",
    "كونيكتور_سدك_أنواع_وي_مودوليس_معدل_ليميتينج_أنواع_ريكويستس_PER_نافذة_سيلينج": "connector_sdk_types.oai.modules.rate_limiting_types.REQUESTS_PER_WINDOW_CEILING",
    "كونيكتور_سدك_أنواع_وي_مودوليس_معدل_ليميتينج_أنواع_ماكسيموم_ريتريس": "connector_sdk_types.oai.modules.rate_limiting_types.MAXIMUM_RETRIES",
    "كونيكتور_سدك_أنواع_وي_مودوليس_معدل_ليميتينج_أنواع_معدل_حد_بوليسي_ساورك_SDK": "connector_sdk_types.oai.modules.rate_limiting_types.RateLimitPolicySource.SDK",
    "كونيكتور_سدك_أنواع_وي_مودوليس_معدل_ليميتينج_أنواع_معدل_حد_بوليسي_ساورك_كابابيليتي": "connector_sdk_types.oai.modules.rate_limiting_types.RateLimitPolicySource.CAPABILITY",
    "كونيكتور_سدك_أنواع_وي_مودوليس_معدل_ليميتينج_أنواع_معدل_حد_بوليسي_ساورك_كالير": "connector_sdk_types.oai.modules.rate_limiting_types.RateLimitPolicySource.CALLER",
    "كونيكتور_سدك_أنواع_وي_مودوليس_معدل_ليميتينج_أنواع_معدل_حد_بوليسي_ساورك_كونيكتور": "connector_sdk_types.oai.modules.rate_limiting_types.RateLimitPolicySource.CONNECTOR",
    "كونيكتور_سدك_أنواع_وي_مودوليس_معدل_ليميتينج_أنواع_معدل_حد_ستراتيجي_FIXED": "connector_sdk_types.oai.modules.rate_limiting_types.RateLimitStrategy.FIXED",
    "كونيكتور_سدك_أنواع_وي_مودوليس_معدل_ليميتينج_أنواع_معدل_حد_ستراتيجي_ادابتيف": "connector_sdk_types.oai.modules.rate_limiting_types.RateLimitStrategy.ADAPTIVE",
    "كونيكتور_سدك_أنواع_وي_مودوليس_وث_مودول_أنواع_O_اوث_فلو_نوع_CODE_FLOW": "connector_sdk_types.oai.modules.oauth_module_types.OAuthFlowType.CODE_FLOW",
    "كونيكتور_سدك_أنواع_وي_مودوليس_وث_مودول_أنواع_O_اوث_فلو_نوع_كلينت_كريدينتيالس": "connector_sdk_types.oai.modules.oauth_module_types.OAuthFlowType.CLIENT_CREDENTIALS",
    "كونيكتور_سدك_أنواع_وي_مودوليس_وث_مودول_أنواع_ريكويست_بيانات_نوع_JSON": "connector_sdk_types.oai.modules.oauth_module_types.RequestDataType.JSON",
    "كونيكتور_سدك_أنواع_وي_مودوليس_وث_مودول_أنواع_ريكويست_بيانات_نوع_QUERY": "connector_sdk_types.oai.modules.oauth_module_types.RequestDataType.QUERY",
    "كونيكتور_سدك_أنواع_وي_مودوليس_وث_مودول_أنواع_ريكويست_بيانات_نوع_فورمداتا": "connector_sdk_types.oai.modules.oauth_module_types.RequestDataType.FORMDATA",
    "كونيكتور_سدك_أنواع_وي_مودوليس_وث_مودول_أنواع_ريكويست_ميثود_GET": "connector_sdk_types.oai.modules.oauth_module_types.RequestMethod.GET",
    "كونيكتور_سدك_أنواع_وي_مودوليس_وث_مودول_أنواع_ريكويست_ميثود_POST": "connector_sdk_types.oai.modules.oauth_module_types.RequestMethod.POST",
    "كونيكتور_سدك_أنواع_وي_مودوليس_وث_مودول_أنواع_كلينت_اوثينتيكاتيون_ميثود_كلينت_سيكريت_BASIC": "connector_sdk_types.oai.modules.oauth_module_types.ClientAuthenticationMethod.CLIENT_SECRET_BASIC",
    "كونيكتور_سدك_أنواع_وي_مودوليس_وث_مودول_أنواع_كلينت_اوثينتيكاتيون_ميثود_كلينت_سيكريت_POST": "connector_sdk_types.oai.modules.oauth_module_types.ClientAuthenticationMethod.CLIENT_SECRET_POST",
}

IMPORT_MODULES = ['connector_sdk_types', 'connector_sdk_types.errors.metadata', 'connector_sdk_types.oai', 'connector_sdk_types.oai.capability', 'connector_sdk_types.oai.fingerprint', 'connector_sdk_types.oai.modules', 'connector_sdk_types.oai.modules.access_graph_rules_module_types', 'connector_sdk_types.oai.modules.configured_capabilities_types', 'connector_sdk_types.oai.modules.credentials_module_types', 'connector_sdk_types.oai.modules.itsm_module_types', 'connector_sdk_types.oai.modules.oauth_module_types', 'connector_sdk_types.oai.modules.probe_module_types', 'connector_sdk_types.oai.modules.rate_limiting_types', 'connector_sdk_types.oai.probe', 'connector_sdk_types.oai.utils.capability_level', 'connector_sdk_types.serializers.enum', 'connector_sdk_types.serializers.field']
IMPORT_CHECK = r"(?<![\w.])(?:connector_sdk_types)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CONNECTOR_SDK_TYPES_HELP = [
    "# connector_sdk_types - مكتبة connector_sdk_types للغة APL",
]

_CONNECTOR_SDK_TYPES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _connector_sdk_types_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CONNECTOR_SDK_TYPES_CONSTS:
        return CONNECTOR_SDK_TYPES_CONSTS[word]
    if word in CONNECTOR_SDK_TYPES_FUNCS:
        return CONNECTOR_SDK_TYPES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CONNECTOR_SDK_TYPES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CONNECTOR_SDK_TYPES_TOKEN.sub(_connector_sdk_types_replace, text)
