# urllib

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/urllib
- **Objects:** 103
- **Updated:** 2026-12-02 11:23:17

## Objects

### urllib

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/urllib.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 85, 
  "attribute_names": [
    "ContentTooShortError", 
    "FancyURLopener", 
    "MAXFTPCACHE", 
    "URLopener", 
    "_asciire", 
    "_ftperrors", 
    "_have_ssl", 
    "_hexdig", 
    "_hextochr", 
    "_hostprog", 
    "_is_unicode", 
    "_localhost", 
    "_noheaders", 
    "_nportprog", 
    "_passwdprog", 
    "_portprog", 
    "_queryprog", 
    "_safe_map", 
    "_safe_quoters", 
    "_tagprog", 
    "_thishost", 
    "_typeprog", 
    "_urlopener", 
    "_userprog", 
    "_valueprog", 
    "addbase", 
    "addclosehook", 
    "addinfo", 
    "addinfourl", 
    "always_safe", 
    "base64", 
    "basejoin", 
    "c", 
    "ftpcache", 
    "ftperrors", 
    "ftpwrapper", 
    "getproxies", 
    "getproxies_environment", 
    "getproxies_registry", 
    "i", 
    "localhost", 
    "noheaders", 
    "os", 
    "pathname2url", 
    "proxy_bypass", 
    "proxy_bypass_environment", 
    "proxy_bypass_registry", 
    "quote", 
    "quote_plus", 
    "re", 
    "reporthook", 
    "socket", 
    "splitattr", 
    "splithost", 
    "splitnport", 
    "splitpasswd", 
    "splitport", 
    "splitquery", 
    "splittag", 
    "splittype", 
    "splituser", 
    "splitvalue", 
    "ssl", 
    "string", 
    "sys", 
    "test1", 
    "thishost", 
    "time", 
    "toBytes", 
    "unquote", 
    "unquote_plus", 
    "unwrap", 
    "url2pathname", 
    "urlcleanup", 
    "urlencode", 
    "urlopen", 
    "urlretrieve"
  ]
}

### urllib.ContentTooShortError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "exceptions.IOError"
  ]
}

### urllib.FancyURLopener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "get_user_passwd", 
    "http_error_301", 
    "http_error_302", 
    "http_error_303", 
    "http_error_307", 
    "http_error_401", 
    "http_error_407", 
    "http_error_default", 
    "prompt_user_passwd", 
    "redirect_internal", 
    "retry_http_basic_auth", 
    "retry_https_basic_auth", 
    "retry_proxy_http_basic_auth", 
    "retry_proxy_https_basic_auth"
  ], 
  "bases": [
    "urllib.URLopener"
  ]
}

### urllib.FancyURLopener.get_user_passwd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.FancyURLopener"
}

### urllib.FancyURLopener.http_error_301

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.FancyURLopener"
}

### urllib.FancyURLopener.http_error_302

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.FancyURLopener"
}

### urllib.FancyURLopener.http_error_303

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.FancyURLopener"
}

### urllib.FancyURLopener.http_error_307

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.FancyURLopener"
}

### urllib.FancyURLopener.http_error_401

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.FancyURLopener"
}

### urllib.FancyURLopener.http_error_407

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.FancyURLopener"
}

### urllib.FancyURLopener.http_error_default

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, fp, errcode, errmsg, headers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.FancyURLopener"
}

### urllib.FancyURLopener.prompt_user_passwd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, host, realm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.FancyURLopener"
}

### urllib.FancyURLopener.redirect_internal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, fp, errcode, errmsg, headers, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.FancyURLopener"
}

### urllib.FancyURLopener.retry_http_basic_auth

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.FancyURLopener"
}

**Additional Topics:** Security and Validation

### urllib.FancyURLopener.retry_https_basic_auth

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.FancyURLopener"
}

**Additional Topics:** Security and Validation

### urllib.FancyURLopener.retry_proxy_http_basic_auth

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.FancyURLopener"
}

**Additional Topics:** Security and Validation

### urllib.FancyURLopener.retry_proxy_https_basic_auth

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.FancyURLopener"
}

**Additional Topics:** Security and Validation

### urllib.MAXFTPCACHE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### urllib.URLopener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_URLopener__tempfiles", 
    "addheader", 
    "cleanup", 
    "close", 
    "http_error", 
    "http_error_default", 
    "open", 
    "open_data", 
    "open_file", 
    "open_ftp", 
    "open_http", 
    "open_https", 
    "open_local_file", 
    "open_unknown", 
    "open_unknown_proxy", 
    "retrieve", 
    "version"
  ], 
  "bases": []
}

### urllib.URLopener.addheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.URLopener"
}

### urllib.URLopener.cleanup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.URLopener"
}

### urllib.URLopener.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.URLopener"
}

### urllib.URLopener.http_error

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.URLopener"
}

### urllib.URLopener.http_error_default

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, fp, errcode, errmsg, headers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.URLopener"
}

### urllib.URLopener.open

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.URLopener"
}

### urllib.URLopener.open_data

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.URLopener"
}

