"""مولّد تلقائياً — مكتبة mypy_boto3_dlm لـ APL.

مكتبة mypy_boto3_dlm للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mypy_boto3_dlm، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MYPY_BOTO3_DLM_FUNCS = {
    "مكتبة_كلينت_DLM_كلينت": "mypy_boto3_dlm.client.DLMClient",
    "مكتبة_كلينت_DLM_كلينت_إنشاء_ليفيسيكل_بوليسي": "mypy_boto3_dlm.client.DLMClient.create_lifecycle_policy",
    "مكتبة_كلينت_DLM_كلينت_احذف_ليفيسيكل_بوليسي": "mypy_boto3_dlm.client.DLMClient.delete_lifecycle_policy",
    "مكتبة_كلينت_DLM_كلينت_تاج_ريساورك": "mypy_boto3_dlm.client.DLMClient.tag_resource",
    "مكتبة_كلينت_DLM_كلينت_جلب_ليفيسيكل_بوليسي": "mypy_boto3_dlm.client.DLMClient.get_lifecycle_policy",
    "مكتبة_كلينت_DLM_كلينت_جلب_ليفيسيكل_بوليسيس": "mypy_boto3_dlm.client.DLMClient.get_lifecycle_policies",
    "مكتبة_كلينت_DLM_كلينت_جينيرات_بريسيجنيد_ورل": "mypy_boto3_dlm.client.DLMClient.generate_presigned_url",
    "مكتبة_كلينت_DLM_كلينت_حدّث_ليفيسيكل_بوليسي": "mypy_boto3_dlm.client.DLMClient.update_lifecycle_policy",
    "مكتبة_كلينت_DLM_كلينت_قائمة_تاجس_فور_ريساورك": "mypy_boto3_dlm.client.DLMClient.list_tags_for_resource",
    "مكتبة_كلينت_DLM_كلينت_كان_باجينات": "mypy_boto3_dlm.client.DLMClient.can_paginate",
    "مكتبة_كلينت_DLM_كلينت_ونتاج_ريساورك": "mypy_boto3_dlm.client.DLMClient.untag_resource",
    "مكتبة_كلينت_يكسيبتيونس": "mypy_boto3_dlm.client.Exceptions",
    "مكتبة_نوع_ديفس_إنشاء_رول_اوتبوت_نوع_ديف": "mypy_boto3_dlm.type_defs.CreateRuleOutputTypeDef",
    "مكتبة_نوع_ديفس_إنشاء_رول_نوع_ديف": "mypy_boto3_dlm.type_defs.CreateRuleTypeDef",
    "مكتبة_نوع_ديفس_إنشاء_ليفيسيكل_بوليسي_ريسبونس_نوع_ديف": "mypy_boto3_dlm.type_defs.CreateLifecyclePolicyResponseTypeDef",
    "مكتبة_نوع_ديفس_إنشاء_ليفيسيكل_بوليسي_ريكويست_نوع_ديف": "mypy_boto3_dlm.type_defs.CreateLifecyclePolicyRequestTypeDef",
    "مكتبة_نوع_ديفس_احذف_ليفيسيكل_بوليسي_ريكويست_نوع_ديف": "mypy_boto3_dlm.type_defs.DeleteLifecyclePolicyRequestTypeDef",
    "مكتبة_نوع_ديفس_ارتشيف_رول_نوع_ديف": "mypy_boto3_dlm.type_defs.ArchiveRuleTypeDef",
    "مكتبة_نوع_ديفس_ارتشيف_ريتين_رول_نوع_ديف": "mypy_boto3_dlm.type_defs.ArchiveRetainRuleTypeDef",
    "مكتبة_نوع_ديفس_اكتيون_اوتبوت_نوع_ديف": "mypy_boto3_dlm.type_defs.ActionOutputTypeDef",
    "مكتبة_نوع_ديفس_اكتيون_نوع_ديف": "mypy_boto3_dlm.type_defs.ActionTypeDef",
    "مكتبة_نوع_ديفس_انسخ_ينتيرفال_نوع_ديف": "mypy_boto3_dlm.type_defs.CopyIntervalTypeDef",
    "مكتبة_نوع_ديفس_باراميتيرس_اوتبوت_نوع_ديف": "mypy_boto3_dlm.type_defs.ParametersOutputTypeDef",
    "مكتبة_نوع_ديفس_باراميتيرس_نوع_ديف": "mypy_boto3_dlm.type_defs.ParametersTypeDef",
    "مكتبة_نوع_ديفس_بوليسي_ديتيلس_اوتبوت_نوع_ديف": "mypy_boto3_dlm.type_defs.PolicyDetailsOutputTypeDef",
    "مكتبة_نوع_ديفس_بوليسي_ديتيلس_نوع_ديف": "mypy_boto3_dlm.type_defs.PolicyDetailsTypeDef",
    "مكتبة_نوع_ديفس_تاج_ريساورك_ريكويست_نوع_ديف": "mypy_boto3_dlm.type_defs.TagResourceRequestTypeDef",
    "مكتبة_نوع_ديفس_تاج_نوع_ديف": "mypy_boto3_dlm.type_defs.TagTypeDef",
    "مكتبة_نوع_ديفس_جلب_ليفيسيكل_بوليسي_ريسبونس_نوع_ديف": "mypy_boto3_dlm.type_defs.GetLifecyclePolicyResponseTypeDef",
    "مكتبة_نوع_ديفس_جلب_ليفيسيكل_بوليسي_ريكويست_نوع_ديف": "mypy_boto3_dlm.type_defs.GetLifecyclePolicyRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_ليفيسيكل_بوليسيس_ريسبونس_نوع_ديف": "mypy_boto3_dlm.type_defs.GetLifecyclePoliciesResponseTypeDef",
    "مكتبة_نوع_ديفس_جلب_ليفيسيكل_بوليسيس_ريكويست_نوع_ديف": "mypy_boto3_dlm.type_defs.GetLifecyclePoliciesRequestTypeDef",
    "مكتبة_نوع_ديفس_حدّث_ليفيسيكل_بوليسي_ريكويست_نوع_ديف": "mypy_boto3_dlm.type_defs.UpdateLifecyclePolicyRequestTypeDef",
    "مكتبة_نوع_ديفس_ديبريكات_رول_نوع_ديف": "mypy_boto3_dlm.type_defs.DeprecateRuleTypeDef",
    "مكتبة_نوع_ديفس_ريتين_رول_نوع_ديف": "mypy_boto3_dlm.type_defs.RetainRuleTypeDef",
    "مكتبة_نوع_ديفس_ريتينتيون_ارتشيف_تير_نوع_ديف": "mypy_boto3_dlm.type_defs.RetentionArchiveTierTypeDef",
    "مكتبة_نوع_ديفس_ريسبونس_ميتاداتا_نوع_ديف": "mypy_boto3_dlm.type_defs.ResponseMetadataTypeDef",
    "مكتبة_نوع_ديفس_ستشيدول_اوتبوت_نوع_ديف": "mypy_boto3_dlm.type_defs.ScheduleOutputTypeDef",
    "مكتبة_نوع_ديفس_ستشيدول_نوع_ديف": "mypy_boto3_dlm.type_defs.ScheduleTypeDef",
    "مكتبة_نوع_ديفس_سكريبت_اوتبوت_نوع_ديف": "mypy_boto3_dlm.type_defs.ScriptOutputTypeDef",
    "مكتبة_نوع_ديفس_سكريبت_نوع_ديف": "mypy_boto3_dlm.type_defs.ScriptTypeDef",
    "مكتبة_نوع_ديفس_شار_رول_اوتبوت_نوع_ديف": "mypy_boto3_dlm.type_defs.ShareRuleOutputTypeDef",
    "مكتبة_نوع_ديفس_شار_رول_نوع_ديف": "mypy_boto3_dlm.type_defs.ShareRuleTypeDef",
    "مكتبة_نوع_ديفس_فاست_ريستور_رول_اوتبوت_نوع_ديف": "mypy_boto3_dlm.type_defs.FastRestoreRuleOutputTypeDef",
    "مكتبة_نوع_ديفس_فاست_ريستور_رول_نوع_ديف": "mypy_boto3_dlm.type_defs.FastRestoreRuleTypeDef",
    "مكتبة_نوع_ديفس_قائمة_تاجس_فور_ريساورك_ريسبونس_نوع_ديف": "mypy_boto3_dlm.type_defs.ListTagsForResourceResponseTypeDef",
    "مكتبة_نوع_ديفس_قائمة_تاجس_فور_ريساورك_ريكويست_نوع_ديف": "mypy_boto3_dlm.type_defs.ListTagsForResourceRequestTypeDef",
    "مكتبة_نوع_ديفس_كروس_ريجيون_انسخ_اكتيون_نوع_ديف": "mypy_boto3_dlm.type_defs.CrossRegionCopyActionTypeDef",
    "مكتبة_نوع_ديفس_كروس_ريجيون_انسخ_تارجيت_نوع_ديف": "mypy_boto3_dlm.type_defs.CrossRegionCopyTargetTypeDef",
    "مكتبة_نوع_ديفس_كروس_ريجيون_انسخ_ديبريكات_رول_نوع_ديف": "mypy_boto3_dlm.type_defs.CrossRegionCopyDeprecateRuleTypeDef",
    "مكتبة_نوع_ديفس_كروس_ريجيون_انسخ_رول_نوع_ديف": "mypy_boto3_dlm.type_defs.CrossRegionCopyRuleTypeDef",
    "مكتبة_نوع_ديفس_كروس_ريجيون_انسخ_ريتين_رول_نوع_ديف": "mypy_boto3_dlm.type_defs.CrossRegionCopyRetainRuleTypeDef",
    "مكتبة_نوع_ديفس_كروس_ريجيون_انسخ_كونفيجوراتيون_اوتبوت_نوع_ديف": "mypy_boto3_dlm.type_defs.CrossRegionCopyConfigurationOutputTypeDef",
    "مكتبة_نوع_ديفس_كروس_ريجيون_انسخ_كونفيجوراتيون_نوع_ديف": "mypy_boto3_dlm.type_defs.CrossRegionCopyConfigurationTypeDef",
    "مكتبة_نوع_ديفس_ليفيسيكل_بوليسي_سوماري_نوع_ديف": "mypy_boto3_dlm.type_defs.LifecyclePolicySummaryTypeDef",
    "مكتبة_نوع_ديفس_ليفيسيكل_بوليسي_نوع_ديف": "mypy_boto3_dlm.type_defs.LifecyclePolicyTypeDef",
    "مكتبة_نوع_ديفس_ونتاج_ريساورك_ريكويست_نوع_ديف": "mypy_boto3_dlm.type_defs.UntagResourceRequestTypeDef",
    "مكتبة_نوع_ديفس_يفينت_باراميتيرس_اوتبوت_نوع_ديف": "mypy_boto3_dlm.type_defs.EventParametersOutputTypeDef",
    "مكتبة_نوع_ديفس_يفينت_باراميتيرس_نوع_ديف": "mypy_boto3_dlm.type_defs.EventParametersTypeDef",
    "مكتبة_نوع_ديفس_يفينت_ساورك_اوتبوت_نوع_ديف": "mypy_boto3_dlm.type_defs.EventSourceOutputTypeDef",
    "مكتبة_نوع_ديفس_يفينت_ساورك_نوع_ديف": "mypy_boto3_dlm.type_defs.EventSourceTypeDef",
    "مكتبة_نوع_ديفس_يكسكلوسيونس_اوتبوت_نوع_ديف": "mypy_boto3_dlm.type_defs.ExclusionsOutputTypeDef",
    "مكتبة_نوع_ديفس_يكسكلوسيونس_نوع_ديف": "mypy_boto3_dlm.type_defs.ExclusionsTypeDef",
    "مكتبة_نوع_ديفس_ينكريبتيون_كونفيجوراتيون_نوع_ديف": "mypy_boto3_dlm.type_defs.EncryptionConfigurationTypeDef",
}

MYPY_BOTO3_DLM_CONSTS = {
}

IMPORT_MODULES = ['mypy_boto3_dlm', 'mypy_boto3_dlm.client', 'mypy_boto3_dlm.type_defs']
IMPORT_CHECK = r"(?<![\w.])(?:mypy_boto3_dlm)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MYPY_BOTO3_DLM_HELP = [
    "# mypy_boto3_dlm - مكتبة mypy_boto3_dlm للغة APL",
]

_MYPY_BOTO3_DLM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mypy_boto3_dlm_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MYPY_BOTO3_DLM_CONSTS:
        return MYPY_BOTO3_DLM_CONSTS[word]
    if word in MYPY_BOTO3_DLM_FUNCS:
        return MYPY_BOTO3_DLM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MYPY_BOTO3_DLM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MYPY_BOTO3_DLM_TOKEN.sub(_mypy_boto3_dlm_replace, text)
