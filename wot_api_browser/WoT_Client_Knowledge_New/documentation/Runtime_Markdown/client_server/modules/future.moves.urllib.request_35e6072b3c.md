# future.moves.urllib.request

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/future.moves.urllib.request
- **Objects:** 191
- **Updated:** 2026-12-02 11:00:00

## Objects

### future.moves.urllib.request

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/site-packages/future-1.0.0/future/moves/urllib/request.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 97, 
  "attribute_names": [
    "AbstractBasicAuthHandler", 
    "AbstractDigestAuthHandler", 
    "AbstractHTTPHandler", 
    "BaseHandler", 
    "CacheFTPHandler", 
    "FTPHandler", 
    "FancyURLopener", 
    "FileHandler", 
    "HTTPBasicAuthHandler", 
    "HTTPCookieProcessor", 
    "HTTPDefaultErrorHandler", 
    "HTTPDigestAuthHandler", 
    "HTTPError", 
    "HTTPErrorProcessor", 
    "HTTPHandler", 
    "HTTPPasswordMgr", 
    "HTTPPasswordMgrWithDefaultRealm", 
    "HTTPRedirectHandler", 
    "HTTPSHandler", 
    "OpenerDirector", 
    "PY3", 
    "ProxyBasicAuthHandler", 
    "ProxyDigestAuthHandler", 
    "ProxyHandler", 
    "Request", 
    "StringIO", 
    "URLError", 
    "URLopener", 
    "UnknownHandler", 
    "absolute_import", 
    "addinfourl", 
    "base64", 
    "basejoin", 
    "bisect", 
    "build_opener", 
    "ftperrors", 
    "ftpwrapper", 
    "getproxies", 
    "hashlib", 
    "httplib", 
    "install_opener", 
    "localhost", 
    "mimetools", 
    "os", 
    "parse_http_list", 
    "parse_keqv_list", 
    "parse_qs", 
    "parse_qsl", 
    "pathname2url", 
    "posixpath", 
    "proxy_bypass", 
    "quote", 
    "quote_plus", 
    "random", 
    "randombytes", 
    "re", 
    "request_host", 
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
    "suspend_hooks", 
    "sys", 
    "thishost", 
    "time", 
    "toBytes", 
    "to_bytes", 
    "unquote", 
    "unquote_plus", 
    "unwrap", 
    "url2pathname", 
    "urlcleanup", 
    "urldefrag", 
    "urlencode", 
    "urljoin", 
    "urlopen", 
    "urlparse", 
    "urlretrieve", 
    "urlsplit", 
    "urlunparse", 
    "urlunsplit", 
    "warnings"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.AbstractBasicAuthHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "http_error_auth_reqed", 
    "retry_http_basic_auth", 
    "rx"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Security and Validation

### future.moves.urllib.request.AbstractBasicAuthHandler.http_error_auth_reqed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, authreq, host, req, headers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.AbstractBasicAuthHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Security and Validation

### future.moves.urllib.request.AbstractBasicAuthHandler.retry_http_basic_auth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, host, req, realm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.AbstractBasicAuthHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Security and Validation

### future.moves.urllib.request.AbstractDigestAuthHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "get_algorithm_impls", 
    "get_authorization", 
    "get_cnonce", 
    "get_entity_digest", 
    "http_error_auth_reqed", 
    "reset_retry_count", 
    "retry_http_digest_auth"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Security and Validation

### future.moves.urllib.request.AbstractDigestAuthHandler.get_algorithm_impls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, algorithm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.AbstractDigestAuthHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Security and Validation

### future.moves.urllib.request.AbstractDigestAuthHandler.get_authorization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req, chal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.AbstractDigestAuthHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Security and Validation

### future.moves.urllib.request.AbstractDigestAuthHandler.get_cnonce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nonce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.AbstractDigestAuthHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Security and Validation

### future.moves.urllib.request.AbstractDigestAuthHandler.get_entity_digest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, chal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.AbstractDigestAuthHandler"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### future.moves.urllib.request.AbstractDigestAuthHandler.http_error_auth_reqed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, auth_header, host, req, headers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.AbstractDigestAuthHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Security and Validation

### future.moves.urllib.request.AbstractDigestAuthHandler.reset_retry_count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.AbstractDigestAuthHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Security and Validation

### future.moves.urllib.request.AbstractDigestAuthHandler.retry_http_digest_auth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req, auth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.AbstractDigestAuthHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Security and Validation

### future.moves.urllib.request.AbstractHTTPHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "do_open", 
    "do_request_", 
    "set_http_debuglevel"
  ], 
  "bases": [
    "urllib2.BaseHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.AbstractHTTPHandler.do_open

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, http_class, req, **http_conn_args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.AbstractHTTPHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.AbstractHTTPHandler.do_request_

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, request)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.AbstractHTTPHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.AbstractHTTPHandler.set_http_debuglevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.AbstractHTTPHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Logging and Diagnostics, Missions and Objectives