### urllib.URLopener.open_file

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.URLopener"
}

### urllib.URLopener.open_ftp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.URLopener"
}

### urllib.URLopener.open_http

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.URLopener"
}

### urllib.URLopener.open_https

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.URLopener"
}

### urllib.URLopener.open_local_file

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.URLopener"
}

### urllib.URLopener.open_unknown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.URLopener"
}

### urllib.URLopener.open_unknown_proxy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.URLopener"
}

### urllib.URLopener.retrieve

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.URLopener"
}

### urllib._ftperrors

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### urllib._have_ssl

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### urllib._hexdig

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0123456789ABCDEFabcdef

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### urllib._is_unicode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### urllib._localhost

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### urllib._noheaders

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### urllib._nportprog

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### urllib._passwdprog

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### urllib._portprog

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### urllib._queryprog

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### urllib._thishost

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### urllib._urlopener

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### urllib._userprog

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### urllib._valueprog

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### urllib.addbase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "close"
  ], 
  "bases": []
}

### urllib.addbase.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.addbase"
}

### urllib.addclosehook

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "close"
  ], 
  "bases": [
    "urllib.addbase"
  ]
}

### urllib.addclosehook.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.addclosehook"
}

### urllib.addinfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "info"
  ], 
  "bases": [
    "urllib.addbase"
  ]
}

### urllib.addinfo.info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.addinfo"
}

### urllib.addinfourl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getcode", 
    "geturl", 
    "info"
  ], 
  "bases": [
    "urllib.addbase"
  ]
}

### urllib.addinfourl.getcode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.addinfourl"
}

### urllib.addinfourl.geturl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.addinfourl"
}

### urllib.addinfourl.info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.addinfourl"
}

### urllib.always_safe

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_.-

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### urllib.basejoin

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urllib.c

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

�

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### urllib.ftperrors

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urllib.ftpwrapper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "close", 
    "endtransfer", 
    "file_close", 
    "init", 
    "real_close", 
    "retrfile"
  ], 
  "bases": []
}

### urllib.ftpwrapper.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.ftpwrapper"
}

### urllib.ftpwrapper.endtransfer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.ftpwrapper"
}

### urllib.ftpwrapper.file_close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.ftpwrapper"
}

### urllib.ftpwrapper.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.ftpwrapper"
}

### urllib.ftpwrapper.real_close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.ftpwrapper"
}

### urllib.ftpwrapper.retrfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, file, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "urllib.ftpwrapper"
}

### urllib.getproxies

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urllib.getproxies_environment

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Maps and Environment

### urllib.getproxies_registry

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### urllib.i

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

255

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### urllib.localhost

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urllib.noheaders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urllib.pathname2url

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (p)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

### urllib.proxy_bypass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (host)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urllib.proxy_bypass_environment

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Maps and Environment

