"""مولّد تلقائياً — مكتبة tag_publish لـ APL.

مكتبة tag_publish للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tag_publish، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TAG_PUBLISH_FUNCS = {
    "تاج_بوبليش_GH": "tag_publish.GH",
    "تاج_بوبليش_بوبليش_بويتري_ينتيربريتير": "tag_publish.publish.poetry_interpreter",
    "تاج_بوبليش_بوبليش_بيب": "tag_publish.publish.pip",
    "تاج_بوبليش_بوبليش_تشيك_تاج_فيرسيون": "tag_publish.publish.check_tag_version",
    "تاج_بوبليش_بوبليش_دوكير": "tag_publish.publish.docker",
    "تاج_بوبليش_بوبليش_ديست_فيرسيونس": "tag_publish.publish.dist_versions",
    "تاج_بوبليش_بوبليش_نود": "tag_publish.publish.node",
    "تاج_بوبليش_بوبليش_هيلم": "tag_publish.publish.helm",
    "تاج_بوبليش_بوبليش_وسيس_بويتري_بويلد": "tag_publish.publish.uses_poetry_build",
    "تاج_بوبليش_بوبليش_ينستال_بويلد_ريكويريس": "tag_publish.publish.install_build_requires",
    "تاج_بوبليش_بوبليشيد_بيلود": "tag_publish.PublishedPayload",
    "تاج_بوبليش_جديد_مين": "tag_publish.new.main",
    "تاج_بوبليش_جلب_إعداد": "tag_publish.get_config",
    "تاج_بوبليش_جلب_سيكوريتي_مد": "tag_publish.get_security_md",
    "تاج_بوبليش_جلب_قيمة": "tag_publish.get_value",
    "تاج_بوبليش_دونلود_ابليكاتيون": "tag_publish.download_application",
    "تاج_بوبليش_ريكوير_ويدك_يدينتيتي": "tag_publish.require_oidc_identity",
    "تاج_بوبليش_ريكوير_يكسترا": "tag_publish.require_extra",
    "تاج_بوبليش_طابق": "tag_publish.match",
    "تاج_بوبليش_فيرسيون_ترانسفورم": "tag_publish.VersionTransform",
    "تاج_بوبليش_كلي_طابق": "tag_publish.cli.match",
    "تاج_بوبليش_كلي_مين": "tag_publish.cli.main",
    "تاج_بوبليش_كومبيل_ري": "tag_publish.compile_re",
    "تاج_بوبليش_كونفيجوراتيون_بيبي": "tag_publish.configuration.Pypi",
    "تاج_بوبليش_كونفيجوراتيون_بيبي_باكاج": "tag_publish.configuration.PypiPackage",
    "تاج_بوبليش_كونفيجوراتيون_ترانسفورميرس": "tag_publish.configuration.Transformers",
    "تاج_بوبليش_كونفيجوراتيون_دوكير": "tag_publish.configuration.Docker",
    "تاج_بوبليش_كونفيجوراتيون_دوكير_ريبوسيتوري": "tag_publish.configuration.DockerRepository",
    "تاج_بوبليش_كونفيجوراتيون_دوكير_يماج": "tag_publish.configuration.DockerImage",
    "تاج_بوبليش_كونفيجوراتيون_ديسباتش_إعداد": "tag_publish.configuration.DispatchConfig",
    "تاج_بوبليش_كونفيجوراتيون_فيرسيون_ترانسفورم": "tag_publish.configuration.VersionTransform",
    "تاج_بوبليش_كونفيجوراتيون_كونفيجوراتيون": "tag_publish.configuration.Configuration",
    "تاج_بوبليش_كونفيجوراتيون_نود": "tag_publish.configuration.Node",
    "تاج_بوبليش_كونفيجوراتيون_نود_باكاج": "tag_publish.configuration.NodePackage",
    "تاج_بوبليش_كونفيجوراتيون_نود_ريبوسيتوري": "tag_publish.configuration.NodeRepository",
    "تاج_بوبليش_كونفيجوراتيون_هيلم": "tag_publish.configuration.Helm",
    "تاج_بوبليش_كونفيجوراتيون_هيلم_باكاج": "tag_publish.configuration.HelmPackage",
    "تاج_بوبليش_كونفيجوراتيون_هيلم_وسي": "tag_publish.configuration.HelmOci",
    "تاج_بوبليش_ليب_ويدك_بيبي_لوجين": "tag_publish.lib.oidc.pypi_login",
    "تاج_بوبليش_ويدك_يدينتيتي_افيلابل": "tag_publish.oidc_identity_available",
}

TAG_PUBLISH_CONSTS = {
    "تاج_بوبليش_كونفيجوراتيون_HELM_OCI_SIGN_افتراضي": "tag_publish.configuration.HELM_OCI_SIGN_DEFAULT",
    "تاج_بوبليش_كونفيجوراتيون_HELM_OCI_ريجيستري_افتراضي": "tag_publish.configuration.HELM_OCI_REGISTRY_DEFAULT",
    "تاج_بوبليش_كونفيجوراتيون_HELM_OCI_ينابليد_افتراضي": "tag_publish.configuration.HELM_OCI_ENABLED_DEFAULT",
    "تاج_بوبليش_كونفيجوراتيون_HELM_باكاج_GROUP_افتراضي": "tag_publish.configuration.HELM_PACKAGE_GROUP_DEFAULT",
    "تاج_بوبليش_كونفيجوراتيون_HELM_باكاج_فولدير_افتراضي": "tag_publish.configuration.HELM_PACKAGE_FOLDER_DEFAULT",
    "تاج_بوبليش_كونفيجوراتيون_NODE_باكاج_GROUP_افتراضي": "tag_publish.configuration.NODE_PACKAGE_GROUP_DEFAULT",
    "تاج_بوبليش_كونفيجوراتيون_NODE_باكاج_فولدير_افتراضي": "tag_publish.configuration.NODE_PACKAGE_FOLDER_DEFAULT",
    "تاج_بوبليش_كونفيجوراتيون_PIP_باكاج_GROUP_افتراضي": "tag_publish.configuration.PIP_PACKAGE_GROUP_DEFAULT",
    "تاج_بوبليش_كونفيجوراتيون_PYPI_اتيستاتيونس_افتراضي": "tag_publish.configuration.PYPI_ATTESTATIONS_DEFAULT",
    "تاج_بوبليش_كونفيجوراتيون_PYPI_باكاج_فولدير_افتراضي": "tag_publish.configuration.PYPI_PACKAGE_FOLDER_DEFAULT",
    "تاج_بوبليش_كونفيجوراتيون_ترانسفورم_FROM_افتراضي": "tag_publish.configuration.TRANSFORM_FROM_DEFAULT",
    "تاج_بوبليش_كونفيجوراتيون_ترانسفورم_TO_افتراضي": "tag_publish.configuration.TRANSFORM_TO_DEFAULT",
    "تاج_بوبليش_كونفيجوراتيون_دوكير_AUTO_LOGIN_افتراضي": "tag_publish.configuration.DOCKER_AUTO_LOGIN_DEFAULT",
    "تاج_بوبليش_كونفيجوراتيون_دوكير_IMAGE_GROUP_افتراضي": "tag_publish.configuration.DOCKER_IMAGE_GROUP_DEFAULT",
    "تاج_بوبليش_كونفيجوراتيون_دوكير_IMAGE_SBOM_افتراضي": "tag_publish.configuration.DOCKER_IMAGE_SBOM_DEFAULT",
    "تاج_بوبليش_كونفيجوراتيون_دوكير_لاتيست_افتراضي": "tag_publish.configuration.DOCKER_LATEST_DEFAULT",
    "تاج_بوبليش_كونفيجوراتيون_ديسباتش_EVENT_TYPE_افتراضي": "tag_publish.configuration.DISPATCH_EVENT_TYPE_DEFAULT",
    "تاج_بوبليش_كونفيجوراتيون_ديسباتش_ريبوسيتوري_افتراضي": "tag_publish.configuration.DISPATCH_REPOSITORY_DEFAULT",
}

IMPORT_MODULES = ['tag_publish', 'tag_publish.cli', 'tag_publish.configuration', 'tag_publish.lib.oidc', 'tag_publish.new', 'tag_publish.publish']
IMPORT_CHECK = r"(?<![\w.])(?:tag_publish)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TAG_PUBLISH_HELP = [
    "# tag_publish - مكتبة tag_publish للغة APL",
]

_TAG_PUBLISH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tag_publish_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TAG_PUBLISH_CONSTS:
        return TAG_PUBLISH_CONSTS[word]
    if word in TAG_PUBLISH_FUNCS:
        return TAG_PUBLISH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TAG_PUBLISH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TAG_PUBLISH_TOKEN.sub(_tag_publish_replace, text)
