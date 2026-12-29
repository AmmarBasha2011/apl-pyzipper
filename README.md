Last updated: 2026-12-04

# مكتبة pyzipper للغة APL

مكتبة pyzipper للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyzipper`.

## التثبيت

```
عمار مكتبة تحميل pyzipper
```

أو من داخل مشروعك:

```apl
استورد pyzipper
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyzipper`، فلازم تكون متسطبة:

```
pip install pyzipper
```

## الكلمات اللي بتضيفها

**130 عنصراً عربياً** (الدوال: 99، الثوابت: 31).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيزيبير_زيبفيل_CRC_اضمم_ديكريبتير` | `pyzipper.zipfile.CRCZipDecrypter` | دالة |
| `بيزيبير_زيبفيل_CRC_اضمم_ديكريبتير_حدّث_مفاتيح` | `pyzipper.zipfile.CRCZipDecrypter.update_keys` | دالة |
| `بيزيبير_زيبفيل_CRC_اضمم_ديكريبتير_ديكريبت` | `pyzipper.zipfile.CRCZipDecrypter.decrypt` | دالة |
| `بيزيبير_زيبفيل_CRC_اضمم_ديكريبتير_كرك_32` | `pyzipper.zipfile.CRCZipDecrypter.crc32` | دالة |
| `بيزيبير_زيبفيل_LZMA_ديكومبريسور` | `pyzipper.zipfile.LZMADecompressor` | دالة |
| `بيزيبير_زيبفيل_LZMA_ديكومبريسور_ديكومبريس` | `pyzipper.zipfile.LZMADecompressor.decompress` | دالة |
| `بيزيبير_زيبفيل_LZMA_كومبريسور` | `pyzipper.zipfile.LZMACompressor` | دالة |
| `بيزيبير_زيبفيل_LZMA_كومبريسور_فلوش` | `pyzipper.zipfile.LZMACompressor.flush` | دالة |
| `بيزيبير_زيبفيل_LZMA_كومبريسور_كومبريس` | `pyzipper.zipfile.LZMACompressor.compress` | دالة |
| `بيزيبير_زيبفيل_أساس_اضمم_ديكريبتير` | `pyzipper.zipfile.BaseZipDecrypter` | دالة |
| `بيزيبير_زيبفيل_أساس_اضمم_ديكريبتير_ديكريبت` | `pyzipper.zipfile.BaseZipDecrypter.decrypt` | دالة |
| `بيزيبير_زيبفيل_اضمم_معلومات` | `pyzipper.zipfile.ZipInfo` | دالة |
| `بيزيبير_زيبفيل_اضمم_معلومات_اضمم_64_سينترال_هيدير` | `pyzipper.zipfile.ZipInfo.zip64_central_header` | دالة |
| `بيزيبير_زيبفيل_اضمم_معلومات_اضمم_64_لوكال_هيدير` | `pyzipper.zipfile.ZipInfo.zip64_local_header` | دالة |
| `بيزيبير_زيبفيل_اضمم_معلومات_جلب_دوستيم` | `pyzipper.zipfile.ZipInfo.get_dostime` | دالة |
| `بيزيبير_زيبفيل_اضمم_معلومات_جلب_دوسدات` | `pyzipper.zipfile.ZipInfo.get_dosdate` | دالة |
| `بيزيبير_زيبفيل_اضمم_معلومات_جلب_يكسترا_ديكوديرس` | `pyzipper.zipfile.ZipInfo.get_extra_decoders` | دالة |
| `بيزيبير_زيبفيل_اضمم_معلومات_داتاديسكريبتير` | `pyzipper.zipfile.ZipInfo.datadescripter` | دالة |
| `بيزيبير_زيبفيل_اضمم_معلومات_ديكود_يكسترا_اضمم_64` | `pyzipper.zipfile.ZipInfo.decode_extra_zip64` | دالة |
| `بيزيبير_زيبفيل_اضمم_معلومات_سينترال_ديريكتوري` | `pyzipper.zipfile.ZipInfo.central_directory` | دالة |
| `بيزيبير_زيبفيل_اضمم_معلومات_فروم_ملف` | `pyzipper.zipfile.ZipInfo.from_file` | دالة |
| `بيزيبير_زيبفيل_اضمم_معلومات_ملف_هيدير` | `pyzipper.zipfile.ZipInfo.FileHeader` | دالة |
| `بيزيبير_زيبفيل_اضمم_معلومات_هل_دير` | `pyzipper.zipfile.ZipInfo.is_dir` | دالة |
| `بيزيبير_زيبفيل_اضمم_معلومات_ينكود_داتاديسكريبتير` | `pyzipper.zipfile.ZipInfo.encode_datadescripter` | دالة |
| `بيزيبير_زيبفيل_اضمم_معلومات_ينكود_سينترال_ديريكتوري` | `pyzipper.zipfile.ZipInfo.encode_central_directory` | دالة |
| `بيزيبير_زيبفيل_اضمم_معلومات_ينكود_لوكال_هيدير` | `pyzipper.zipfile.ZipInfo.encode_local_header` | دالة |
| `بيزيبير_زيبفيل_اضمم_ملف` | `pyzipper.zipfile.ZipFile` | دالة |
| `بيزيبير_زيبفيل_اضمم_ملف_أغلق` | `pyzipper.zipfile.ZipFile.close` | دالة |
| `بيزيبير_زيبفيل_اضمم_ملف_افتح` | `pyzipper.zipfile.ZipFile.open` | دالة |
| `بيزيبير_زيبفيل_اضمم_ملف_اقرأ` | `pyzipper.zipfile.ZipFile.read` | دالة |
| `بيزيبير_زيبفيل_اضمم_ملف_اكتب` | `pyzipper.zipfile.ZipFile.write` | دالة |
| `بيزيبير_زيبفيل_اضمم_ملف_برينتدير` | `pyzipper.zipfile.ZipFile.printdir` | دالة |
| `بيزيبير_زيبفيل_اضمم_ملف_تيستزيب` | `pyzipper.zipfile.ZipFile.testzip` | دالة |
| `بيزيبير_زيبفيل_اضمم_ملف_جلب_ينكريبتير` | `pyzipper.zipfile.ZipFile.get_encrypter` | دالة |
| `بيزيبير_زيبفيل_اضمم_ملف_جيتينفو` | `pyzipper.zipfile.ZipFile.getinfo` | دالة |
| `بيزيبير_زيبفيل_اضمم_ملف_سيتباسورد` | `pyzipper.zipfile.ZipFile.setpassword` | دالة |
| `بيزيبير_زيبفيل_اضمم_ملف_سيتينكريبتيون` | `pyzipper.zipfile.ZipFile.setencryption` | دالة |
| `بيزيبير_زيبفيل_اضمم_ملف_ناميليست` | `pyzipper.zipfile.ZipFile.namelist` | دالة |
| `بيزيبير_زيبفيل_اضمم_ملف_وريتيستر` | `pyzipper.zipfile.ZipFile.writestr` | دالة |
| `بيزيبير_زيبفيل_اضمم_ملف_يكستراكت` | `pyzipper.zipfile.ZipFile.extract` | دالة |
| `بيزيبير_زيبفيل_اضمم_ملف_يكستراكتال` | `pyzipper.zipfile.ZipFile.extractall` | دالة |
| `بيزيبير_زيبفيل_اضمم_ملف_ينفوليست` | `pyzipper.zipfile.ZipFile.infolist` | دالة |
| `بيزيبير_زيبفيل_اضمم_يكست_ملف` | `pyzipper.zipfile.ZipExtFile` | دالة |
| `بيزيبير_زيبفيل_اضمم_يكست_ملف_أغلق` | `pyzipper.zipfile.ZipExtFile.close` | دالة |
| `بيزيبير_زيبفيل_اضمم_يكست_ملف_ابحث` | `pyzipper.zipfile.ZipExtFile.seek` | دالة |
| `بيزيبير_زيبفيل_اضمم_يكست_ملف_اطّلع` | `pyzipper.zipfile.ZipExtFile.peek` | دالة |
| `بيزيبير_زيبفيل_اضمم_يكست_ملف_اقرأ` | `pyzipper.zipfile.ZipExtFile.read` | دالة |
| `بيزيبير_زيبفيل_اضمم_يكست_ملف_اقرأ_1` | `pyzipper.zipfile.ZipExtFile.read1` | دالة |
| `بيزيبير_زيبفيل_اضمم_يكست_ملف_اقرأ_ينيت` | `pyzipper.zipfile.ZipExtFile.read_init` | دالة |
| `بيزيبير_زيبفيل_اضمم_يكست_ملف_بروسيس_لوكال_هيدير` | `pyzipper.zipfile.ZipExtFile.process_local_header` | دالة |
| `بيزيبير_زيبفيل_اضمم_يكست_ملف_تشيك_كرك` | `pyzipper.zipfile.ZipExtFile.check_crc` | دالة |
| `بيزيبير_زيبفيل_اضمم_يكست_ملف_تشيك_ينتيجريتي` | `pyzipper.zipfile.ZipExtFile.check_integrity` | دالة |
| `بيزيبير_زيبفيل_اضمم_يكست_ملف_تيل` | `pyzipper.zipfile.ZipExtFile.tell` | دالة |
| `بيزيبير_زيبفيل_اضمم_يكست_ملف_جلب_ديكريبتير` | `pyzipper.zipfile.ZipExtFile.get_decrypter` | دالة |
| `بيزيبير_زيبفيل_اضمم_يكست_ملف_جلب_ديكريبتير_كوارجس` | `pyzipper.zipfile.ZipExtFile.get_decrypter_kwargs` | دالة |
| `بيزيبير_زيبفيل_اضمم_يكست_ملف_جلب_ديكومبريسور` | `pyzipper.zipfile.ZipExtFile.get_decompressor` | دالة |
| `بيزيبير_زيبفيل_اضمم_يكست_ملف_ريدابل` | `pyzipper.zipfile.ZipExtFile.readable` | دالة |
| `بيزيبير_زيبفيل_اضمم_يكست_ملف_ريدلين` | `pyzipper.zipfile.ZipExtFile.readline` | دالة |
| `بيزيبير_زيبفيل_اضمم_يكست_ملف_ريس_فور_ونسوبورتيد_أعلام` | `pyzipper.zipfile.ZipExtFile.raise_for_unsupported_flags` | دالة |
| `بيزيبير_زيبفيل_اضمم_يكست_ملف_سيتوب_ديكريبتير` | `pyzipper.zipfile.ZipExtFile.setup_decrypter` | دالة |
| `بيزيبير_زيبفيل_اضمم_يكست_ملف_سيتوب_كركزيبديكريبتير` | `pyzipper.zipfile.ZipExtFile.setup_crczipdecrypter` | دالة |
| `بيزيبير_زيبفيل_اضمم_يكست_ملف_سيكابل` | `pyzipper.zipfile.ZipExtFile.seekable` | دالة |
| `بيزيبير_زيبفيل_ايس_AES_اضمم_ديكريبتير` | `pyzipper.zipfile_aes.AESZipDecrypter` | دالة |
| `بيزيبير_زيبفيل_ايس_AES_اضمم_ديكريبتير_تشيك_هماك` | `pyzipper.zipfile_aes.AESZipDecrypter.check_hmac` | دالة |
| `بيزيبير_زيبفيل_ايس_AES_اضمم_ديكريبتير_ديكريبت` | `pyzipper.zipfile_aes.AESZipDecrypter.decrypt` | دالة |
| `بيزيبير_زيبفيل_ايس_AES_اضمم_ديكريبتير_ينكريبتيون_هيدير_طول` | `pyzipper.zipfile_aes.AESZipDecrypter.encryption_header_length` | دالة |
| `بيزيبير_زيبفيل_ايس_AES_اضمم_معلومات` | `pyzipper.zipfile_aes.AESZipInfo` | دالة |
| `بيزيبير_زيبفيل_ايس_AES_اضمم_معلومات_جلب_يكسترا_ديكوديرس` | `pyzipper.zipfile_aes.AESZipInfo.get_extra_decoders` | دالة |
| `بيزيبير_زيبفيل_ايس_AES_اضمم_معلومات_ديكود_يكسترا_وز_ايس` | `pyzipper.zipfile_aes.AESZipInfo.decode_extra_wz_aes` | دالة |
| `بيزيبير_زيبفيل_ايس_AES_اضمم_معلومات_ينكود_داتاديسكريبتير` | `pyzipper.zipfile_aes.AESZipInfo.encode_datadescripter` | دالة |
| `بيزيبير_زيبفيل_ايس_AES_اضمم_معلومات_ينكود_سينترال_ديريكتوري` | `pyzipper.zipfile_aes.AESZipInfo.encode_central_directory` | دالة |
| `بيزيبير_زيبفيل_ايس_AES_اضمم_معلومات_ينكود_لوكال_هيدير` | `pyzipper.zipfile_aes.AESZipInfo.encode_local_header` | دالة |
| `بيزيبير_زيبفيل_ايس_AES_اضمم_معلومات_ينكود_يكسترا` | `pyzipper.zipfile_aes.AESZipInfo.encode_extra` | دالة |
| `بيزيبير_زيبفيل_ايس_AES_اضمم_ملف` | `pyzipper.zipfile_aes.AESZipFile` | دالة |
| `بيزيبير_زيبفيل_ايس_AES_اضمم_ملف_جلب_ينكريبتير` | `pyzipper.zipfile_aes.AESZipFile.get_encrypter` | دالة |
| `بيزيبير_زيبفيل_ايس_AES_اضمم_يكست_ملف` | `pyzipper.zipfile_aes.AESZipExtFile` | دالة |
| `بيزيبير_زيبفيل_ايس_AES_اضمم_يكست_ملف_تشيك_وز_ايس` | `pyzipper.zipfile_aes.AESZipExtFile.check_wz_aes` | دالة |
| `بيزيبير_زيبفيل_ايس_AES_اضمم_يكست_ملف_تشيك_ينتيجريتي` | `pyzipper.zipfile_aes.AESZipExtFile.check_integrity` | دالة |
| `بيزيبير_زيبفيل_ايس_AES_اضمم_يكست_ملف_سيتوب_ايسزيبديكريبتير` | `pyzipper.zipfile_aes.AESZipExtFile.setup_aeszipdecrypter` | دالة |
| `بيزيبير_زيبفيل_ايس_AES_اضمم_يكست_ملف_سيتوب_ديكريبتير` | `pyzipper.zipfile_aes.AESZipExtFile.setup_decrypter` | دالة |
| `بيزيبير_زيبفيل_ايس_AES_اضمم_ينكريبتير` | `pyzipper.zipfile_aes.AESZipEncrypter` | دالة |
| `بيزيبير_زيبفيل_ايس_AES_اضمم_ينكريبتير_حدّث_زيبينفو` | `pyzipper.zipfile_aes.AESZipEncrypter.update_zipinfo` | دالة |
| `بيزيبير_زيبفيل_ايس_AES_اضمم_ينكريبتير_فلوش` | `pyzipper.zipfile_aes.AESZipEncrypter.flush` | دالة |
| `بيزيبير_زيبفيل_ايس_AES_اضمم_ينكريبتير_فيناليز_زيبينفو` | `pyzipper.zipfile_aes.AESZipEncrypter.finalize_zipinfo` | دالة |
| `بيزيبير_زيبفيل_ايس_AES_اضمم_ينكريبتير_كومبوت_ايس_فيرسيون` | `pyzipper.zipfile_aes.AESZipEncrypter.compute_aes_version` | دالة |
| `بيزيبير_زيبفيل_ايس_AES_اضمم_ينكريبتير_ينكريبت` | `pyzipper.zipfile_aes.AESZipEncrypter.encrypt` | دالة |
| `بيزيبير_زيبفيل_ايس_AES_اضمم_ينكريبتير_ينكريبتيون_هيدير` | `pyzipper.zipfile_aes.AESZipEncrypter.encryption_header` | دالة |
| `بيزيبير_زيبفيل_ايس_أساس_اضمم_ينكريبتير` | `pyzipper.zipfile_aes.BaseZipEncrypter` | دالة |
| `بيزيبير_زيبفيل_ايس_أساس_اضمم_ينكريبتير_حدّث_زيبينفو` | `pyzipper.zipfile_aes.BaseZipEncrypter.update_zipinfo` | دالة |
| `بيزيبير_زيبفيل_ايس_أساس_اضمم_ينكريبتير_فلوش` | `pyzipper.zipfile_aes.BaseZipEncrypter.flush` | دالة |
| `بيزيبير_زيبفيل_ايس_أساس_اضمم_ينكريبتير_فيناليز_زيبينفو` | `pyzipper.zipfile_aes.BaseZipEncrypter.finalize_zipinfo` | دالة |
| `بيزيبير_زيبفيل_ايس_أساس_اضمم_ينكريبتير_ينكريبت` | `pyzipper.zipfile_aes.BaseZipEncrypter.encrypt` | دالة |
| `بيزيبير_زيبفيل_ايس_أساس_اضمم_ينكريبتير_ينكريبتيون_هيدير` | `pyzipper.zipfile_aes.BaseZipEncrypter.encryption_header` | دالة |
| `بيزيبير_زيبفيل_باد_اضمم_ملف` | `pyzipper.zipfile.BadZipFile` | دالة |
| `بيزيبير_زيبفيل_بي_اضمم_ملف` | `pyzipper.zipfile.PyZipFile` | دالة |
| `بيزيبير_زيبفيل_بي_اضمم_ملف_وريتيبي` | `pyzipper.zipfile.PyZipFile.writepy` | دالة |
| `بيزيبير_زيبفيل_لارج_اضمم_ملف` | `pyzipper.zipfile.LargeZipFile` | دالة |
| `بيزيبير_زيبفيل_مين` | `pyzipper.zipfile.main` | دالة |
| `بيزيبير_زيبفيل_هل_زيبفيل` | `pyzipper.zipfile.is_zipfile` | دالة |
| `بيزيبير_WZ_AES` | `pyzipper.WZ_AES` | ثابت |
| `بيزيبير_ZIP_BZIP2` | `pyzipper.ZIP_BZIP2` | ثابت |
| `بيزيبير_ZIP_LZMA` | `pyzipper.ZIP_LZMA` | ثابت |
| `بيزيبير_ZIP_ديفلاتيد` | `pyzipper.ZIP_DEFLATED` | ثابت |
| `بيزيبير_ZIP_ستوريد` | `pyzipper.ZIP_STORED` | ثابت |
| `بيزيبير_زيبفيل_BZIP2_فيرسيون` | `pyzipper.zipfile.BZIP2_VERSION` | ثابت |
| `بيزيبير_زيبفيل_EXTRA_ZIP64` | `pyzipper.zipfile.EXTRA_ZIP64` | ثابت |
| `بيزيبير_زيبفيل_LZMA_فيرسيون` | `pyzipper.zipfile.LZMA_VERSION` | ثابت |
| `بيزيبير_زيبفيل_LZMA_كومبريسور_LZMA_SDK_MAJOR_فيرسيون` | `pyzipper.zipfile.LZMACompressor.LZMA_SDK_MAJOR_VERSION` | ثابت |
| `بيزيبير_زيبفيل_LZMA_كومبريسور_LZMA_SDK_MINOR_فيرسيون` | `pyzipper.zipfile.LZMACompressor.LZMA_SDK_MINOR_VERSION` | ثابت |
| `بيزيبير_زيبفيل_MAX_يكستراكت_فيرسيون` | `pyzipper.zipfile.MAX_EXTRACT_VERSION` | ثابت |
| `بيزيبير_زيبفيل_ZIP64_LIMIT` | `pyzipper.zipfile.ZIP64_LIMIT` | ثابت |
| `بيزيبير_زيبفيل_ZIP64_فيرسيون` | `pyzipper.zipfile.ZIP64_VERSION` | ثابت |
| `بيزيبير_زيبفيل_ZIP_BZIP2` | `pyzipper.zipfile.ZIP_BZIP2` | ثابت |
| `بيزيبير_زيبفيل_ZIP_LZMA` | `pyzipper.zipfile.ZIP_LZMA` | ثابت |
| `بيزيبير_زيبفيل_ZIP_MAX_كومينت` | `pyzipper.zipfile.ZIP_MAX_COMMENT` | ثابت |
| `بيزيبير_زيبفيل_ZIP_ديفلاتيد` | `pyzipper.zipfile.ZIP_DEFLATED` | ثابت |
| `بيزيبير_زيبفيل_ZIP_ستوريد` | `pyzipper.zipfile.ZIP_STORED` | ثابت |
| `بيزيبير_زيبفيل_ZIP_فيليكاونت_LIMIT` | `pyzipper.zipfile.ZIP_FILECOUNT_LIMIT` | ثابت |
| `بيزيبير_زيبفيل_اضمم_يكست_ملف_MAX_N` | `pyzipper.zipfile.ZipExtFile.MAX_N` | ثابت |
| `بيزيبير_زيبفيل_اضمم_يكست_ملف_MAX_SEEK_READ` | `pyzipper.zipfile.ZipExtFile.MAX_SEEK_READ` | ثابت |
| `بيزيبير_زيبفيل_اضمم_يكست_ملف_MIN_READ_SIZE` | `pyzipper.zipfile.ZipExtFile.MIN_READ_SIZE` | ثابت |
| `بيزيبير_زيبفيل_افتراضي_فيرسيون` | `pyzipper.zipfile.DEFAULT_VERSION` | ثابت |
| `بيزيبير_زيبفيل_ايس_EXTRA_WZ_AES` | `pyzipper.zipfile_aes.EXTRA_WZ_AES` | ثابت |
| `بيزيبير_زيبفيل_ايس_WZ_AES` | `pyzipper.zipfile_aes.WZ_AES` | ثابت |
| `بيزيبير_زيبفيل_ايس_WZ_AES_V1` | `pyzipper.zipfile_aes.WZ_AES_V1` | ثابت |
| `بيزيبير_زيبفيل_ايس_WZ_AES_V2` | `pyzipper.zipfile_aes.WZ_AES_V2` | ثابت |
| `بيزيبير_زيبفيل_ايس_WZ_AES_فيندور_ID` | `pyzipper.zipfile_aes.WZ_AES_VENDOR_ID` | ثابت |
| `بيزيبير_زيبفيل_ايس_WZ_AES_كومبريس_TYPE` | `pyzipper.zipfile_aes.WZ_AES_COMPRESS_TYPE` | ثابت |
| `بيزيبير_زيبفيل_ايس_ZIP_BZIP2` | `pyzipper.zipfile_aes.ZIP_BZIP2` | ثابت |
| `بيزيبير_زيبفيل_ايس_ZIP_LZMA` | `pyzipper.zipfile_aes.ZIP_LZMA` | ثابت |