### future.moves.urllib.request.BaseHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "add_parent", 
    "close", 
    "handler_order"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.BaseHandler.add_parent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self_, parent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.BaseHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.BaseHandler.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.BaseHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.CacheFTPHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "check_cache", 
    "clear_cache", 
    "connect_ftp", 
    "setMaxConns", 
    "setTimeout"
  ], 
  "bases": [
    "urllib2.FTPHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.CacheFTPHandler.check_cache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.CacheFTPHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.CacheFTPHandler.clear_cache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.CacheFTPHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.CacheFTPHandler.connect_ftp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user, passwd, host, port, dirs, timeout)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.CacheFTPHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.CacheFTPHandler.setMaxConns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, m)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.CacheFTPHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.CacheFTPHandler.setTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.CacheFTPHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Timers and Scheduling

### future.moves.urllib.request.FTPHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "connect_ftp", 
    "ftp_open"
  ], 
  "bases": [
    "urllib2.BaseHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.FTPHandler.connect_ftp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user, passwd, host, port, dirs, timeout)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.FTPHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.FTPHandler.ftp_open

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.FTPHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.FancyURLopener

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.FancyURLopener.get_user_passwd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.FancyURLopener"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.FancyURLopener.http_error_301

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.FancyURLopener"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.FancyURLopener.http_error_302

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.FancyURLopener"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.FancyURLopener.http_error_303

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.FancyURLopener"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.FancyURLopener.http_error_307

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.FancyURLopener"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.FancyURLopener.http_error_401

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.FancyURLopener"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.FancyURLopener.http_error_407

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.FancyURLopener"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.FancyURLopener.http_error_default

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, fp, errcode, errmsg, headers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.FancyURLopener"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.FancyURLopener.prompt_user_passwd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, host, realm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.FancyURLopener"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.FancyURLopener.redirect_internal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, fp, errcode, errmsg, headers, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.FancyURLopener"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.FancyURLopener.retry_http_basic_auth

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.FancyURLopener"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Security and Validation

### future.moves.urllib.request.FancyURLopener.retry_https_basic_auth

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.FancyURLopener"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Security and Validation

### future.moves.urllib.request.FancyURLopener.retry_proxy_http_basic_auth

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.FancyURLopener"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Security and Validation

### future.moves.urllib.request.FancyURLopener.retry_proxy_https_basic_auth

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.FancyURLopener"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Security and Validation

### future.moves.urllib.request.FileHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "file_open", 
    "get_names", 
    "names", 
    "open_local_file"
  ], 
  "bases": [
    "urllib2.BaseHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.FileHandler.file_open

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.FileHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.FileHandler.get_names

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.FileHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.FileHandler.open_local_file

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.FileHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.HTTPBasicAuthHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "auth_header", 
    "http_error_401"
  ], 
  "bases": [
    "urllib2.AbstractBasicAuthHandler", 
    "urllib2.BaseHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Security and Validation

### future.moves.urllib.request.HTTPBasicAuthHandler.http_error_401

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req, fp, code, msg, headers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.HTTPBasicAuthHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Security and Validation

### future.moves.urllib.request.HTTPCookieProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "http_request", 
    "http_response", 
    "https_request", 
    "https_response"
  ], 
  "bases": [
    "urllib2.BaseHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### future.moves.urllib.request.HTTPCookieProcessor.http_request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, request)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.HTTPCookieProcessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### future.moves.urllib.request.HTTPCookieProcessor.http_response

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, request, response)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.HTTPCookieProcessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### future.moves.urllib.request.HTTPCookieProcessor.https_request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, request)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.HTTPCookieProcessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### future.moves.urllib.request.HTTPCookieProcessor.https_response

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, request, response)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.HTTPCookieProcessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### future.moves.urllib.request.HTTPDefaultErrorHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "http_error_default"
  ], 
  "bases": [
    "urllib2.BaseHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.HTTPDefaultErrorHandler.http_error_default

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req, fp, code, msg, hdrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.HTTPDefaultErrorHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.HTTPDigestAuthHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "auth_header", 
    "handler_order", 
    "http_error_401"
  ], 
  "bases": [
    "urllib2.BaseHandler", 
    "urllib2.AbstractDigestAuthHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Security and Validation

### future.moves.urllib.request.HTTPDigestAuthHandler.http_error_401

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req, fp, code, msg, headers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.HTTPDigestAuthHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Security and Validation

### future.moves.urllib.request.HTTPError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_HTTPError__super_init", 
    "info", 
    "reason"
  ], 
  "bases": [
    "urllib2.URLError", 
    "urllib.addinfourl"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.HTTPError._HTTPError__super_init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.HTTPError"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.HTTPError.info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.HTTPError"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.HTTPError.reason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.moves.urllib.request.HTTPError"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.HTTPErrorProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "handler_order", 
    "http_response", 
    "https_response"
  ], 
  "bases": [
    "urllib2.BaseHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### future.moves.urllib.request.HTTPErrorProcessor.http_response

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, request, response)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.HTTPErrorProcessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### future.moves.urllib.request.HTTPErrorProcessor.https_response

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, request, response)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.HTTPErrorProcessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### future.moves.urllib.request.HTTPHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "http_open", 
    "http_request"
  ], 
  "bases": [
    "urllib2.AbstractHTTPHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.HTTPHandler.http_open

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.HTTPHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.HTTPHandler.http_request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, request)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.HTTPHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.HTTPPasswordMgr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "add_password", 
    "find_user_password", 
    "is_suburi", 
    "reduce_uri"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.HTTPPasswordMgr.add_password

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, realm, uri, user, passwd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.HTTPPasswordMgr"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.HTTPPasswordMgr.find_user_password

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, realm, authuri)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.HTTPPasswordMgr"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.HTTPPasswordMgr.is_suburi

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, base, test)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.HTTPPasswordMgr"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.HTTPPasswordMgr.reduce_uri

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.HTTPPasswordMgr"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.HTTPPasswordMgrWithDefaultRealm

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "find_user_password"
  ], 
  "bases": [
    "urllib2.HTTPPasswordMgr"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.HTTPPasswordMgrWithDefaultRealm.find_user_password

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, realm, authuri)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.HTTPPasswordMgrWithDefaultRealm"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.HTTPRedirectHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "http_error_301", 
    "http_error_302", 
    "http_error_303", 
    "http_error_307", 
    "inf_msg", 
    "max_redirections", 
    "max_repeats", 
    "redirect_request"
  ], 
  "bases": [
    "urllib2.BaseHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.HTTPRedirectHandler.http_error_301

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req, fp, code, msg, headers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.HTTPRedirectHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.HTTPRedirectHandler.http_error_302

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req, fp, code, msg, headers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.HTTPRedirectHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.HTTPRedirectHandler.http_error_303

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req, fp, code, msg, headers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.HTTPRedirectHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.HTTPRedirectHandler.http_error_307

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req, fp, code, msg, headers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.HTTPRedirectHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.HTTPRedirectHandler.redirect_request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req, fp, code, msg, headers, newurl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.HTTPRedirectHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.HTTPSHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "https_open", 
    "https_request"
  ], 
  "bases": [
    "urllib2.AbstractHTTPHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.HTTPSHandler.https_open

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.HTTPSHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.HTTPSHandler.https_request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, request)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.HTTPSHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.OpenerDirector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_call_chain", 
    "_open", 
    "add_handler", 
    "close", 
    "error", 
    "open"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.OpenerDirector._call_chain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chain, kind, meth_name, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.OpenerDirector"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.OpenerDirector._open

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.OpenerDirector"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.OpenerDirector.add_handler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.OpenerDirector"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.OpenerDirector.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.OpenerDirector"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.OpenerDirector.error

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proto, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.OpenerDirector"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.OpenerDirector.open

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.OpenerDirector"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.PY3

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.ProxyBasicAuthHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "auth_header", 
    "http_error_407"
  ], 
  "bases": [
    "urllib2.AbstractBasicAuthHandler", 
    "urllib2.BaseHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Security and Validation

### future.moves.urllib.request.ProxyBasicAuthHandler.http_error_407

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req, fp, code, msg, headers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.ProxyBasicAuthHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Security and Validation

### future.moves.urllib.request.ProxyDigestAuthHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "auth_header", 
    "handler_order", 
    "http_error_407"
  ], 
  "bases": [
    "urllib2.BaseHandler", 
    "urllib2.AbstractDigestAuthHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Security and Validation

### future.moves.urllib.request.ProxyDigestAuthHandler.http_error_407

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req, fp, code, msg, headers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.ProxyDigestAuthHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Security and Validation

### future.moves.urllib.request.ProxyHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "handler_order", 
    "proxy_open"
  ], 
  "bases": [
    "urllib2.BaseHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.ProxyHandler.proxy_open

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req, proxy, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.ProxyHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.Request

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "add_data", 
    "add_header", 
    "add_unredirected_header", 
    "get_data", 
    "get_full_url", 
    "get_header", 
    "get_host", 
    "get_method", 
    "get_origin_req_host", 
    "get_selector", 
    "get_type", 
    "has_data", 
    "has_header", 
    "has_proxy", 
    "header_items", 
    "is_unverifiable", 
    "set_proxy"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.Request.add_data

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.Request"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.Request.add_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, val)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.Request"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.Request.add_unredirected_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, val)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.Request"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.Request.get_data

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.Request"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.Request.get_full_url

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.Request"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.Request.get_header

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.Request"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.Request.get_host

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.Request"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.Request.get_method

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.Request"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.Request.get_origin_req_host

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.Request"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.Request.get_selector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.Request"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.Request.get_type

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.Request"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.Request.has_data

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.Request"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.Request.has_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, header_name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.Request"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.Request.has_proxy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.Request"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.Request.header_items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.Request"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.Request.is_unverifiable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.Request"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.Request.set_proxy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, host, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.Request"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.StringIO

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

