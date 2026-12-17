"""مولّد تلقائياً — مكتبة erpbrasil_transmissao لـ APL.

مكتبة erpbrasil_transmissao للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية erpbrasil، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ERPBRASIL_TRANSMISSAO_FUNCS = {
    "يربراسيل_اسيناتورا_اسيناتورا_XML_سيجنير_ويث_SHA_1": "erpbrasil.assinatura.assinatura.XMLSignerWithSHA1",
    "يربراسيل_اسيناتورا_اسيناتورا_XML_سيجنير_ويث_SHA_1_تشيك_ديبريكاتيد_ميثودس": "erpbrasil.assinatura.assinatura.XMLSignerWithSHA1.check_deprecated_methods",
    "يربراسيل_اسيناتورا_اسيناتورا_اسيناتورا": "erpbrasil.assinatura.assinatura.Assinatura",
    "يربراسيل_اسيناتورا_اسيناتورا_اسيناتورا_اسينا_بدف": "erpbrasil.assinatura.assinatura.Assinatura.assina_pdf",
    "يربراسيل_اسيناتورا_اسيناتورا_اسيناتورا_اسينا_كسمل": "erpbrasil.assinatura.assinatura.Assinatura.assina_xml",
    "يربراسيل_اسيناتورا_اسيناتورا_اسيناتورا_اسينا_كسمل_2": "erpbrasil.assinatura.assinatura.Assinatura.assina_xml2",
    "يربراسيل_اسيناتورا_اسيناتورا_اسيناتورا_اسينا_نص": "erpbrasil.assinatura.assinatura.Assinatura.assina_string",
    "يربراسيل_اسيناتورا_اسيناتورا_اسيناتورا_اسينا_نفس": "erpbrasil.assinatura.assinatura.Assinatura.assina_nfse",
    "يربراسيل_اسيناتورا_اسيناتورا_اسيناتورا_ديجيست": "erpbrasil.assinatura.assinatura.Assinatura.digest",
    "يربراسيل_اسيناتورا_اسيناتورا_اسيناتورا_سيجن_بكس_1_ف_15_شا_1": "erpbrasil.assinatura.assinatura.Assinatura.sign_pkcs1v15_sha1",
    "يربراسيل_اسيناتورا_اسيناتورا_اسيناتورا_فيريفيكار_اسيناتورا_نص": "erpbrasil.assinatura.assinatura.Assinatura.verificar_assinatura_string",
    "يربراسيل_اسيناتورا_سيرتيفيكادو_اركويفو_سيرتيفيكادو": "erpbrasil.assinatura.certificado.ArquivoCertificado",
    "يربراسيل_اسيناتورا_سيرتيفيكادو_ساف_سيرت_مفتاح": "erpbrasil.assinatura.certificado.save_cert_key",
    "يربراسيل_اسيناتورا_سيرتيفيكادو_سيرتيفيكادو": "erpbrasil.assinatura.certificado.Certificado",
    "يربراسيل_اسيناتورا_سيرتيفيكادو_سيرتيفيكادو_سيرت_تشاف": "erpbrasil.assinatura.certificado.Certificado.cert_chave",
    "يربراسيل_اسيناتورا_كلي_مين": "erpbrasil.assinatura.cli.main",
    "يربراسيل_اسيناتورا_ميسك_إنشاء_فاك_سيرتيفيكات_ملف": "erpbrasil.assinatura.misc.create_fake_certificate_file",
    "يربراسيل_اسيناتورا_يكسيكويس_سيرتيفيكادو_سينها_ينفاليدا": "erpbrasil.assinatura.excecoes.CertificadoSenhaInvalida",
    "يربراسيل_اسيناتورا_يكسيكويس_سيرتيفيكادو_يكسبيرادو": "erpbrasil.assinatura.excecoes.CertificadoExpirado",
    "يربراسيل_اسيناتورا_يكسيكويس_يرو_دي_ليتورا_دي_اركويفو": "erpbrasil.assinatura.excecoes.ErroDeLeituraDeArquivo",
    "يربراسيل_ترانسميساو_ترانسميساو_ترانسميساو": "erpbrasil.transmissao.transmissao.Transmissao",
    "يربراسيل_ترانسميساو_ترانسميساو_ترانسميساو_HTTP": "erpbrasil.transmissao.transmissao.TransmissaoHTTP",
    "يربراسيل_ترانسميساو_ترانسميساو_ترانسميساو_HTTP_كلينت": "erpbrasil.transmissao.transmissao.TransmissaoHTTP.cliente",
    "يربراسيل_ترانسميساو_ترانسميساو_ترانسميساو_HTTP_ينفيار": "erpbrasil.transmissao.transmissao.TransmissaoHTTP.enviar",
    "يربراسيل_ترانسميساو_ترانسميساو_ترانسميساو_SOAP": "erpbrasil.transmissao.transmissao.TransmissaoSOAP",
    "يربراسيل_ترانسميساو_ترانسميساو_ترانسميساو_SOAP_جلب_ذاكرة_مؤقتة": "erpbrasil.transmissao.transmissao.TransmissaoSOAP.get_cache",
    "يربراسيل_ترانسميساو_ترانسميساو_ترانسميساو_SOAP_ديساتيفار_افيسوس": "erpbrasil.transmissao.transmissao.TransmissaoSOAP.desativar_avisos",
    "يربراسيل_ترانسميساو_ترانسميساو_ترانسميساو_SOAP_ضبط_هيدير": "erpbrasil.transmissao.transmissao.TransmissaoSOAP.set_header",
    "يربراسيل_ترانسميساو_ترانسميساو_ترانسميساو_SOAP_كلينت": "erpbrasil.transmissao.transmissao.TransmissaoSOAP.cliente",
    "يربراسيل_ترانسميساو_ترانسميساو_ترانسميساو_SOAP_ينتيربريتار_مينساجيم": "erpbrasil.transmissao.transmissao.TransmissaoSOAP.interpretar_mensagem",
    "يربراسيل_ترانسميساو_ترانسميساو_ترانسميساو_SOAP_ينفيار": "erpbrasil.transmissao.transmissao.TransmissaoSOAP.enviar",
    "يربراسيل_ترانسميساو_ترانسميساو_ترانسميساو_كلينت": "erpbrasil.transmissao.transmissao.Transmissao.cliente",
    "يربراسيل_ترانسميساو_ترانسميساو_ترانسميساو_ينفيار": "erpbrasil.transmissao.transmissao.Transmissao.enviar",
    "يربراسيل_ترانسميساو_كلي_مين": "erpbrasil.transmissao.cli.main",
    "يربراسيل_مونكي_باتش_زيب_مونكي_باتش_ابلي_زيب_مونكي_باتشيس": "erpbrasil.monkey_patch.zeep_monkey_patch.apply_zeep_monkey_patches",
    "يربراسيل_مونكي_باتش_زيب_مونكي_باتش_كوستوم_ريندير": "erpbrasil.monkey_patch.zeep_monkey_patch.custom_render",
}

ERPBRASIL_TRANSMISSAO_CONSTS = {
}

IMPORT_MODULES = ['erpbrasil', 'erpbrasil.assinatura.assinatura', 'erpbrasil.assinatura.certificado', 'erpbrasil.assinatura.cli', 'erpbrasil.assinatura.excecoes', 'erpbrasil.assinatura.misc', 'erpbrasil.monkey_patch.zeep_monkey_patch', 'erpbrasil.transmissao.cli', 'erpbrasil.transmissao.transmissao']
IMPORT_CHECK = r"(?<![\w.])(?:erpbrasil)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ERPBRASIL_TRANSMISSAO_HELP = [
    "# erpbrasil_transmissao - مكتبة erpbrasil_transmissao للغة APL",
]

_ERPBRASIL_TRANSMISSAO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _erpbrasil_transmissao_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ERPBRASIL_TRANSMISSAO_CONSTS:
        return ERPBRASIL_TRANSMISSAO_CONSTS[word]
    if word in ERPBRASIL_TRANSMISSAO_FUNCS:
        return ERPBRASIL_TRANSMISSAO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ERPBRASIL_TRANSMISSAO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ERPBRASIL_TRANSMISSAO_TOKEN.sub(_erpbrasil_transmissao_replace, text)