### urllib.proxy_bypass_registry

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (host)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### urllib.quote

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urllib.quote_plus

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urllib.reporthook

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (blocknum, blocksize, totalsize)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urllib.splitattr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urllib.splithost

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urllib.splitnport

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urllib.splitpasswd

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (user)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urllib.splitport

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (host)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urllib.splitquery

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urllib.splittag

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urllib.splittype

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urllib.splituser

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (host)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urllib.splitvalue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (attr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urllib.test1

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urllib.thishost

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urllib.toBytes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urllib.unquote

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urllib.unquote_plus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urllib.unwrap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urllib.url2pathname

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

### urllib.urlcleanup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urllib.urlencode

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urllib.urlopen

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urllib.urlretrieve

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- urllib.URLopener - **DECLARES_METHOD** -> urllib.URLopener.retrieve (Runtime class dictionary)
- urllib.URLopener - **DECLARES_METHOD** -> urllib.URLopener.open_data (Runtime class dictionary)
- urllib.URLopener - **DECLARES_METHOD** -> urllib.URLopener.http_error_default (Runtime class dictionary)
- urllib.URLopener - **DECLARES_METHOD** -> urllib.URLopener.open_unknown_proxy (Runtime class dictionary)
- urllib.URLopener - **DECLARES_METHOD** -> urllib.URLopener.open_file (Runtime class dictionary)
- urllib.URLopener - **DECLARES_METHOD** -> urllib.URLopener.open_local_file (Runtime class dictionary)
- urllib.URLopener - **DECLARES_METHOD** -> urllib.URLopener.addheader (Runtime class dictionary)
- urllib.URLopener - **DECLARES_METHOD** -> urllib.URLopener.http_error (Runtime class dictionary)
- urllib.URLopener - **DECLARES_METHOD** -> urllib.URLopener.open_https (Runtime class dictionary)
- urllib.URLopener - **DECLARES_METHOD** -> urllib.URLopener.close (Runtime class dictionary)
- urllib.URLopener - **DECLARES_METHOD** -> urllib.URLopener.open_ftp (Runtime class dictionary)
- urllib.URLopener - **DECLARES_METHOD** -> urllib.URLopener.open (Runtime class dictionary)
- urllib.URLopener - **DECLARES_METHOD** -> urllib.URLopener.cleanup (Runtime class dictionary)
- urllib.URLopener - **DECLARES_METHOD** -> urllib.URLopener.open_http (Runtime class dictionary)
- urllib.URLopener - **DECLARES_METHOD** -> urllib.URLopener.open_unknown (Runtime class dictionary)
- urllib.addbase - **DECLARES_METHOD** -> urllib.addbase.close (Runtime class dictionary)
- urllib.addinfo - **INHERITS** -> urllib.addbase (Runtime class __bases__)
- urllib.addinfo - **DECLARES_METHOD** -> urllib.addinfo.info (Runtime class dictionary)
- urllib.ContentTooShortError - **INHERITS** -> exceptions.IOError (Runtime class __bases__)
- urllib.addinfourl - **INHERITS** -> urllib.addbase (Runtime class __bases__)
- urllib.addinfourl - **DECLARES_METHOD** -> urllib.addinfourl.info (Runtime class dictionary)
- urllib.addinfourl - **DECLARES_METHOD** -> urllib.addinfourl.geturl (Runtime class dictionary)
- urllib.addinfourl - **DECLARES_METHOD** -> urllib.addinfourl.getcode (Runtime class dictionary)
- urllib - **IMPORTS** -> re (Runtime module namespace reference)
- urllib - **IMPORTS** -> string (Runtime module namespace reference)
- urllib.addclosehook - **INHERITS** -> urllib.addbase (Runtime class __bases__)
- urllib.addclosehook - **DECLARES_METHOD** -> urllib.addclosehook.close (Runtime class dictionary)
- urllib - **IMPORTS** -> sys (Runtime module namespace reference)
- urllib - **IMPORTS** -> ssl (Runtime module namespace reference)
- urllib.ftpwrapper - **DECLARES_METHOD** -> urllib.ftpwrapper.file_close (Runtime class dictionary)
- urllib.ftpwrapper - **DECLARES_METHOD** -> urllib.ftpwrapper.retrfile (Runtime class dictionary)
- urllib.ftpwrapper - **DECLARES_METHOD** -> urllib.ftpwrapper.close (Runtime class dictionary)
- urllib.ftpwrapper - **DECLARES_METHOD** -> urllib.ftpwrapper.endtransfer (Runtime class dictionary)
- urllib.ftpwrapper - **DECLARES_METHOD** -> urllib.ftpwrapper.real_close (Runtime class dictionary)
- urllib.ftpwrapper - **DECLARES_METHOD** -> urllib.ftpwrapper.init (Runtime class dictionary)
- urllib.FancyURLopener - **INHERITS** -> urllib.URLopener (Runtime class __bases__)
- urllib.FancyURLopener - **DECLARES_METHOD** -> urllib.FancyURLopener.retry_proxy_http_basic_auth (Runtime class dictionary)
- urllib.FancyURLopener - **DECLARES_METHOD** -> urllib.FancyURLopener.prompt_user_passwd (Runtime class dictionary)
- urllib.FancyURLopener - **DECLARES_METHOD** -> urllib.FancyURLopener.get_user_passwd (Runtime class dictionary)
- urllib.FancyURLopener - **DECLARES_METHOD** -> urllib.FancyURLopener.http_error_default (Runtime class dictionary)
- urllib.FancyURLopener - **DECLARES_METHOD** -> urllib.FancyURLopener.http_error_401 (Runtime class dictionary)
- urllib.FancyURLopener - **DECLARES_METHOD** -> urllib.FancyURLopener.retry_proxy_https_basic_auth (Runtime class dictionary)
- urllib.FancyURLopener - **DECLARES_METHOD** -> urllib.FancyURLopener.retry_https_basic_auth (Runtime class dictionary)
- urllib.FancyURLopener - **DECLARES_METHOD** -> urllib.FancyURLopener.http_error_407 (Runtime class dictionary)
- urllib.FancyURLopener - **DECLARES_METHOD** -> urllib.FancyURLopener.http_error_307 (Runtime class dictionary)
- urllib.FancyURLopener - **DECLARES_METHOD** -> urllib.FancyURLopener.redirect_internal (Runtime class dictionary)
- urllib.FancyURLopener - **DECLARES_METHOD** -> urllib.FancyURLopener.http_error_303 (Runtime class dictionary)
- urllib.FancyURLopener - **DECLARES_METHOD** -> urllib.FancyURLopener.http_error_302 (Runtime class dictionary)
- urllib.FancyURLopener - **DECLARES_METHOD** -> urllib.FancyURLopener.http_error_301 (Runtime class dictionary)
- urllib.FancyURLopener - **DECLARES_METHOD** -> urllib.FancyURLopener.retry_http_basic_auth (Runtime class dictionary)
- urllib - **IMPORTS** -> socket (Runtime module namespace reference)
- urllib - **IMPORTS** -> base64 (Runtime module namespace reference)
- urllib - **IMPORTS** -> time (Runtime module namespace reference)
- urllib - **IMPORTS** -> os (Runtime module namespace reference)