StringIO([s]) -- Return a StringIO-like stream for reading or writing

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.URLError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "exceptions.IOError"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.URLopener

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.URLopener.addheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.URLopener"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.URLopener.cleanup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.URLopener"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.URLopener.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.URLopener"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.URLopener.http_error

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.URLopener"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.URLopener.http_error_default

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, fp, errcode, errmsg, headers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.URLopener"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.URLopener.open

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.URLopener"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.URLopener.open_data

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.URLopener"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.URLopener.open_file

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.URLopener"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.URLopener.open_ftp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.URLopener"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.URLopener.open_http

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.URLopener"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.URLopener.open_https

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.URLopener"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.URLopener.open_local_file

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.URLopener"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.URLopener.open_unknown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.URLopener"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.URLopener.open_unknown_proxy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.URLopener"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.URLopener.retrieve

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.URLopener"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.UnknownHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "unknown_open"
  ], 
  "bases": [
    "urllib2.BaseHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.UnknownHandler.unknown_open

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.UnknownHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### future.moves.urllib.request.addinfourl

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.addinfourl.getcode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.addinfourl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.addinfourl.geturl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.addinfourl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.addinfourl.info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.addinfourl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.basejoin

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.build_opener

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*handlers)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.ftperrors

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.ftpwrapper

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.ftpwrapper.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.ftpwrapper"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.ftpwrapper.endtransfer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.ftpwrapper"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.ftpwrapper.file_close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.ftpwrapper"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.ftpwrapper.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.ftpwrapper"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.ftpwrapper.real_close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.ftpwrapper"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.ftpwrapper.retrfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, file, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.request.ftpwrapper"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.getproxies

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.install_opener

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (opener)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.localhost

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.parse_http_list

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.parse_keqv_list

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (l)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.parse_qs

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.parse_qsl

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.pathname2url

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (p)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Missions and Objectives

