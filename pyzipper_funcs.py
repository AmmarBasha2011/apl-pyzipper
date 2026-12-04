"""مولّد تلقائياً — مكتبة pyzipper لـ APL.

مكتبة pyzipper للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyzipper، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYZIPPER_FUNCS = {
    "بيزيبير_زيبفيل_CRC_اضمم_ديكريبتير": "pyzipper.zipfile.CRCZipDecrypter",
    "بيزيبير_زيبفيل_CRC_اضمم_ديكريبتير_حدّث_مفاتيح": "pyzipper.zipfile.CRCZipDecrypter.update_keys",
    "بيزيبير_زيبفيل_CRC_اضمم_ديكريبتير_ديكريبت": "pyzipper.zipfile.CRCZipDecrypter.decrypt",
    "بيزيبير_زيبفيل_CRC_اضمم_ديكريبتير_كرك_32": "pyzipper.zipfile.CRCZipDecrypter.crc32",
    "بيزيبير_زيبفيل_LZMA_ديكومبريسور": "pyzipper.zipfile.LZMADecompressor",
    "بيزيبير_زيبفيل_LZMA_ديكومبريسور_ديكومبريس": "pyzipper.zipfile.LZMADecompressor.decompress",
    "بيزيبير_زيبفيل_LZMA_كومبريسور": "pyzipper.zipfile.LZMACompressor",
    "بيزيبير_زيبفيل_LZMA_كومبريسور_فلوش": "pyzipper.zipfile.LZMACompressor.flush",
    "بيزيبير_زيبفيل_LZMA_كومبريسور_كومبريس": "pyzipper.zipfile.LZMACompressor.compress",
    "بيزيبير_زيبفيل_أساس_اضمم_ديكريبتير": "pyzipper.zipfile.BaseZipDecrypter",
    "بيزيبير_زيبفيل_أساس_اضمم_ديكريبتير_ديكريبت": "pyzipper.zipfile.BaseZipDecrypter.decrypt",
    "بيزيبير_زيبفيل_اضمم_معلومات": "pyzipper.zipfile.ZipInfo",
    "بيزيبير_زيبفيل_اضمم_معلومات_اضمم_64_سينترال_هيدير": "pyzipper.zipfile.ZipInfo.zip64_central_header",
    "بيزيبير_زيبفيل_اضمم_معلومات_اضمم_64_لوكال_هيدير": "pyzipper.zipfile.ZipInfo.zip64_local_header",
    "بيزيبير_زيبفيل_اضمم_معلومات_جلب_دوستيم": "pyzipper.zipfile.ZipInfo.get_dostime",
    "بيزيبير_زيبفيل_اضمم_معلومات_جلب_دوسدات": "pyzipper.zipfile.ZipInfo.get_dosdate",
    "بيزيبير_زيبفيل_اضمم_معلومات_جلب_يكسترا_ديكوديرس": "pyzipper.zipfile.ZipInfo.get_extra_decoders",
    "بيزيبير_زيبفيل_اضمم_معلومات_داتاديسكريبتير": "pyzipper.zipfile.ZipInfo.datadescripter",
    "بيزيبير_زيبفيل_اضمم_معلومات_ديكود_يكسترا_اضمم_64": "pyzipper.zipfile.ZipInfo.decode_extra_zip64",
    "بيزيبير_زيبفيل_اضمم_معلومات_سينترال_ديريكتوري": "pyzipper.zipfile.ZipInfo.central_directory",
    "بيزيبير_زيبفيل_اضمم_معلومات_فروم_ملف": "pyzipper.zipfile.ZipInfo.from_file",
    "بيزيبير_زيبفيل_اضمم_معلومات_ملف_هيدير": "pyzipper.zipfile.ZipInfo.FileHeader",
    "بيزيبير_زيبفيل_اضمم_معلومات_هل_دير": "pyzipper.zipfile.ZipInfo.is_dir",
    "بيزيبير_زيبفيل_اضمم_معلومات_ينكود_داتاديسكريبتير": "pyzipper.zipfile.ZipInfo.encode_datadescripter",
    "بيزيبير_زيبفيل_اضمم_معلومات_ينكود_سينترال_ديريكتوري": "pyzipper.zipfile.ZipInfo.encode_central_directory",
    "بيزيبير_زيبفيل_اضمم_معلومات_ينكود_لوكال_هيدير": "pyzipper.zipfile.ZipInfo.encode_local_header",
    "بيزيبير_زيبفيل_اضمم_ملف": "pyzipper.zipfile.ZipFile",
    "بيزيبير_زيبفيل_اضمم_ملف_أغلق": "pyzipper.zipfile.ZipFile.close",
    "بيزيبير_زيبفيل_اضمم_ملف_افتح": "pyzipper.zipfile.ZipFile.open",
    "بيزيبير_زيبفيل_اضمم_ملف_اقرأ": "pyzipper.zipfile.ZipFile.read",
    "بيزيبير_زيبفيل_اضمم_ملف_اكتب": "pyzipper.zipfile.ZipFile.write",
    "بيزيبير_زيبفيل_اضمم_ملف_برينتدير": "pyzipper.zipfile.ZipFile.printdir",
    "بيزيبير_زيبفيل_اضمم_ملف_تيستزيب": "pyzipper.zipfile.ZipFile.testzip",
    "بيزيبير_زيبفيل_اضمم_ملف_جلب_ينكريبتير": "pyzipper.zipfile.ZipFile.get_encrypter",
    "بيزيبير_زيبفيل_اضمم_ملف_جيتينفو": "pyzipper.zipfile.ZipFile.getinfo",
    "بيزيبير_زيبفيل_اضمم_ملف_سيتباسورد": "pyzipper.zipfile.ZipFile.setpassword",
    "بيزيبير_زيبفيل_اضمم_ملف_سيتينكريبتيون": "pyzipper.zipfile.ZipFile.setencryption",
    "بيزيبير_زيبفيل_اضمم_ملف_ناميليست": "pyzipper.zipfile.ZipFile.namelist",
    "بيزيبير_زيبفيل_اضمم_ملف_وريتيستر": "pyzipper.zipfile.ZipFile.writestr",
    "بيزيبير_زيبفيل_اضمم_ملف_يكستراكت": "pyzipper.zipfile.ZipFile.extract",
    "بيزيبير_زيبفيل_اضمم_ملف_يكستراكتال": "pyzipper.zipfile.ZipFile.extractall",
    "بيزيبير_زيبفيل_اضمم_ملف_ينفوليست": "pyzipper.zipfile.ZipFile.infolist",
    "بيزيبير_زيبفيل_اضمم_يكست_ملف": "pyzipper.zipfile.ZipExtFile",
    "بيزيبير_زيبفيل_اضمم_يكست_ملف_أغلق": "pyzipper.zipfile.ZipExtFile.close",
    "بيزيبير_زيبفيل_اضمم_يكست_ملف_ابحث": "pyzipper.zipfile.ZipExtFile.seek",
    "بيزيبير_زيبفيل_اضمم_يكست_ملف_اطّلع": "pyzipper.zipfile.ZipExtFile.peek",
    "بيزيبير_زيبفيل_اضمم_يكست_ملف_اقرأ": "pyzipper.zipfile.ZipExtFile.read",
    "بيزيبير_زيبفيل_اضمم_يكست_ملف_اقرأ_1": "pyzipper.zipfile.ZipExtFile.read1",
    "بيزيبير_زيبفيل_اضمم_يكست_ملف_اقرأ_ينيت": "pyzipper.zipfile.ZipExtFile.read_init",
    "بيزيبير_زيبفيل_اضمم_يكست_ملف_بروسيس_لوكال_هيدير": "pyzipper.zipfile.ZipExtFile.process_local_header",
    "بيزيبير_زيبفيل_اضمم_يكست_ملف_تشيك_كرك": "pyzipper.zipfile.ZipExtFile.check_crc",
    "بيزيبير_زيبفيل_اضمم_يكست_ملف_تشيك_ينتيجريتي": "pyzipper.zipfile.ZipExtFile.check_integrity",
    "بيزيبير_زيبفيل_اضمم_يكست_ملف_تيل": "pyzipper.zipfile.ZipExtFile.tell",
    "بيزيبير_زيبفيل_اضمم_يكست_ملف_جلب_ديكريبتير": "pyzipper.zipfile.ZipExtFile.get_decrypter",
    "بيزيبير_زيبفيل_اضمم_يكست_ملف_جلب_ديكريبتير_كوارجس": "pyzipper.zipfile.ZipExtFile.get_decrypter_kwargs",
    "بيزيبير_زيبفيل_اضمم_يكست_ملف_جلب_ديكومبريسور": "pyzipper.zipfile.ZipExtFile.get_decompressor",
    "بيزيبير_زيبفيل_اضمم_يكست_ملف_ريدابل": "pyzipper.zipfile.ZipExtFile.readable",
    "بيزيبير_زيبفيل_اضمم_يكست_ملف_ريدلين": "pyzipper.zipfile.ZipExtFile.readline",
    "بيزيبير_زيبفيل_اضمم_يكست_ملف_ريس_فور_ونسوبورتيد_أعلام": "pyzipper.zipfile.ZipExtFile.raise_for_unsupported_flags",
    "بيزيبير_زيبفيل_اضمم_يكست_ملف_سيتوب_ديكريبتير": "pyzipper.zipfile.ZipExtFile.setup_decrypter",
    "بيزيبير_زيبفيل_اضمم_يكست_ملف_سيتوب_كركزيبديكريبتير": "pyzipper.zipfile.ZipExtFile.setup_crczipdecrypter",
    "بيزيبير_زيبفيل_اضمم_يكست_ملف_سيكابل": "pyzipper.zipfile.ZipExtFile.seekable",
    "بيزيبير_زيبفيل_ايس_AES_اضمم_ديكريبتير": "pyzipper.zipfile_aes.AESZipDecrypter",
    "بيزيبير_زيبفيل_ايس_AES_اضمم_ديكريبتير_تشيك_هماك": "pyzipper.zipfile_aes.AESZipDecrypter.check_hmac",
    "بيزيبير_زيبفيل_ايس_AES_اضمم_ديكريبتير_ديكريبت": "pyzipper.zipfile_aes.AESZipDecrypter.decrypt",
    "بيزيبير_زيبفيل_ايس_AES_اضمم_ديكريبتير_ينكريبتيون_هيدير_طول": "pyzipper.zipfile_aes.AESZipDecrypter.encryption_header_length",
    "بيزيبير_زيبفيل_ايس_AES_اضمم_معلومات": "pyzipper.zipfile_aes.AESZipInfo",
    "بيزيبير_زيبفيل_ايس_AES_اضمم_معلومات_جلب_يكسترا_ديكوديرس": "pyzipper.zipfile_aes.AESZipInfo.get_extra_decoders",
    "بيزيبير_زيبفيل_ايس_AES_اضمم_معلومات_ديكود_يكسترا_وز_ايس": "pyzipper.zipfile_aes.AESZipInfo.decode_extra_wz_aes",
    "بيزيبير_زيبفيل_ايس_AES_اضمم_معلومات_ينكود_داتاديسكريبتير": "pyzipper.zipfile_aes.AESZipInfo.encode_datadescripter",
    "بيزيبير_زيبفيل_ايس_AES_اضمم_معلومات_ينكود_سينترال_ديريكتوري": "pyzipper.zipfile_aes.AESZipInfo.encode_central_directory",
    "بيزيبير_زيبفيل_ايس_AES_اضمم_معلومات_ينكود_لوكال_هيدير": "pyzipper.zipfile_aes.AESZipInfo.encode_local_header",
    "بيزيبير_زيبفيل_ايس_AES_اضمم_معلومات_ينكود_يكسترا": "pyzipper.zipfile_aes.AESZipInfo.encode_extra",
    "بيزيبير_زيبفيل_ايس_AES_اضمم_ملف": "pyzipper.zipfile_aes.AESZipFile",
    "بيزيبير_زيبفيل_ايس_AES_اضمم_ملف_جلب_ينكريبتير": "pyzipper.zipfile_aes.AESZipFile.get_encrypter",
    "بيزيبير_زيبفيل_ايس_AES_اضمم_يكست_ملف": "pyzipper.zipfile_aes.AESZipExtFile",
    "بيزيبير_زيبفيل_ايس_AES_اضمم_يكست_ملف_تشيك_وز_ايس": "pyzipper.zipfile_aes.AESZipExtFile.check_wz_aes",
    "بيزيبير_زيبفيل_ايس_AES_اضمم_يكست_ملف_تشيك_ينتيجريتي": "pyzipper.zipfile_aes.AESZipExtFile.check_integrity",
    "بيزيبير_زيبفيل_ايس_AES_اضمم_يكست_ملف_سيتوب_ايسزيبديكريبتير": "pyzipper.zipfile_aes.AESZipExtFile.setup_aeszipdecrypter",
    "بيزيبير_زيبفيل_ايس_AES_اضمم_يكست_ملف_سيتوب_ديكريبتير": "pyzipper.zipfile_aes.AESZipExtFile.setup_decrypter",
    "بيزيبير_زيبفيل_ايس_AES_اضمم_ينكريبتير": "pyzipper.zipfile_aes.AESZipEncrypter",
    "بيزيبير_زيبفيل_ايس_AES_اضمم_ينكريبتير_حدّث_زيبينفو": "pyzipper.zipfile_aes.AESZipEncrypter.update_zipinfo",
    "بيزيبير_زيبفيل_ايس_AES_اضمم_ينكريبتير_فلوش": "pyzipper.zipfile_aes.AESZipEncrypter.flush",
    "بيزيبير_زيبفيل_ايس_AES_اضمم_ينكريبتير_فيناليز_زيبينفو": "pyzipper.zipfile_aes.AESZipEncrypter.finalize_zipinfo",
    "بيزيبير_زيبفيل_ايس_AES_اضمم_ينكريبتير_كومبوت_ايس_فيرسيون": "pyzipper.zipfile_aes.AESZipEncrypter.compute_aes_version",
    "بيزيبير_زيبفيل_ايس_AES_اضمم_ينكريبتير_ينكريبت": "pyzipper.zipfile_aes.AESZipEncrypter.encrypt",
    "بيزيبير_زيبفيل_ايس_AES_اضمم_ينكريبتير_ينكريبتيون_هيدير": "pyzipper.zipfile_aes.AESZipEncrypter.encryption_header",
    "بيزيبير_زيبفيل_ايس_أساس_اضمم_ينكريبتير": "pyzipper.zipfile_aes.BaseZipEncrypter",
    "بيزيبير_زيبفيل_ايس_أساس_اضمم_ينكريبتير_حدّث_زيبينفو": "pyzipper.zipfile_aes.BaseZipEncrypter.update_zipinfo",
    "بيزيبير_زيبفيل_ايس_أساس_اضمم_ينكريبتير_فلوش": "pyzipper.zipfile_aes.BaseZipEncrypter.flush",
    "بيزيبير_زيبفيل_ايس_أساس_اضمم_ينكريبتير_فيناليز_زيبينفو": "pyzipper.zipfile_aes.BaseZipEncrypter.finalize_zipinfo",
    "بيزيبير_زيبفيل_ايس_أساس_اضمم_ينكريبتير_ينكريبت": "pyzipper.zipfile_aes.BaseZipEncrypter.encrypt",
    "بيزيبير_زيبفيل_ايس_أساس_اضمم_ينكريبتير_ينكريبتيون_هيدير": "pyzipper.zipfile_aes.BaseZipEncrypter.encryption_header",
    "بيزيبير_زيبفيل_باد_اضمم_ملف": "pyzipper.zipfile.BadZipFile",
    "بيزيبير_زيبفيل_بي_اضمم_ملف": "pyzipper.zipfile.PyZipFile",
    "بيزيبير_زيبفيل_بي_اضمم_ملف_وريتيبي": "pyzipper.zipfile.PyZipFile.writepy",
    "بيزيبير_زيبفيل_لارج_اضمم_ملف": "pyzipper.zipfile.LargeZipFile",
    "بيزيبير_زيبفيل_مين": "pyzipper.zipfile.main",
    "بيزيبير_زيبفيل_هل_زيبفيل": "pyzipper.zipfile.is_zipfile",
}

PYZIPPER_CONSTS = {
    "بيزيبير_WZ_AES": "pyzipper.WZ_AES",
    "بيزيبير_ZIP_BZIP2": "pyzipper.ZIP_BZIP2",
    "بيزيبير_ZIP_LZMA": "pyzipper.ZIP_LZMA",
    "بيزيبير_ZIP_ديفلاتيد": "pyzipper.ZIP_DEFLATED",
    "بيزيبير_ZIP_ستوريد": "pyzipper.ZIP_STORED",
    "بيزيبير_زيبفيل_BZIP2_فيرسيون": "pyzipper.zipfile.BZIP2_VERSION",
    "بيزيبير_زيبفيل_EXTRA_ZIP64": "pyzipper.zipfile.EXTRA_ZIP64",
    "بيزيبير_زيبفيل_LZMA_فيرسيون": "pyzipper.zipfile.LZMA_VERSION",
    "بيزيبير_زيبفيل_LZMA_كومبريسور_LZMA_SDK_MAJOR_فيرسيون": "pyzipper.zipfile.LZMACompressor.LZMA_SDK_MAJOR_VERSION",
    "بيزيبير_زيبفيل_LZMA_كومبريسور_LZMA_SDK_MINOR_فيرسيون": "pyzipper.zipfile.LZMACompressor.LZMA_SDK_MINOR_VERSION",
    "بيزيبير_زيبفيل_MAX_يكستراكت_فيرسيون": "pyzipper.zipfile.MAX_EXTRACT_VERSION",
    "بيزيبير_زيبفيل_ZIP64_LIMIT": "pyzipper.zipfile.ZIP64_LIMIT",
    "بيزيبير_زيبفيل_ZIP64_فيرسيون": "pyzipper.zipfile.ZIP64_VERSION",
    "بيزيبير_زيبفيل_ZIP_BZIP2": "pyzipper.zipfile.ZIP_BZIP2",
    "بيزيبير_زيبفيل_ZIP_LZMA": "pyzipper.zipfile.ZIP_LZMA",
    "بيزيبير_زيبفيل_ZIP_MAX_كومينت": "pyzipper.zipfile.ZIP_MAX_COMMENT",
    "بيزيبير_زيبفيل_ZIP_ديفلاتيد": "pyzipper.zipfile.ZIP_DEFLATED",
    "بيزيبير_زيبفيل_ZIP_ستوريد": "pyzipper.zipfile.ZIP_STORED",
    "بيزيبير_زيبفيل_ZIP_فيليكاونت_LIMIT": "pyzipper.zipfile.ZIP_FILECOUNT_LIMIT",
    "بيزيبير_زيبفيل_اضمم_يكست_ملف_MAX_N": "pyzipper.zipfile.ZipExtFile.MAX_N",
    "بيزيبير_زيبفيل_اضمم_يكست_ملف_MAX_SEEK_READ": "pyzipper.zipfile.ZipExtFile.MAX_SEEK_READ",
    "بيزيبير_زيبفيل_اضمم_يكست_ملف_MIN_READ_SIZE": "pyzipper.zipfile.ZipExtFile.MIN_READ_SIZE",
    "بيزيبير_زيبفيل_افتراضي_فيرسيون": "pyzipper.zipfile.DEFAULT_VERSION",
    "بيزيبير_زيبفيل_ايس_EXTRA_WZ_AES": "pyzipper.zipfile_aes.EXTRA_WZ_AES",
    "بيزيبير_زيبفيل_ايس_WZ_AES": "pyzipper.zipfile_aes.WZ_AES",
    "بيزيبير_زيبفيل_ايس_WZ_AES_V1": "pyzipper.zipfile_aes.WZ_AES_V1",
    "بيزيبير_زيبفيل_ايس_WZ_AES_V2": "pyzipper.zipfile_aes.WZ_AES_V2",
    "بيزيبير_زيبفيل_ايس_WZ_AES_فيندور_ID": "pyzipper.zipfile_aes.WZ_AES_VENDOR_ID",
    "بيزيبير_زيبفيل_ايس_WZ_AES_كومبريس_TYPE": "pyzipper.zipfile_aes.WZ_AES_COMPRESS_TYPE",
    "بيزيبير_زيبفيل_ايس_ZIP_BZIP2": "pyzipper.zipfile_aes.ZIP_BZIP2",
    "بيزيبير_زيبفيل_ايس_ZIP_LZMA": "pyzipper.zipfile_aes.ZIP_LZMA",
}

IMPORT_MODULES = ['pyzipper', 'pyzipper.zipfile', 'pyzipper.zipfile_aes']
IMPORT_CHECK = r"(?<![\w.])(?:pyzipper)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYZIPPER_HELP = [
    "# pyzipper - مكتبة pyzipper للغة APL",
]

_PYZIPPER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyzipper_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYZIPPER_CONSTS:
        return PYZIPPER_CONSTS[word]
    if word in PYZIPPER_FUNCS:
        return PYZIPPER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYZIPPER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYZIPPER_TOKEN.sub(_pyzipper_replace, text)