### future.moves.urllib.request.proxy_bypass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (host)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.quote

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.quote_plus

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.randombytes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (n)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.request_host

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (request)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.splitattr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.splithost

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.splitnport

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.splitpasswd

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (user)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.splitport

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (host)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.splitquery

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.splittag

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.splittype

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.splituser

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (host)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.splitvalue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (attr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.suspend_hooks

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.thishost

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.toBytes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.to_bytes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.unquote

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.unquote_plus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.unwrap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.url2pathname

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Missions and Objectives

### future.moves.urllib.request.urlcleanup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.urldefrag

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.urlencode

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.urljoin

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.urlopen

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.urlparse

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.urlretrieve

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.urlsplit

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.urlunparse

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### future.moves.urllib.request.urlunsplit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

## Relationships

- future.moves.urllib.request.URLopener - **DECLARES_METHOD** -> future.moves.urllib.request.URLopener.retrieve (Runtime class dictionary)
- future.moves.urllib.request.URLopener - **DECLARES_METHOD** -> future.moves.urllib.request.URLopener.open_data (Runtime class dictionary)
- future.moves.urllib.request.URLopener - **DECLARES_METHOD** -> future.moves.urllib.request.URLopener.http_error_default (Runtime class dictionary)
- future.moves.urllib.request.URLopener - **DECLARES_METHOD** -> future.moves.urllib.request.URLopener.open_unknown_proxy (Runtime class dictionary)
- future.moves.urllib.request.URLopener - **DECLARES_METHOD** -> future.moves.urllib.request.URLopener.open_file (Runtime class dictionary)
- future.moves.urllib.request.URLopener - **DECLARES_METHOD** -> future.moves.urllib.request.URLopener.open_local_file (Runtime class dictionary)
- future.moves.urllib.request.URLopener - **DECLARES_METHOD** -> future.moves.urllib.request.URLopener.addheader (Runtime class dictionary)
- future.moves.urllib.request.URLopener - **DECLARES_METHOD** -> future.moves.urllib.request.URLopener.http_error (Runtime class dictionary)
- future.moves.urllib.request.URLopener - **DECLARES_METHOD** -> future.moves.urllib.request.URLopener.open_https (Runtime class dictionary)
- future.moves.urllib.request.URLopener - **DECLARES_METHOD** -> future.moves.urllib.request.URLopener.close (Runtime class dictionary)
- future.moves.urllib.request.URLopener - **DECLARES_METHOD** -> future.moves.urllib.request.URLopener.open_ftp (Runtime class dictionary)
- future.moves.urllib.request.URLopener - **DECLARES_METHOD** -> future.moves.urllib.request.URLopener.open (Runtime class dictionary)
- future.moves.urllib.request.URLopener - **DECLARES_METHOD** -> future.moves.urllib.request.URLopener.cleanup (Runtime class dictionary)
- future.moves.urllib.request.URLopener - **DECLARES_METHOD** -> future.moves.urllib.request.URLopener.open_http (Runtime class dictionary)
- future.moves.urllib.request.URLopener - **DECLARES_METHOD** -> future.moves.urllib.request.URLopener.open_unknown (Runtime class dictionary)
- future.moves.urllib.request.HTTPCookieProcessor - **INHERITS** -> urllib2.BaseHandler (Runtime class __bases__)
- future.moves.urllib.request.HTTPCookieProcessor - **DECLARES_METHOD** -> future.moves.urllib.request.HTTPCookieProcessor.http_request (Runtime class dictionary)
- future.moves.urllib.request.HTTPCookieProcessor - **DECLARES_METHOD** -> future.moves.urllib.request.HTTPCookieProcessor.https_request (Runtime class dictionary)
- future.moves.urllib.request.HTTPCookieProcessor - **DECLARES_METHOD** -> future.moves.urllib.request.HTTPCookieProcessor.https_response (Runtime class dictionary)
- future.moves.urllib.request.HTTPCookieProcessor - **DECLARES_METHOD** -> future.moves.urllib.request.HTTPCookieProcessor.http_response (Runtime class dictionary)
- future.moves.urllib.request.ProxyHandler - **INHERITS** -> urllib2.BaseHandler (Runtime class __bases__)
- future.moves.urllib.request.ProxyHandler - **DECLARES_METHOD** -> future.moves.urllib.request.ProxyHandler.proxy_open (Runtime class dictionary)
- future.moves.urllib.request.UnknownHandler - **INHERITS** -> urllib2.BaseHandler (Runtime class __bases__)
- future.moves.urllib.request.UnknownHandler - **DECLARES_METHOD** -> future.moves.urllib.request.UnknownHandler.unknown_open (Runtime class dictionary)
- future.moves.urllib.request.BaseHandler - **DECLARES_METHOD** -> future.moves.urllib.request.BaseHandler.close (Runtime class dictionary)
- future.moves.urllib.request.BaseHandler - **DECLARES_METHOD** -> future.moves.urllib.request.BaseHandler.add_parent (Runtime class dictionary)
- future.moves.urllib.request - **IMPORTS** -> httplib (Runtime module namespace reference)
- future.moves.urllib.request.AbstractBasicAuthHandler - **DECLARES_METHOD** -> future.moves.urllib.request.AbstractBasicAuthHandler.http_error_auth_reqed (Runtime class dictionary)
- future.moves.urllib.request.AbstractBasicAuthHandler - **DECLARES_METHOD** -> future.moves.urllib.request.AbstractBasicAuthHandler.retry_http_basic_auth (Runtime class dictionary)
- future.moves.urllib.request.addinfourl - **INHERITS** -> urllib.addbase (Runtime class __bases__)
- future.moves.urllib.request.addinfourl - **DECLARES_METHOD** -> future.moves.urllib.request.addinfourl.info (Runtime class dictionary)
- future.moves.urllib.request.addinfourl - **DECLARES_METHOD** -> future.moves.urllib.request.addinfourl.geturl (Runtime class dictionary)
- future.moves.urllib.request.addinfourl - **DECLARES_METHOD** -> future.moves.urllib.request.addinfourl.getcode (Runtime class dictionary)
- future.moves.urllib.request - **IMPORTS** -> posixpath (Runtime module namespace reference)
- future.moves.urllib.request - **IMPORTS** -> re (Runtime module namespace reference)
- future.moves.urllib.request.FileHandler - **INHERITS** -> urllib2.BaseHandler (Runtime class __bases__)
- future.moves.urllib.request.FileHandler - **DECLARES_METHOD** -> future.moves.urllib.request.FileHandler.get_names (Runtime class dictionary)
- future.moves.urllib.request.FileHandler - **DECLARES_METHOD** -> future.moves.urllib.request.FileHandler.file_open (Runtime class dictionary)
- future.moves.urllib.request.FileHandler - **DECLARES_METHOD** -> future.moves.urllib.request.FileHandler.open_local_file (Runtime class dictionary)
- future.moves.urllib.request - **IMPORTS** -> base64 (Runtime module namespace reference)
- future.moves.urllib.request.HTTPPasswordMgr - **DECLARES_METHOD** -> future.moves.urllib.request.HTTPPasswordMgr.find_user_password (Runtime class dictionary)
- future.moves.urllib.request.HTTPPasswordMgr - **DECLARES_METHOD** -> future.moves.urllib.request.HTTPPasswordMgr.reduce_uri (Runtime class dictionary)
- future.moves.urllib.request.HTTPPasswordMgr - **DECLARES_METHOD** -> future.moves.urllib.request.HTTPPasswordMgr.is_suburi (Runtime class dictionary)
- future.moves.urllib.request.HTTPPasswordMgr - **DECLARES_METHOD** -> future.moves.urllib.request.HTTPPasswordMgr.add_password (Runtime class dictionary)
- future.moves.urllib.request.HTTPDefaultErrorHandler - **INHERITS** -> urllib2.BaseHandler (Runtime class __bases__)
- future.moves.urllib.request.HTTPDefaultErrorHandler - **DECLARES_METHOD** -> future.moves.urllib.request.HTTPDefaultErrorHandler.http_error_default (Runtime class dictionary)
- future.moves.urllib.request.AbstractDigestAuthHandler - **DECLARES_METHOD** -> future.moves.urllib.request.AbstractDigestAuthHandler.get_entity_digest (Runtime class dictionary)
- future.moves.urllib.request.AbstractDigestAuthHandler - **DECLARES_METHOD** -> future.moves.urllib.request.AbstractDigestAuthHandler.get_cnonce (Runtime class dictionary)
- future.moves.urllib.request.AbstractDigestAuthHandler - **DECLARES_METHOD** -> future.moves.urllib.request.AbstractDigestAuthHandler.http_error_auth_reqed (Runtime class dictionary)
- future.moves.urllib.request.AbstractDigestAuthHandler - **DECLARES_METHOD** -> future.moves.urllib.request.AbstractDigestAuthHandler.get_algorithm_impls (Runtime class dictionary)
- future.moves.urllib.request.AbstractDigestAuthHandler - **DECLARES_METHOD** -> future.moves.urllib.request.AbstractDigestAuthHandler.retry_http_digest_auth (Runtime class dictionary)
- future.moves.urllib.request.AbstractDigestAuthHandler - **DECLARES_METHOD** -> future.moves.urllib.request.AbstractDigestAuthHandler.reset_retry_count (Runtime class dictionary)
- future.moves.urllib.request.AbstractDigestAuthHandler - **DECLARES_METHOD** -> future.moves.urllib.request.AbstractDigestAuthHandler.get_authorization (Runtime class dictionary)
- future.moves.urllib.request.CacheFTPHandler - **INHERITS** -> urllib2.FTPHandler (Runtime class __bases__)
- future.moves.urllib.request.CacheFTPHandler - **DECLARES_METHOD** -> future.moves.urllib.request.CacheFTPHandler.clear_cache (Runtime class dictionary)
- future.moves.urllib.request.CacheFTPHandler - **DECLARES_METHOD** -> future.moves.urllib.request.CacheFTPHandler.setMaxConns (Runtime class dictionary)
- future.moves.urllib.request.CacheFTPHandler - **DECLARES_METHOD** -> future.moves.urllib.request.CacheFTPHandler.setTimeout (Runtime class dictionary)
- future.moves.urllib.request.CacheFTPHandler - **DECLARES_METHOD** -> future.moves.urllib.request.CacheFTPHandler.check_cache (Runtime class dictionary)
- future.moves.urllib.request.CacheFTPHandler - **DECLARES_METHOD** -> future.moves.urllib.request.CacheFTPHandler.connect_ftp (Runtime class dictionary)
- future.moves.urllib.request - **IMPORTS** -> mimetools (Runtime module namespace reference)
- future.moves.urllib.request - **IMPORTS** -> random (Runtime module namespace reference)
- future.moves.urllib.request.ProxyDigestAuthHandler - **INHERITS** -> urllib2.BaseHandler (Runtime class __bases__)
- future.moves.urllib.request.ProxyDigestAuthHandler - **INHERITS** -> urllib2.AbstractDigestAuthHandler (Runtime class __bases__)
- future.moves.urllib.request.ProxyDigestAuthHandler - **DECLARES_METHOD** -> future.moves.urllib.request.ProxyDigestAuthHandler.http_error_407 (Runtime class dictionary)
- future.moves.urllib.request.HTTPDigestAuthHandler - **INHERITS** -> urllib2.BaseHandler (Runtime class __bases__)
- future.moves.urllib.request.HTTPDigestAuthHandler - **INHERITS** -> urllib2.AbstractDigestAuthHandler (Runtime class __bases__)
- future.moves.urllib.request.HTTPDigestAuthHandler - **DECLARES_METHOD** -> future.moves.urllib.request.HTTPDigestAuthHandler.http_error_401 (Runtime class dictionary)
- future.moves.urllib.request.Request - **DECLARES_METHOD** -> future.moves.urllib.request.Request.set_proxy (Runtime class dictionary)
- future.moves.urllib.request.Request - **DECLARES_METHOD** -> future.moves.urllib.request.Request.get_host (Runtime class dictionary)
- future.moves.urllib.request.Request - **DECLARES_METHOD** -> future.moves.urllib.request.Request.is_unverifiable (Runtime class dictionary)
- future.moves.urllib.request.Request - **DECLARES_METHOD** -> future.moves.urllib.request.Request.get_data (Runtime class dictionary)
- future.moves.urllib.request.Request - **DECLARES_METHOD** -> future.moves.urllib.request.Request.add_data (Runtime class dictionary)
- future.moves.urllib.request.Request - **DECLARES_METHOD** -> future.moves.urllib.request.Request.header_items (Runtime class dictionary)
- future.moves.urllib.request.Request - **DECLARES_METHOD** -> future.moves.urllib.request.Request.get_header (Runtime class dictionary)
- future.moves.urllib.request.Request - **DECLARES_METHOD** -> future.moves.urllib.request.Request.has_proxy (Runtime class dictionary)
- future.moves.urllib.request.Request - **DECLARES_METHOD** -> future.moves.urllib.request.Request.add_header (Runtime class dictionary)
- future.moves.urllib.request.Request - **DECLARES_METHOD** -> future.moves.urllib.request.Request.get_type (Runtime class dictionary)
- future.moves.urllib.request.Request - **DECLARES_METHOD** -> future.moves.urllib.request.Request.get_selector (Runtime class dictionary)
- future.moves.urllib.request.Request - **DECLARES_METHOD** -> future.moves.urllib.request.Request.get_full_url (Runtime class dictionary)
- future.moves.urllib.request.Request - **DECLARES_METHOD** -> future.moves.urllib.request.Request.add_unredirected_header (Runtime class dictionary)
- future.moves.urllib.request.Request - **DECLARES_METHOD** -> future.moves.urllib.request.Request.get_origin_req_host (Runtime class dictionary)
- future.moves.urllib.request.Request - **DECLARES_METHOD** -> future.moves.urllib.request.Request.has_header (Runtime class dictionary)
- future.moves.urllib.request.Request - **DECLARES_METHOD** -> future.moves.urllib.request.Request.get_method (Runtime class dictionary)
- future.moves.urllib.request.Request - **DECLARES_METHOD** -> future.moves.urllib.request.Request.has_data (Runtime class dictionary)
- future.moves.urllib.request - **IMPORTS** -> sys (Runtime module namespace reference)
- future.moves.urllib.request.HTTPSHandler - **INHERITS** -> urllib2.AbstractHTTPHandler (Runtime class __bases__)
- future.moves.urllib.request.HTTPSHandler - **DECLARES_METHOD** -> future.moves.urllib.request.HTTPSHandler.https_request (Runtime class dictionary)
- future.moves.urllib.request.HTTPSHandler - **DECLARES_METHOD** -> future.moves.urllib.request.HTTPSHandler.https_open (Runtime class dictionary)
- future.moves.urllib.request.OpenerDirector - **DECLARES_METHOD** -> future.moves.urllib.request.OpenerDirector.add_handler (Runtime class dictionary)
- future.moves.urllib.request.OpenerDirector - **DECLARES_METHOD** -> future.moves.urllib.request.OpenerDirector._call_chain (Runtime class dictionary)
- future.moves.urllib.request.OpenerDirector - **DECLARES_METHOD** -> future.moves.urllib.request.OpenerDirector.error (Runtime class dictionary)
- future.moves.urllib.request.OpenerDirector - **DECLARES_METHOD** -> future.moves.urllib.request.OpenerDirector.close (Runtime class dictionary)
- future.moves.urllib.request.OpenerDirector - **DECLARES_METHOD** -> future.moves.urllib.request.OpenerDirector.open (Runtime class dictionary)
- future.moves.urllib.request.OpenerDirector - **DECLARES_METHOD** -> future.moves.urllib.request.OpenerDirector._open (Runtime class dictionary)
- future.moves.urllib.request.HTTPError - **INHERITS** -> urllib2.URLError (Runtime class __bases__)
- future.moves.urllib.request.HTTPError - **INHERITS** -> urllib.addinfourl (Runtime class __bases__)
- future.moves.urllib.request.HTTPError - **DECLARES_METHOD** -> future.moves.urllib.request.HTTPError.info (Runtime class dictionary)
- future.moves.urllib.request.HTTPError - **DECLARES_PROPERTY** -> future.moves.urllib.request.HTTPError.reason (Runtime property descriptor)
- future.moves.urllib.request.HTTPError - **DECLARES_METHOD** -> future.moves.urllib.request.HTTPError._HTTPError__super_init (Runtime class dictionary)
- future.moves.urllib.request.URLError - **INHERITS** -> exceptions.IOError (Runtime class __bases__)
- future.moves.urllib.request.HTTPRedirectHandler - **INHERITS** -> urllib2.BaseHandler (Runtime class __bases__)
- future.moves.urllib.request.HTTPRedirectHandler - **DECLARES_METHOD** -> future.moves.urllib.request.HTTPRedirectHandler.http_error_307 (Runtime class dictionary)
- future.moves.urllib.request.HTTPRedirectHandler - **DECLARES_METHOD** -> future.moves.urllib.request.HTTPRedirectHandler.http_error_302 (Runtime class dictionary)
- future.moves.urllib.request.HTTPRedirectHandler - **DECLARES_METHOD** -> future.moves.urllib.request.HTTPRedirectHandler.http_error_301 (Runtime class dictionary)
- future.moves.urllib.request.HTTPRedirectHandler - **DECLARES_METHOD** -> future.moves.urllib.request.HTTPRedirectHandler.redirect_request (Runtime class dictionary)
- future.moves.urllib.request.HTTPRedirectHandler - **DECLARES_METHOD** -> future.moves.urllib.request.HTTPRedirectHandler.http_error_303 (Runtime class dictionary)
- future.moves.urllib.request - **IMPORTS** -> time (Runtime module namespace reference)
- future.moves.urllib.request.FancyURLopener - **INHERITS** -> urllib.URLopener (Runtime class __bases__)
- future.moves.urllib.request.FancyURLopener - **DECLARES_METHOD** -> future.moves.urllib.request.FancyURLopener.retry_proxy_http_basic_auth (Runtime class dictionary)
- future.moves.urllib.request.FancyURLopener - **DECLARES_METHOD** -> future.moves.urllib.request.FancyURLopener.prompt_user_passwd (Runtime class dictionary)
- future.moves.urllib.request.FancyURLopener - **DECLARES_METHOD** -> future.moves.urllib.request.FancyURLopener.get_user_passwd (Runtime class dictionary)
- future.moves.urllib.request.FancyURLopener - **DECLARES_METHOD** -> future.moves.urllib.request.FancyURLopener.http_error_default (Runtime class dictionary)
- future.moves.urllib.request.FancyURLopener - **DECLARES_METHOD** -> future.moves.urllib.request.FancyURLopener.http_error_401 (Runtime class dictionary)
- future.moves.urllib.request.FancyURLopener - **DECLARES_METHOD** -> future.moves.urllib.request.FancyURLopener.retry_proxy_https_basic_auth (Runtime class dictionary)
- future.moves.urllib.request.FancyURLopener - **DECLARES_METHOD** -> future.moves.urllib.request.FancyURLopener.retry_https_basic_auth (Runtime class dictionary)
- future.moves.urllib.request.FancyURLopener - **DECLARES_METHOD** -> future.moves.urllib.request.FancyURLopener.http_error_407 (Runtime class dictionary)
- future.moves.urllib.request.FancyURLopener - **DECLARES_METHOD** -> future.moves.urllib.request.FancyURLopener.http_error_307 (Runtime class dictionary)
- future.moves.urllib.request.FancyURLopener - **DECLARES_METHOD** -> future.moves.urllib.request.FancyURLopener.redirect_internal (Runtime class dictionary)
- future.moves.urllib.request.FancyURLopener - **DECLARES_METHOD** -> future.moves.urllib.request.FancyURLopener.http_error_303 (Runtime class dictionary)
- future.moves.urllib.request.FancyURLopener - **DECLARES_METHOD** -> future.moves.urllib.request.FancyURLopener.http_error_302 (Runtime class dictionary)
- future.moves.urllib.request.FancyURLopener - **DECLARES_METHOD** -> future.moves.urllib.request.FancyURLopener.http_error_301 (Runtime class dictionary)
- future.moves.urllib.request.FancyURLopener - **DECLARES_METHOD** -> future.moves.urllib.request.FancyURLopener.retry_http_basic_auth (Runtime class dictionary)
- future.moves.urllib.request - **IMPORTS** -> hashlib (Runtime module namespace reference)
- future.moves.urllib.request.HTTPBasicAuthHandler - **INHERITS** -> urllib2.AbstractBasicAuthHandler (Runtime class __bases__)
- future.moves.urllib.request.HTTPBasicAuthHandler - **INHERITS** -> urllib2.BaseHandler (Runtime class __bases__)
- future.moves.urllib.request.HTTPBasicAuthHandler - **DECLARES_METHOD** -> future.moves.urllib.request.HTTPBasicAuthHandler.http_error_401 (Runtime class dictionary)
- future.moves.urllib.request - **IMPORTS** -> socket (Runtime module namespace reference)
- future.moves.urllib.request - **IMPORTS** -> ssl (Runtime module namespace reference)
- future.moves.urllib.request - **IMPORTS** -> bisect (Runtime module namespace reference)
- future.moves.urllib.request.HTTPErrorProcessor - **INHERITS** -> urllib2.BaseHandler (Runtime class __bases__)
- future.moves.urllib.request.HTTPErrorProcessor - **DECLARES_METHOD** -> future.moves.urllib.request.HTTPErrorProcessor.https_response (Runtime class dictionary)
- future.moves.urllib.request.HTTPErrorProcessor - **DECLARES_METHOD** -> future.moves.urllib.request.HTTPErrorProcessor.http_response (Runtime class dictionary)
- future.moves.urllib.request.FTPHandler - **INHERITS** -> urllib2.BaseHandler (Runtime class __bases__)
- future.moves.urllib.request.FTPHandler - **DECLARES_METHOD** -> future.moves.urllib.request.FTPHandler.connect_ftp (Runtime class dictionary)
- future.moves.urllib.request.FTPHandler - **DECLARES_METHOD** -> future.moves.urllib.request.FTPHandler.ftp_open (Runtime class dictionary)
- future.moves.urllib.request.suspend_hooks - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.moves.urllib.request.HTTPHandler - **INHERITS** -> urllib2.AbstractHTTPHandler (Runtime class __bases__)
- future.moves.urllib.request.HTTPHandler - **DECLARES_METHOD** -> future.moves.urllib.request.HTTPHandler.http_request (Runtime class dictionary)
- future.moves.urllib.request.HTTPHandler - **DECLARES_METHOD** -> future.moves.urllib.request.HTTPHandler.http_open (Runtime class dictionary)
- future.moves.urllib.request.ftpwrapper - **DECLARES_METHOD** -> future.moves.urllib.request.ftpwrapper.file_close (Runtime class dictionary)
- future.moves.urllib.request.ftpwrapper - **DECLARES_METHOD** -> future.moves.urllib.request.ftpwrapper.retrfile (Runtime class dictionary)
- future.moves.urllib.request.ftpwrapper - **DECLARES_METHOD** -> future.moves.urllib.request.ftpwrapper.close (Runtime class dictionary)
- future.moves.urllib.request.ftpwrapper - **DECLARES_METHOD** -> future.moves.urllib.request.ftpwrapper.endtransfer (Runtime class dictionary)
- future.moves.urllib.request.ftpwrapper - **DECLARES_METHOD** -> future.moves.urllib.request.ftpwrapper.real_close (Runtime class dictionary)
- future.moves.urllib.request.ftpwrapper - **DECLARES_METHOD** -> future.moves.urllib.request.ftpwrapper.init (Runtime class dictionary)
- future.moves.urllib.request.ProxyBasicAuthHandler - **INHERITS** -> urllib2.AbstractBasicAuthHandler (Runtime class __bases__)
- future.moves.urllib.request.ProxyBasicAuthHandler - **INHERITS** -> urllib2.BaseHandler (Runtime class __bases__)
- future.moves.urllib.request.ProxyBasicAuthHandler - **DECLARES_METHOD** -> future.moves.urllib.request.ProxyBasicAuthHandler.http_error_407 (Runtime class dictionary)
- future.moves.urllib.request - **IMPORTS** -> warnings (Runtime module namespace reference)
- future.moves.urllib.request.AbstractHTTPHandler - **INHERITS** -> urllib2.BaseHandler (Runtime class __bases__)
- future.moves.urllib.request.AbstractHTTPHandler - **DECLARES_METHOD** -> future.moves.urllib.request.AbstractHTTPHandler.set_http_debuglevel (Runtime class dictionary)
- future.moves.urllib.request.AbstractHTTPHandler - **DECLARES_METHOD** -> future.moves.urllib.request.AbstractHTTPHandler.do_open (Runtime class dictionary)
- future.moves.urllib.request.AbstractHTTPHandler - **DECLARES_METHOD** -> future.moves.urllib.request.AbstractHTTPHandler.do_request_ (Runtime class dictionary)
- future.moves.urllib.request - **IMPORTS** -> os (Runtime module namespace reference)
- future.moves.urllib.request.HTTPPasswordMgrWithDefaultRealm - **INHERITS** -> urllib2.HTTPPasswordMgr (Runtime class __bases__)
- future.moves.urllib.request.HTTPPasswordMgrWithDefaultRealm - **DECLARES_METHOD** -> future.moves.urllib.request.HTTPPasswordMgrWithDefaultRealm.find_user_password (Runtime class dictionary)