# helpers.feedparser

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/helpers.feedparser
- **Objects:** 350
- **Updated:** 2026-12-02 11:18:15

## Objects

### helpers.feedparser

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/feedparser.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 152, 
  "attribute_names": [
    "ACCEPTABLE_URI_SCHEMES", 
    "ACCEPT_HEADER", 
    "BeautifulSoup", 
    "CharacterEncodingOverride", 
    "CharacterEncodingUnknown", 
    "EndBracketMatch", 
    "FeedParserDict", 
    "HTTPDefaultErrorHandler", 
    "HTTPDigestAuthHandler", 
    "HTTPRedirectHandler", 
    "NonXMLContentType", 
    "PARSE_MICROFORMATS", 
    "PREFERRED_TIDY_INTERFACES", 
    "PREFERRED_XML_PARSERS", 
    "RESOLVE_RELATIVE_URIS", 
    "Request", 
    "SANITIZE_HTML", 
    "SUPPORTED_VERSIONS", 
    "TIDY_MARKUP", 
    "ThingsNobodyCaresAboutButMe", 
    "USER_AGENT", 
    "UndeclaredNamespace", 
    "_BaseHTMLProcessor", 
    "_EndBracketRegEx", 
    "_FeedParserMixin", 
    "_FeedURLHandler", 
    "_HTMLSanitizer", 
    "_LooseFeedParser", 
    "_MicroformatsParser", 
    "_RelativeURIResolver", 
    "_SGML_AVAILABLE", 
    "_StrictFeedParser", 
    "_StringIO", 
    "_UTF32_AVAILABLE", 
    "_XML_AVAILABLE", 
    "_base64decode", 
    "_build_urllib2_request", 
    "_convert_to_idn", 
    "_cp1252", 
    "_date_handlers", 
    "_getCharacterEncoding", 
    "_greek_date_format_re", 
    "_greek_months", 
    "_greek_wdays", 
    "_hostprog", 
    "_hungarian_date_format_re", 
    "_hungarian_months", 
    "_iso8601_matches", 
    "_iso8601_re", 
    "_iso8601_tmpl", 
    "_korean_am", 
    "_korean_day", 
    "_korean_month", 
    "_korean_nate_date_re", 
    "_korean_onblog_date_re", 
    "_korean_pm", 
    "_korean_year", 
    "_l2bytes", 
    "_makeSafeAbsoluteURI", 
    "_maketrans", 
    "_open_resource", 
    "_parseMicroformats", 
    "_parse_date", 
    "_parse_date_asctime", 
    "_parse_date_greek", 
    "_parse_date_hungarian", 
    "_parse_date_iso8601", 
    "_parse_date_nate", 
    "_parse_date_onblog", 
    "_parse_date_perforce", 
    "_parse_date_rfc822", 
    "_parse_date_w3dtf", 
    "_resolveRelativeURIs", 
    "_rfc822_date", 
    "_rfc822_day", 
    "_rfc822_dayname", 
    "_rfc822_daynames", 
    "_rfc822_hour", 
    "_rfc822_match", 
    "_rfc822_month", 
    "_rfc822_months", 
    "_rfc822_time", 
    "_rfc822_tz", 
    "_rfc822_tznames", 
    "_rfc822_year", 
    "_s2bytes", 
    "_sanitizeHTML", 
    "_splithost", 
    "_splittype", 
    "_splituser", 
    "_stripDoctype", 
    "_toUTF8", 
    "_typeprog", 
    "_urifixer", 
    "_urljoin", 
    "_userprog", 
    "_xmlescape", 
    "absolute_import", 
    "attrfind", 
    "base64", 
    "base64compat", 
    "basestring", 
    "binascii", 
    "build_opener", 
    "cgi", 
    "chardet", 
    "charref", 
    "codecs", 
    "copy", 
    "datetime", 
    "endbracket", 
    "entitydefs", 
    "entityref", 
    "gzip", 
    "incomplete", 
    "interesting", 
    "lfilter", 
    "listitems", 
    "lmap", 
    "name2codepoint", 
    "parse", 
    "re", 
    "registerDateHandler", 
    "rfc822", 
    "sgmllib", 
    "shorttag", 
    "shorttagopen", 
    "starttagopen", 
    "string", 
    "struct", 
    "tagfind", 
    "time", 
    "unichr", 
    "unicode", 
    "urljoin", 
    "urlparse", 
    "urlsplit", 
    "urlunparse", 
    "urlunsplit", 
    "warnings", 
    "xml", 
    "zlib"
  ]
}

### helpers.feedparser.ACCEPT_HEADER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

application/atom+xml,application/rdf+xml,application/rss+xml,application/x-netcdf,application/xml;q=0.9,text/xml;q=0.2,*/*;q=0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### helpers.feedparser.CharacterEncodingOverride

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "helpers.feedparser.ThingsNobodyCaresAboutButMe"
  ]
}

### helpers.feedparser.EndBracketMatch

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "start"
  ], 
  "bases": []
}

### helpers.feedparser.EndBracketMatch.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, n)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.EndBracketMatch"
}

### helpers.feedparser.FeedParserDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "get", 
    "has_key", 
    "keymap", 
    "setdefault"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### helpers.feedparser.FeedParserDict.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.FeedParserDict"
}

### helpers.feedparser.FeedParserDict.has_key

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.FeedParserDict"
}

### helpers.feedparser.FeedParserDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.FeedParserDict"
}

### helpers.feedparser.HTTPDefaultErrorHandler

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

**Additional Topics:** Events and Handlers

### helpers.feedparser.HTTPDefaultErrorHandler.http_error_default

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req, fp, code, msg, hdrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.HTTPDefaultErrorHandler"
}

**Additional Topics:** Events and Handlers

### helpers.feedparser.HTTPDigestAuthHandler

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

**Additional Topics:** Events and Handlers, Security and Validation

### helpers.feedparser.HTTPDigestAuthHandler.http_error_401

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req, fp, code, msg, headers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.HTTPDigestAuthHandler"
}

**Additional Topics:** Events and Handlers, Security and Validation

### helpers.feedparser.HTTPRedirectHandler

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

**Additional Topics:** Events and Handlers

### helpers.feedparser.HTTPRedirectHandler.http_error_301

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req, fp, code, msg, headers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.HTTPRedirectHandler"
}

**Additional Topics:** Events and Handlers

### helpers.feedparser.HTTPRedirectHandler.http_error_302

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req, fp, code, msg, headers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.HTTPRedirectHandler"
}

**Additional Topics:** Events and Handlers

### helpers.feedparser.HTTPRedirectHandler.http_error_303

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req, fp, code, msg, headers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.HTTPRedirectHandler"
}

**Additional Topics:** Events and Handlers

### helpers.feedparser.HTTPRedirectHandler.http_error_307

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req, fp, code, msg, headers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.HTTPRedirectHandler"
}

**Additional Topics:** Events and Handlers

### helpers.feedparser.HTTPRedirectHandler.redirect_request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req, fp, code, msg, headers, newurl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.HTTPRedirectHandler"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Missions and Objectives

### helpers.feedparser.NonXMLContentType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "helpers.feedparser.ThingsNobodyCaresAboutButMe"
  ]
}

### helpers.feedparser.PARSE_MICROFORMATS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### helpers.feedparser.RESOLVE_RELATIVE_URIS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### helpers.feedparser.Request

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

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.feedparser.Request.add_data

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.Request"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.feedparser.Request.add_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, val)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.Request"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.feedparser.Request.add_unredirected_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, val)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.Request"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.feedparser.Request.get_data

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.Request"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.feedparser.Request.get_full_url

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.Request"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.feedparser.Request.get_header

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.Request"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.feedparser.Request.get_host

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.Request"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.feedparser.Request.get_method

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.Request"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.feedparser.Request.get_origin_req_host

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.Request"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.feedparser.Request.get_selector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.Request"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.feedparser.Request.get_type

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.Request"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.feedparser.Request.has_data

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.Request"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.feedparser.Request.has_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, header_name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.Request"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.feedparser.Request.has_proxy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.Request"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.feedparser.Request.header_items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.Request"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.feedparser.Request.is_unverifiable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.Request"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.feedparser.Request.set_proxy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, host, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.Request"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.feedparser.SANITIZE_HTML

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### helpers.feedparser.TIDY_MARKUP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### helpers.feedparser.ThingsNobodyCaresAboutButMe

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### helpers.feedparser.USER_AGENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

UniversalFeedParser/5.1.2 +https://code.google.com/p/feedparser/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### helpers.feedparser.UndeclaredNamespace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### helpers.feedparser._BaseHTMLProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_BaseHTMLProcessor__parse_starttag", 
    "_new_declname_match", 
    "_scan_name", 
    "_shorttag_replace", 
    "bare_ampersand", 
    "convert_charref", 
    "convert_entityref", 
    "elements_no_end_tag", 
    "feed", 
    "goahead", 
    "handle_charref", 
    "handle_comment", 
    "handle_data", 
    "handle_decl", 
    "handle_entityref", 
    "handle_pi", 
    "normalize_attrs", 
    "output", 
    "parse_declaration", 
    "parse_starttag", 
    "reset", 
    "special", 
    "unknown_endtag", 
    "unknown_starttag"
  ], 
  "bases": [
    "sgmllib.SGMLParser"
  ]
}

**Additional Topics:** Platform and System Integration

### helpers.feedparser._BaseHTMLProcessor._BaseHTMLProcessor__parse_starttag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, i)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor"
}

**Additional Topics:** Platform and System Integration

### helpers.feedparser._BaseHTMLProcessor._new_declname_match

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

match(string[, pos[, endpos]]) --> match object or None.
    Matches zero or more characters at the beginning of the string

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor"
}

**Additional Topics:** Platform and System Integration

### helpers.feedparser._BaseHTMLProcessor._scan_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, i, declstartpos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor"
}

**Additional Topics:** Platform and System Integration

### helpers.feedparser._BaseHTMLProcessor._shorttag_replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, match)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor"
}

**Additional Topics:** Platform and System Integration

### helpers.feedparser._BaseHTMLProcessor.convert_charref

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor"
}

**Additional Topics:** Platform and System Integration

### helpers.feedparser._BaseHTMLProcessor.convert_entityref

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Platform and System Integration

### helpers.feedparser._BaseHTMLProcessor.feed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor"
}

**Additional Topics:** Platform and System Integration

### helpers.feedparser._BaseHTMLProcessor.goahead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, end)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor"
}

**Additional Topics:** Platform and System Integration

### helpers.feedparser._BaseHTMLProcessor.handle_charref

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ref)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor"
}

**Additional Topics:** Platform and System Integration

### helpers.feedparser._BaseHTMLProcessor.handle_comment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor"
}

**Additional Topics:** Platform and System Integration

### helpers.feedparser._BaseHTMLProcessor.handle_data

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor"
}

**Additional Topics:** Platform and System Integration

### helpers.feedparser._BaseHTMLProcessor.handle_decl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor"
}

**Additional Topics:** Platform and System Integration

### helpers.feedparser._BaseHTMLProcessor.handle_entityref

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ref)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Platform and System Integration

### helpers.feedparser._BaseHTMLProcessor.handle_pi

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor"
}

**Additional Topics:** Platform and System Integration

### helpers.feedparser._BaseHTMLProcessor.normalize_attrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor"
}

**Additional Topics:** Platform and System Integration

### helpers.feedparser._BaseHTMLProcessor.output

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor"
}

**Additional Topics:** Platform and System Integration

### helpers.feedparser._BaseHTMLProcessor.parse_declaration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, i)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor"
}

**Additional Topics:** Platform and System Integration

### helpers.feedparser._BaseHTMLProcessor.parse_starttag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, i)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor"
}

**Additional Topics:** Platform and System Integration

### helpers.feedparser._BaseHTMLProcessor.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor"
}

**Additional Topics:** Platform and System Integration

### helpers.feedparser._BaseHTMLProcessor.unknown_endtag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor"
}

**Additional Topics:** Platform and System Integration

### helpers.feedparser._BaseHTMLProcessor.unknown_starttag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag, attrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor"
}

**Additional Topics:** Platform and System Integration

### helpers.feedparser._EndBracketRegEx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "search"
  ], 
  "bases": []
}

### helpers.feedparser._EndBracketRegEx.search

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._EndBracketRegEx"
}

### helpers.feedparser._FeedParserMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 205, 
  "attribute_names": [
    "_addTag", 
    "_addXFN", 
    "_cdf_common", 
    "_end_abstract", 
    "_end_author", 
    "_end_body", 
    "_end_category", 
    "_end_channel", 
    "_end_content", 
    "_end_content_encoded", 
    "_end_contributor", 
    "_end_copyright", 
    "_end_created", 
    "_end_creativeCommons_license", 
    "_end_creativecommons_license", 
    "_end_dc_author", 
    "_end_dc_contributor", 
    "_end_dc_creator", 
    "_end_dc_date", 
    "_end_dc_description", 
    "_end_dc_language", 
    "_end_dc_publisher", 
    "_end_dc_rights", 
    "_end_dc_subject", 
    "_end_dc_title", 
    "_end_dcterms_created", 
    "_end_dcterms_issued", 
    "_end_dcterms_modified", 
    "_end_description", 
    "_end_email", 
    "_end_entry", 
    "_end_expirationdate", 
    "_end_feed", 
    "_end_feedburner_browserfriendly", 
    "_end_fullitem", 
    "_end_generator", 
    "_end_guid", 
    "_end_height", 
    "_end_homepage", 
    "_end_id", 
    "_end_image", 
    "_end_info", 
    "_end_issued", 
    "_end_item", 
    "_end_itunes_author", 
    "_end_itunes_block", 
    "_end_itunes_category", 
    "_end_itunes_email", 
    "_end_itunes_explicit", 
    "_end_itunes_keywords", 
    "_end_itunes_name", 
    "_end_itunes_owner", 
    "_end_itunes_subtitle", 
    "_end_itunes_summary", 
    "_end_keywords", 
    "_end_language", 
    "_end_lastbuilddate", 
    "_end_link", 
    "_end_managingeditor", 
    "_end_media_category", 
    "_end_media_player", 
    "_end_media_thumbnail", 
    "_end_media_title", 
    "_end_modified", 
    "_end_name", 
    "_end_newlocation", 
    "_end_pubdate", 
    "_end_published", 
    "_end_rights", 
    "_end_source", 
    "_end_subtitle", 
    "_end_summary", 
    "_end_tagline", 
    "_end_textInput", 
    "_end_textinput", 
    "_end_title", 
    "_end_updated", 
    "_end_uri", 
    "_end_url", 
    "_end_webmaster", 
    "_end_width", 
    "_end_xhtml_body", 
    "_getAttribute", 
    "_getContext", 
    "_isBase64", 
    "_itsAnHrefDamnIt", 
    "_mapToStandardPrefix", 
    "_matchnamespaces", 
    "_normalize_attributes", 
    "_save", 
    "_save_author", 
    "_save_contributor", 
    "_start_abstract", 
    "_start_admin_errorreportsto", 
    "_start_admin_generatoragent", 
    "_start_author", 
    "_start_body", 
    "_start_category", 
    "_start_cc_license", 
    "_start_channel", 
    "_start_cloud", 
    "_start_content", 
    "_start_content_encoded", 
    "_start_contributor", 
    "_start_copyright", 
    "_start_created", 
    "_start_creativeCommons_license", 
    "_start_creativecommons_license", 
    "_start_dc_author", 
    "_start_dc_contributor", 
    "_start_dc_creator", 
    "_start_dc_date", 
    "_start_dc_description", 
    "_start_dc_language", 
    "_start_dc_publisher", 
    "_start_dc_rights", 
    "_start_dc_subject", 
    "_start_dc_title", 
    "_start_dcterms_created", 
    "_start_dcterms_issued", 
    "_start_dcterms_modified", 
    "_start_description", 
    "_start_email", 
    "_start_enclosure", 
    "_start_entry", 
    "_start_expirationdate", 
    "_start_feed", 
    "_start_feedburner_browserfriendly", 
    "_start_fullitem", 
    "_start_generator", 
    "_start_guid", 
    "_start_height", 
    "_start_homepage", 
    "_start_id", 
    "_start_image", 
    "_start_info", 
    "_start_issued", 
    "_start_item", 
    "_start_itunes_author", 
    "_start_itunes_category", 
    "_start_itunes_email", 
    "_start_itunes_image", 
    "_start_itunes_link", 
    "_start_itunes_name", 
    "_start_itunes_owner", 
    "_start_itunes_subtitle", 
    "_start_itunes_summary", 
    "_start_keywords", 
    "_start_language", 
    "_start_lastbuilddate", 
    "_start_link", 
    "_start_managingeditor", 
    "_start_media_category", 
    "_start_media_content", 
    "_start_media_player", 
    "_start_media_thumbnail", 
    "_start_media_title", 
    "_start_modified", 
    "_start_name", 
    "_start_newlocation", 
    "_start_pubdate", 
    "_start_published", 
    "_start_rights", 
    "_start_rss", 
    "_start_source", 
    "_start_subtitle", 
    "_start_summary", 
    "_start_tagline", 
    "_start_textInput", 
    "_start_textinput", 
    "_start_title", 
    "_start_updated", 
    "_start_uri", 
    "_start_url", 
    "_start_webmaster", 
    "_start_width", 
    "_start_xhtml_body", 
    "_sync_author_detail", 
    "can_be_relative_uri", 
    "can_contain_dangerous_markup", 
    "can_contain_relative_uris", 
    "decodeEntities", 
    "handle_charref", 
    "handle_comment", 
    "handle_data", 
    "handle_decl", 
    "handle_entityref", 
    "handle_pi", 
    "html_types", 
    "lookslikehtml", 
    "mapContentType", 
    "namespaces", 
    "parse_declaration", 
    "pop", 
    "popContent", 
    "push", 
    "pushContent", 
    "resolveURI", 
    "strattrs", 
    "trackNamespace", 
    "unknown_endtag", 
    "unknown_starttag"
  ], 
  "bases": []
}

### helpers.feedparser._FeedParserMixin._addTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, term, scheme, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_abstract

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_category

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_content_encoded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_contributor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_copyright

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_created

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_creativecommons_license

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_dc_author

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

**Additional Topics:** Security and Validation

### helpers.feedparser._FeedParserMixin._end_dc_contributor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_dc_creator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_dc_date

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_dc_language

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

**Additional Topics:** Localization and Text

### helpers.feedparser._FeedParserMixin._end_dc_subject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_dc_title

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_dcterms_created

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_dcterms_modified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_description

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_feed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_generator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_guid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_height

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_homepage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_id

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_image

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_issued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_item

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_itunes_author

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

**Additional Topics:** Security and Validation

### helpers.feedparser._FeedParserMixin._end_itunes_category

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_itunes_email

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_itunes_keywords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_itunes_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_itunes_owner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_itunes_subtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_itunes_summary

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_language

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

**Additional Topics:** Localization and Text

### helpers.feedparser._FeedParserMixin._end_link

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_media_category

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_media_player

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_media_thumbnail

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_modified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_newlocation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_published

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_subtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_tagline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_textInput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

**Additional Topics:** Controls and Input, Localization and Text

### helpers.feedparser._FeedParserMixin._end_title

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_updated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_uri

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_url

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_webmaster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_width

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._end_xhtml_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._getAttribute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

**Additional Topics:** XML and Game Configuration

### helpers.feedparser._FeedParserMixin._isBase64

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD, contentparams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._itsAnHrefDamnIt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._mapToStandardPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._normalize_attributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, kv)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

**Additional Topics:** XML and Game Configuration

### helpers.feedparser._FeedParserMixin._save_author

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

**Additional Topics:** Security and Validation

### helpers.feedparser._FeedParserMixin._save_contributor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_admin_generatoragent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_author

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

**Additional Topics:** Security and Validation

### helpers.feedparser._FeedParserMixin._start_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_channel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_content

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_content_encoded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_contributor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_created

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_creativeCommons_license

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_creativecommons_license

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_dc_creator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_dc_date

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_dc_description

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_dc_language

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

**Additional Topics:** Localization and Text

### helpers.feedparser._FeedParserMixin._start_dc_rights

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_dc_subject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_dcterms_modified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_email

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_entry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_expirationdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_feed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_feedburner_browserfriendly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

**Additional Topics:** Social Features and Communication

### helpers.feedparser._FeedParserMixin._start_fullitem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_generator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_id

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_image

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_item

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_itunes_author

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

**Additional Topics:** Security and Validation

### helpers.feedparser._FeedParserMixin._start_itunes_image

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_itunes_link

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_itunes_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_keywords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_language

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

**Additional Topics:** Localization and Text

### helpers.feedparser._FeedParserMixin._start_lastbuilddate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_link

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_managingeditor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_media_content

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_media_player

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_modified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_newlocation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_pubdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_rss

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_subtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_summary

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_updated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_uri

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_url

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_webmaster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_width

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._start_xhtml_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrsD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin._sync_author_detail

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

**Additional Topics:** Client-Server Communication, Security and Validation

### helpers.feedparser._FeedParserMixin.handle_charref

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ref)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin.handle_data

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin.handle_decl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin.handle_pi

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin.lookslikehtml

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin.parse_declaration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, i)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin.popContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin.pushContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag, attrsD, defaultContentType, expectingText)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedParserMixin.resolveURI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uri)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedParserMixin"
}

### helpers.feedparser._FeedURLHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "http_error_300", 
    "http_error_301", 
    "http_error_302", 
    "http_error_303", 
    "http_error_307", 
    "http_error_401", 
    "http_error_default"
  ], 
  "bases": [
    "urllib2.HTTPDigestAuthHandler", 
    "urllib2.HTTPRedirectHandler", 
    "urllib2.HTTPDefaultErrorHandler"
  ]
}

**Additional Topics:** Events and Handlers

### helpers.feedparser._FeedURLHandler.http_error_300

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req, fp, code, msg, hdrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedURLHandler"
}

**Additional Topics:** Events and Handlers

### helpers.feedparser._FeedURLHandler.http_error_301

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req, fp, code, msg, hdrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedURLHandler"
}

**Additional Topics:** Events and Handlers

### helpers.feedparser._FeedURLHandler.http_error_302

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req, fp, code, msg, hdrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedURLHandler"
}

**Additional Topics:** Events and Handlers

### helpers.feedparser._FeedURLHandler.http_error_303

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req, fp, code, msg, hdrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedURLHandler"
}

**Additional Topics:** Events and Handlers

### helpers.feedparser._FeedURLHandler.http_error_307

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req, fp, code, msg, hdrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedURLHandler"
}

**Additional Topics:** Events and Handlers

### helpers.feedparser._FeedURLHandler.http_error_401

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req, fp, code, msg, headers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedURLHandler"
}

**Additional Topics:** Events and Handlers

### helpers.feedparser._FeedURLHandler.http_error_default

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req, fp, code, msg, headers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._FeedURLHandler"
}

**Additional Topics:** Events and Handlers

### helpers.feedparser._HTMLSanitizer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "acceptable_attributes", 
    "acceptable_css_keywords", 
    "acceptable_css_properties", 
    "acceptable_elements", 
    "acceptable_svg_properties", 
    "handle_data", 
    "handle_decl", 
    "handle_pi", 
    "mathml_attributes", 
    "mathml_elements", 
    "parse_comment", 
    "reset", 
    "sanitize_style", 
    "svg_attr_map", 
    "svg_attributes", 
    "svg_elem_map", 
    "svg_elements", 
    "unacceptable_elements_with_end_tag", 
    "unknown_endtag", 
    "unknown_starttag", 
    "valid_css_values"
  ], 
  "bases": [
    "helpers.feedparser._BaseHTMLProcessor"
  ]
}

### helpers.feedparser._HTMLSanitizer.handle_data

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._HTMLSanitizer"
}

### helpers.feedparser._HTMLSanitizer.handle_decl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._HTMLSanitizer"
}

### helpers.feedparser._HTMLSanitizer.handle_pi

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._HTMLSanitizer"
}

### helpers.feedparser._HTMLSanitizer.parse_comment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._HTMLSanitizer"
}

### helpers.feedparser._HTMLSanitizer.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._HTMLSanitizer"
}

### helpers.feedparser._HTMLSanitizer.sanitize_style

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._HTMLSanitizer"
}

**Additional Topics:** Vehicle Customization

### helpers.feedparser._HTMLSanitizer.unknown_endtag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._HTMLSanitizer"
}

### helpers.feedparser._HTMLSanitizer.unknown_starttag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag, attrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._HTMLSanitizer"
}

### helpers.feedparser._LooseFeedParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "decodeEntities", 
    "strattrs"
  ], 
  "bases": [
    "helpers.feedparser._FeedParserMixin", 
    "helpers.feedparser._BaseHTMLProcessor"
  ]
}

### helpers.feedparser._LooseFeedParser.decodeEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, element, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._LooseFeedParser"
}

### helpers.feedparser._LooseFeedParser.strattrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._LooseFeedParser"
}

### helpers.feedparser._MicroformatsParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "DATE", 
    "EMAIL", 
    "NODE", 
    "STRING", 
    "URI", 
    "findEnclosures", 
    "findTags", 
    "findVCards", 
    "findXFN", 
    "getPropertyValue", 
    "isProbablyDownloadable", 
    "known_binary_extensions", 
    "known_xfn_relationships", 
    "normalize", 
    "toISO8601", 
    "unique", 
    "vcardEscape", 
    "vcardFold"
  ], 
  "bases": []
}

### helpers.feedparser._MicroformatsParser.findEnclosures

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._MicroformatsParser"
}

### helpers.feedparser._MicroformatsParser.findTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._MicroformatsParser"
}

### helpers.feedparser._MicroformatsParser.findVCards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._MicroformatsParser"
}

### helpers.feedparser._MicroformatsParser.findXFN

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._MicroformatsParser"
}

### helpers.feedparser._MicroformatsParser.getPropertyValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._MicroformatsParser"
}

### helpers.feedparser._MicroformatsParser.isProbablyDownloadable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, elm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._MicroformatsParser"
}

### helpers.feedparser._MicroformatsParser.normalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, s)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._MicroformatsParser"
}

### helpers.feedparser._MicroformatsParser.toISO8601

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._MicroformatsParser"
}

### helpers.feedparser._MicroformatsParser.unique

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._MicroformatsParser"
}

### helpers.feedparser._MicroformatsParser.vcardEscape

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, s)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._MicroformatsParser"
}

### helpers.feedparser._MicroformatsParser.vcardFold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, s)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._MicroformatsParser"
}

### helpers.feedparser._RelativeURIResolver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "relative_uris", 
    "resolveURI", 
    "unknown_starttag"
  ], 
  "bases": [
    "helpers.feedparser._BaseHTMLProcessor"
  ]
}

### helpers.feedparser._RelativeURIResolver.resolveURI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uri)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._RelativeURIResolver"
}

### helpers.feedparser._RelativeURIResolver.unknown_starttag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag, attrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._RelativeURIResolver"
}

### helpers.feedparser._SGML_AVAILABLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### helpers.feedparser._StrictFeedParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "characters", 
    "endElementNS", 
    "error", 
    "fatalError", 
    "startElementNS", 
    "startPrefixMapping", 
    "warning"
  ], 
  "bases": [
    "helpers.feedparser._FeedParserMixin", 
    "xml.sax.handler.ContentHandler"
  ]
}

### helpers.feedparser._StrictFeedParser.characters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._StrictFeedParser"
}

### helpers.feedparser._StrictFeedParser.endElementNS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, qname)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._StrictFeedParser"
}

### helpers.feedparser._StrictFeedParser.error

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, exc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._StrictFeedParser"
}

### helpers.feedparser._StrictFeedParser.fatalError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, exc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._StrictFeedParser"
}

### helpers.feedparser._StrictFeedParser.startElementNS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, qname, attrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._StrictFeedParser"
}

### helpers.feedparser._StrictFeedParser.startPrefixMapping

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefix, uri)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._StrictFeedParser"
}

### helpers.feedparser._StrictFeedParser.warning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, exc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._StrictFeedParser"
}

**Additional Topics:** Logging and Diagnostics

### helpers.feedparser._StringIO

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

BytesIO([buffer]) -> object

Create a buffered I/O implementation using an in-memory bytes
buffer, ready for reading and writing.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "close", 
    "closed", 
    "flush", 
    "getvalue", 
    "isatty", 
    "next", 
    "read", 
    "read1", 
    "readable", 
    "readinto", 
    "readline", 
    "readlines", 
    "seek", 
    "seekable", 
    "tell", 
    "truncate", 
    "writable", 
    "write", 
    "writelines"
  ], 
  "bases": [
    "_io._BufferedIOBase"
  ]
}

### helpers.feedparser._StringIO.close

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

close() -> None.  Disable all I/O operations.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._StringIO"
}

**Additional Topics:** Missions and Objectives

### helpers.feedparser._StringIO.flush

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flush() -> None.  Does nothing.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._StringIO"
}

### helpers.feedparser._StringIO.getvalue

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getvalue() -> bytes.

Retrieve the entire contents of the BytesIO object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._StringIO"
}

### helpers.feedparser._StringIO.isatty

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isatty() -> False.

Always returns False since BytesIO objects are not connected
to a tty-like device.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._StringIO"
}

### helpers.feedparser._StringIO.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._StringIO"
}

### helpers.feedparser._StringIO.read

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

read([size]) -> read at most size bytes, returned as a string.

If the size argument is negative, read until EOF is reached.
Return an empty string at EOF.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._StringIO"
}

### helpers.feedparser._StringIO.read1

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

read1(size) -> read at most size bytes, returned as a string.

If the size argument is negative or omitted, read until EOF is reached.
Return an empty string at EOF.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._StringIO"
}

### helpers.feedparser._StringIO.readable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readable() -> bool. Returns True if the IO object can be read.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._StringIO"
}

### helpers.feedparser._StringIO.readinto

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readinto(b) -> int.  Read up to len(b) bytes into b.

Returns number of bytes read (0 for EOF), or None if the object
is set not to block and has no data to read.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._StringIO"
}

### helpers.feedparser._StringIO.readline

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readline([size]) -> next line from the file, as a string.

Retain newline.  A non-negative size argument limits the maximum
number of bytes to return (an incomplete line may be returned then).
Return an empty string at EOF.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._StringIO"
}

### helpers.feedparser._StringIO.readlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readlines([size]) -> list of strings, each a line from the file.

Call readline() repeatedly and return a list of the lines so read.
The optional size argument, if given, is an approximate bound on the
total number of bytes in the lines returned.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._StringIO"
}

**Additional Topics:** Client-Server Communication

### helpers.feedparser._StringIO.seek

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

seek(pos[, whence]) -> int.  Change stream position.

Seek to byte offset pos relative to position indicated by whence:
     0  Start of stream (the default).  pos should be >= 0;
     1  Current position - pos may be negative;
     2  End of stream - pos usually negative.
Returns the new absolute position.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._StringIO"
}

### helpers.feedparser._StringIO.seekable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

seekable() -> bool. Returns True if the IO object can be seeked.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._StringIO"
}

### helpers.feedparser._StringIO.tell

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tell() -> current file position, an integer

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._StringIO"
}

### helpers.feedparser._StringIO.truncate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

truncate([size]) -> int.  Truncate the file to at most size bytes.

Size defaults to the current file position, as returned by tell().
The current file position is unchanged.  Returns the new size.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._StringIO"
}

### helpers.feedparser._StringIO.writable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writable() -> bool. Returns True if the IO object can be written.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._StringIO"
}

### helpers.feedparser._StringIO.write

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

write(bytes) -> int.  Write bytes to file.

Return the number of bytes written.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._StringIO"
}

### helpers.feedparser._StringIO.writelines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writelines(sequence_of_strings) -> None.  Write strings to the file.

Note that newlines are not added.  The sequence can be any iterable
object producing strings. This is equivalent to calling write() for
each string.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser._StringIO"
}

**Additional Topics:** Client-Server Communication

### helpers.feedparser._XML_AVAILABLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### helpers.feedparser._base64decode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.feedparser._build_urllib2_request

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url, agent, etag, modified, referrer, auth, request_headers)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.feedparser._convert_to_idn

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.feedparser._getCharacterEncoding

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (http_headers, xml_data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.feedparser._l2bytes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (l)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.feedparser._makeSafeAbsoluteURI

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.feedparser._maketrans

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

maketrans(frm, to) -> string

Return a translation table (a string of 256 bytes long)
suitable for use in string.translate.  The strings frm and to
must be of the same length.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### helpers.feedparser._open_resource

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url_file_stream_or_string, etag, modified, agent, referrer, handlers, request_headers)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### helpers.feedparser._parseMicroformats

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (htmlSource, baseURI, encoding)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.feedparser._parse_date

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dateString)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.feedparser._parse_date_asctime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dt)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.feedparser._parse_date_hungarian

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dateString)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.feedparser._parse_date_iso8601

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dateString)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.feedparser._parse_date_nate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dateString)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.feedparser._parse_date_onblog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dateString)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.feedparser._parse_date_rfc822

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dt)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.feedparser._parse_date_w3dtf

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dateString)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.feedparser._resolveRelativeURIs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (htmlSource, baseURI, encoding, _type)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.feedparser._rfc822_date

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

(?P<day> *\d{1,2}) (?P<month>jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)(?:[a-z]*,?) (?P<year>(?:\d{2})?\d{2})

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### helpers.feedparser._rfc822_day

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

(?P<day> *\d{1,2})

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### helpers.feedparser._rfc822_dayname

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

(?P<dayname>mon|tue|wed|thu|fri|sat|sun)

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### helpers.feedparser._rfc822_hour

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

(?P<hour>\d{2}):(?P<minute>\d{2})(?::(?P<second>\d{2}))?

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### helpers.feedparser._rfc822_match

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

match(string[, pos[, endpos]]) --> match object or None.
    Matches zero or more characters at the beginning of the string

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.feedparser._rfc822_month

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

(?P<month>jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)(?:[a-z]*,?)

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### helpers.feedparser._rfc822_time

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

(?P<hour>\d{2}):(?P<minute>\d{2})(?::(?P<second>\d{2}))? (?:etc/)?(?P<tz>ut|gmt(?:[+-]\d{2}:\d{2})?|[aecmp][sd]?t|[zamny]|[+-]\d{4})

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### helpers.feedparser._rfc822_tz

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

(?P<tz>ut|gmt(?:[+-]\d{2}:\d{2})?|[aecmp][sd]?t|[zamny]|[+-]\d{4})

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### helpers.feedparser._rfc822_year

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

(?P<year>(?:\d{2})?\d{2})

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### helpers.feedparser._s2bytes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.feedparser._sanitizeHTML

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (htmlSource, encoding, _type)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.feedparser._splittype

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.feedparser._splituser

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (host)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.feedparser._stripDoctype

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.feedparser._toUTF8

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data, encoding)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### helpers.feedparser._urljoin

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (base, uri)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.feedparser._xmlescape

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.feedparser.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text

### helpers.feedparser.build_opener

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*handlers)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.feedparser.chardet

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### helpers.feedparser.lfilter

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.feedparser.listitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.feedparser.lmap

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Maps and Environment

### helpers.feedparser.parse

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.feedparser.registerDateHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers

### helpers.feedparser.unichr

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

unichr(i) -> Unicode character

Return a Unicode string of one character with ordinal i; 0 <= i <= 0x10ffff.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdecimal", 
    "isdigit", 
    "islower", 
    "isnumeric", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode._formatter_field_name_split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode._formatter_parser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.capitalize() -> unicode

Return a capitalized version of S, i.e. make the first character
have upper case and the rest lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.center(width[, fillchar]) -> unicode

Return S centered in a Unicode string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.count(sub[, start[, end]]) -> int

Return the number of non-overlapping occurrences of substring sub in
Unicode string S[start:end].  Optional arguments start and end are
interpreted as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.decode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.decode([encoding[,errors]]) -> string or unicode

Decodes S using the codec registered for encoding. encoding defaults
to the default encoding. errors may be given to set a different error
handling scheme. Default is 'strict' meaning that encoding errors raise
a UnicodeDecodeError. Other possible values are 'ignore' and 'replace'
as well as any other name registered with codecs.register_error that is
able to handle UnicodeDecodeErrors.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.encode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.encode([encoding[,errors]]) -> string or unicode

Encodes S using the codec registered for encoding. encoding defaults
to the default encoding. errors may be given to set a different error
handling scheme. Default is 'strict' meaning that encoding errors raise
a UnicodeEncodeError. Other possible values are 'ignore', 'replace' and
'xmlcharrefreplace' as well as any other name registered with
codecs.register_error that can handle UnicodeEncodeErrors.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.endswith

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.endswith(suffix[, start[, end]]) -> bool

Return True if S ends with the specified suffix, False otherwise.
With optional start, test S beginning at that position.
With optional end, stop comparing S at that position.
suffix can also be a tuple of strings to try.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.expandtabs([tabsize]) -> unicode

Return a copy of S where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.find

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.find(sub [,start [,end]]) -> int

Return the lowest index in S where substring sub is found,
such that sub is contained within S[start:end].  Optional
arguments start and end are interpreted as in slice notation.

Return -1 on failure.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.format

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.format(*args, **kwargs) -> unicode

Return a formatted version of S, using substitutions from args and kwargs.
The substitutions are identified by braces ('{' and '}').

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.index(sub [,start [,end]]) -> int

Like S.find() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalnum() -> bool

Return True if all characters in S are alphanumeric
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalpha() -> bool

Return True if all characters in S are alphabetic
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.isdecimal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdecimal() -> bool

Return True if there are only decimal characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdigit() -> bool

Return True if all characters in S are digits
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.islower() -> bool

Return True if all cased characters in S are lowercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.isnumeric

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isnumeric() -> bool

Return True if there are only numeric characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isspace() -> bool

Return True if all characters in S are whitespace
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.istitle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.istitle() -> bool

Return True if S is a titlecased string and there is at least one
character in S, i.e. upper- and titlecase characters may only
follow uncased characters and lowercase characters only cased ones.
Return False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isupper() -> bool

Return True if all cased characters in S are uppercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> unicode

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.ljust(width[, fillchar]) -> int

Return S left-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lower() -> unicode

Return a copy of the string S converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lstrip([chars]) -> unicode

Return a copy of the string S with leading whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.partition(sep) -> (head, sep, tail)

Search for the separator sep in S, and return the part before it,
the separator itself, and the part after it.  If the separator is not
found, return S and two empty strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.replace(old, new[, count]) -> unicode

Return a copy of S with all occurrences of substring
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.rfind

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rfind(sub [,start [,end]]) -> int

Return the highest index in S where substring sub is found,
such that sub is contained within S[start:end].  Optional
arguments start and end are interpreted as in slice notation.

Return -1 on failure.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rindex(sub [,start [,end]]) -> int

Like S.rfind() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rjust(width[, fillchar]) -> unicode

Return S right-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rpartition(sep) -> (head, sep, tail)

Search for the separator sep in S, starting at the end of S, and return
the part before it, the separator itself, and the part after it.  If the
separator is not found, return two empty strings and S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.rsplit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rsplit([sep [,maxsplit]]) -> list of strings

Return a list of the words in S, using sep as the
delimiter string, starting at the end of the string and
working to the front.  If maxsplit is given, at most maxsplit
splits are done. If sep is not specified, any whitespace string
is a separator.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rstrip([chars]) -> unicode

Return a copy of the string S with trailing whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.split

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.split([sep [,maxsplit]]) -> list of strings

Return a list of the words in S, using sep as the
delimiter string.  If maxsplit is given, at most maxsplit
splits are done. If sep is not specified or is None, any
whitespace string is a separator and empty strings are
removed from the result.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.splitlines(keepends=False) -> list of strings

Return a list of the lines in S, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.startswith

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.startswith(prefix[, start[, end]]) -> bool

Return True if S starts with the specified prefix, False otherwise.
With optional start, test S beginning at that position.
With optional end, stop comparing S at that position.
prefix can also be a tuple of strings to try.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.strip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.strip([chars]) -> unicode

Return a copy of the string S with leading and trailing
whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.swapcase() -> unicode

Return a copy of S with uppercase characters converted to lowercase
and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.title() -> unicode

Return a titlecased version of S, i.e. words start with title case
characters, all remaining cased characters have lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.translate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.translate(table) -> unicode

Return a copy of the string S, where all characters have been mapped
through the given translation table, which must be a mapping of
Unicode ordinals to Unicode ordinals, Unicode strings or None.
Unmapped characters are left untouched. Characters mapped to None
are deleted.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.upper() -> unicode

Return a copy of S converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.unicode.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.zfill(width) -> unicode

Pad a numeric string S with zeros on the left, to fill a field
of the specified width. The string S is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.feedparser.unicode"
}

**Additional Topics:** Localization and Text

### helpers.feedparser.urljoin

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.feedparser.urlsplit

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.feedparser.urlunparse

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.feedparser.urlunsplit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- helpers.feedparser.HTTPDefaultErrorHandler - **INHERITS** -> urllib2.BaseHandler (Runtime class __bases__)
- helpers.feedparser.HTTPDefaultErrorHandler - **DECLARES_METHOD** -> helpers.feedparser.HTTPDefaultErrorHandler.http_error_default (Runtime class dictionary)
- helpers.feedparser - **IMPORTS** -> copy (Runtime module namespace reference)
- helpers.feedparser.HTTPRedirectHandler - **INHERITS** -> urllib2.BaseHandler (Runtime class __bases__)
- helpers.feedparser.HTTPRedirectHandler - **DECLARES_METHOD** -> helpers.feedparser.HTTPRedirectHandler.http_error_307 (Runtime class dictionary)
- helpers.feedparser.HTTPRedirectHandler - **DECLARES_METHOD** -> helpers.feedparser.HTTPRedirectHandler.http_error_302 (Runtime class dictionary)
- helpers.feedparser.HTTPRedirectHandler - **DECLARES_METHOD** -> helpers.feedparser.HTTPRedirectHandler.http_error_301 (Runtime class dictionary)
- helpers.feedparser.HTTPRedirectHandler - **DECLARES_METHOD** -> helpers.feedparser.HTTPRedirectHandler.redirect_request (Runtime class dictionary)
- helpers.feedparser.HTTPRedirectHandler - **DECLARES_METHOD** -> helpers.feedparser.HTTPRedirectHandler.http_error_303 (Runtime class dictionary)
- helpers.feedparser.unicode - **INHERITS** -> __builtin__.basestring (Runtime class __bases__)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.upper (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.isnumeric (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.startswith (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.lstrip (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.rpartition (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.replace (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.isdigit (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.endswith (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.splitlines (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.expandtabs (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.strip (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.ljust (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.isdecimal (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.rjust (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.isalnum (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.rindex (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.capitalize (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.format (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.find (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.decode (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.isalpha (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.split (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.rstrip (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode._formatter_parser (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.translate (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.istitle (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.index (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.swapcase (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.islower (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.zfill (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.rsplit (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.encode (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.count (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.lower (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.join (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.center (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.partition (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.rfind (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.isspace (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode._formatter_field_name_split (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.title (Runtime class dictionary)
- helpers.feedparser.unicode - **DECLARES_METHOD** -> helpers.feedparser.unicode.isupper (Runtime class dictionary)
- helpers.feedparser.FeedParserDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- helpers.feedparser.FeedParserDict - **DECLARES_METHOD** -> helpers.feedparser.FeedParserDict.setdefault (Runtime class dictionary)
- helpers.feedparser.FeedParserDict - **DECLARES_METHOD** -> helpers.feedparser.FeedParserDict.get (Runtime class dictionary)
- helpers.feedparser.FeedParserDict - **DECLARES_METHOD** -> helpers.feedparser.FeedParserDict.has_key (Runtime class dictionary)
- helpers.feedparser.ThingsNobodyCaresAboutButMe - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- helpers.feedparser - **IMPORTS** -> xml (Runtime module namespace reference)
- helpers.feedparser - **IMPORTS** -> sgmllib (Runtime module namespace reference)
- helpers.feedparser.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.feedparser.EndBracketMatch - **DECLARES_METHOD** -> helpers.feedparser.EndBracketMatch.start (Runtime class dictionary)
- helpers.feedparser - **IMPORTS** -> base64 (Runtime module namespace reference)
- helpers.feedparser - **IMPORTS** -> binascii (Runtime module namespace reference)
- helpers.feedparser._FeedURLHandler - **INHERITS** -> urllib2.HTTPDigestAuthHandler (Runtime class __bases__)
- helpers.feedparser._FeedURLHandler - **INHERITS** -> urllib2.HTTPRedirectHandler (Runtime class __bases__)
- helpers.feedparser._FeedURLHandler - **INHERITS** -> urllib2.HTTPDefaultErrorHandler (Runtime class __bases__)
- helpers.feedparser._FeedURLHandler - **DECLARES_METHOD** -> helpers.feedparser._FeedURLHandler.http_error_307 (Runtime class dictionary)
- helpers.feedparser._FeedURLHandler - **DECLARES_METHOD** -> helpers.feedparser._FeedURLHandler.http_error_303 (Runtime class dictionary)
- helpers.feedparser._FeedURLHandler - **DECLARES_METHOD** -> helpers.feedparser._FeedURLHandler.http_error_302 (Runtime class dictionary)
- helpers.feedparser._FeedURLHandler - **DECLARES_METHOD** -> helpers.feedparser._FeedURLHandler.http_error_301 (Runtime class dictionary)
- helpers.feedparser._FeedURLHandler - **DECLARES_METHOD** -> helpers.feedparser._FeedURLHandler.http_error_default (Runtime class dictionary)
- helpers.feedparser._FeedURLHandler - **DECLARES_METHOD** -> helpers.feedparser._FeedURLHandler.http_error_401 (Runtime class dictionary)
- helpers.feedparser._FeedURLHandler - **DECLARES_METHOD** -> helpers.feedparser._FeedURLHandler.http_error_300 (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor - **INHERITS** -> sgmllib.SGMLParser (Runtime class __bases__)
- helpers.feedparser._BaseHTMLProcessor - **DECLARES_METHOD** -> helpers.feedparser._BaseHTMLProcessor._scan_name (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor - **DECLARES_METHOD** -> helpers.feedparser._BaseHTMLProcessor.unknown_starttag (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor - **DECLARES_METHOD** -> helpers.feedparser._BaseHTMLProcessor.normalize_attrs (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor - **DECLARES_METHOD** -> helpers.feedparser._BaseHTMLProcessor.handle_charref (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor - **DECLARES_METHOD** -> helpers.feedparser._BaseHTMLProcessor._new_declname_match (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor - **DECLARES_METHOD** -> helpers.feedparser._BaseHTMLProcessor.parse_starttag (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor - **DECLARES_METHOD** -> helpers.feedparser._BaseHTMLProcessor._shorttag_replace (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor - **DECLARES_METHOD** -> helpers.feedparser._BaseHTMLProcessor.handle_pi (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor - **DECLARES_METHOD** -> helpers.feedparser._BaseHTMLProcessor.handle_entityref (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor - **DECLARES_METHOD** -> helpers.feedparser._BaseHTMLProcessor.convert_charref (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor - **DECLARES_METHOD** -> helpers.feedparser._BaseHTMLProcessor.handle_comment (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor - **DECLARES_METHOD** -> helpers.feedparser._BaseHTMLProcessor.convert_entityref (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor - **DECLARES_METHOD** -> helpers.feedparser._BaseHTMLProcessor.feed (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor - **DECLARES_METHOD** -> helpers.feedparser._BaseHTMLProcessor.reset (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor - **DECLARES_METHOD** -> helpers.feedparser._BaseHTMLProcessor._BaseHTMLProcessor__parse_starttag (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor - **DECLARES_METHOD** -> helpers.feedparser._BaseHTMLProcessor.goahead (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor - **DECLARES_METHOD** -> helpers.feedparser._BaseHTMLProcessor.parse_declaration (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor - **DECLARES_METHOD** -> helpers.feedparser._BaseHTMLProcessor.unknown_endtag (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor - **DECLARES_METHOD** -> helpers.feedparser._BaseHTMLProcessor.handle_decl (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor - **DECLARES_METHOD** -> helpers.feedparser._BaseHTMLProcessor.output (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor - **DECLARES_METHOD** -> helpers.feedparser._BaseHTMLProcessor.handle_data (Runtime class dictionary)
- helpers.feedparser - **IMPORTS** -> datetime (Runtime module namespace reference)
- helpers.feedparser._RelativeURIResolver - **INHERITS** -> helpers.feedparser._BaseHTMLProcessor (Runtime class __bases__)
- helpers.feedparser._RelativeURIResolver - **DECLARES_METHOD** -> helpers.feedparser._RelativeURIResolver.resolveURI (Runtime class dictionary)
- helpers.feedparser._RelativeURIResolver - **DECLARES_METHOD** -> helpers.feedparser._RelativeURIResolver.unknown_starttag (Runtime class dictionary)
- helpers.feedparser.NonXMLContentType - **INHERITS** -> helpers.feedparser.ThingsNobodyCaresAboutButMe (Runtime class __bases__)
- helpers.feedparser - **IMPORTS** -> zlib (Runtime module namespace reference)
- helpers.feedparser._StrictFeedParser - **INHERITS** -> helpers.feedparser._FeedParserMixin (Runtime class __bases__)
- helpers.feedparser._StrictFeedParser - **INHERITS** -> xml.sax.handler.ContentHandler (Runtime class __bases__)
- helpers.feedparser._StrictFeedParser - **DECLARES_METHOD** -> helpers.feedparser._StrictFeedParser.startPrefixMapping (Runtime class dictionary)
- helpers.feedparser._StrictFeedParser - **DECLARES_METHOD** -> helpers.feedparser._StrictFeedParser.startElementNS (Runtime class dictionary)
- helpers.feedparser._StrictFeedParser - **DECLARES_METHOD** -> helpers.feedparser._StrictFeedParser.endElementNS (Runtime class dictionary)
- helpers.feedparser._StrictFeedParser - **DECLARES_METHOD** -> helpers.feedparser._StrictFeedParser.fatalError (Runtime class dictionary)
- helpers.feedparser._StrictFeedParser - **DECLARES_METHOD** -> helpers.feedparser._StrictFeedParser.characters (Runtime class dictionary)
- helpers.feedparser._StrictFeedParser - **DECLARES_METHOD** -> helpers.feedparser._StrictFeedParser.error (Runtime class dictionary)
- helpers.feedparser._StrictFeedParser - **DECLARES_METHOD** -> helpers.feedparser._StrictFeedParser.warning (Runtime class dictionary)
- helpers.feedparser.HTTPDigestAuthHandler - **INHERITS** -> urllib2.BaseHandler (Runtime class __bases__)
- helpers.feedparser.HTTPDigestAuthHandler - **INHERITS** -> urllib2.AbstractDigestAuthHandler (Runtime class __bases__)
- helpers.feedparser.HTTPDigestAuthHandler - **DECLARES_METHOD** -> helpers.feedparser.HTTPDigestAuthHandler.http_error_401 (Runtime class dictionary)
- helpers.feedparser._StringIO - **INHERITS** -> _io._BufferedIOBase (Runtime class __bases__)
- helpers.feedparser._StringIO - **DECLARES_METHOD** -> helpers.feedparser._StringIO.isatty (Runtime class dictionary)
- helpers.feedparser._StringIO - **DECLARES_METHOD** -> helpers.feedparser._StringIO.truncate (Runtime class dictionary)
- helpers.feedparser._StringIO - **DECLARES_METHOD** -> helpers.feedparser._StringIO.read (Runtime class dictionary)
- helpers.feedparser._StringIO - **DECLARES_METHOD** -> helpers.feedparser._StringIO.readlines (Runtime class dictionary)
- helpers.feedparser._StringIO - **DECLARES_METHOD** -> helpers.feedparser._StringIO.getvalue (Runtime class dictionary)
- helpers.feedparser._StringIO - **DECLARES_METHOD** -> helpers.feedparser._StringIO.writable (Runtime class dictionary)
- helpers.feedparser._StringIO - **DECLARES_METHOD** -> helpers.feedparser._StringIO.flush (Runtime class dictionary)
- helpers.feedparser._StringIO - **DECLARES_METHOD** -> helpers.feedparser._StringIO.seekable (Runtime class dictionary)
- helpers.feedparser._StringIO - **DECLARES_METHOD** -> helpers.feedparser._StringIO.close (Runtime class dictionary)
- helpers.feedparser._StringIO - **DECLARES_METHOD** -> helpers.feedparser._StringIO.seek (Runtime class dictionary)
- helpers.feedparser._StringIO - **DECLARES_METHOD** -> helpers.feedparser._StringIO.readline (Runtime class dictionary)
- helpers.feedparser._StringIO - **DECLARES_METHOD** -> helpers.feedparser._StringIO.read1 (Runtime class dictionary)
- helpers.feedparser._StringIO - **DECLARES_METHOD** -> helpers.feedparser._StringIO.writelines (Runtime class dictionary)
- helpers.feedparser._StringIO - **DECLARES_METHOD** -> helpers.feedparser._StringIO.readinto (Runtime class dictionary)
- helpers.feedparser._StringIO - **DECLARES_METHOD** -> helpers.feedparser._StringIO.readable (Runtime class dictionary)
- helpers.feedparser._StringIO - **DECLARES_METHOD** -> helpers.feedparser._StringIO.next (Runtime class dictionary)
- helpers.feedparser._StringIO - **DECLARES_METHOD** -> helpers.feedparser._StringIO.write (Runtime class dictionary)
- helpers.feedparser._StringIO - **DECLARES_METHOD** -> helpers.feedparser._StringIO.tell (Runtime class dictionary)
- helpers.feedparser._LooseFeedParser - **INHERITS** -> helpers.feedparser._FeedParserMixin (Runtime class __bases__)
- helpers.feedparser._LooseFeedParser - **INHERITS** -> helpers.feedparser._BaseHTMLProcessor (Runtime class __bases__)
- helpers.feedparser._LooseFeedParser - **DECLARES_METHOD** -> helpers.feedparser._LooseFeedParser.decodeEntities (Runtime class dictionary)
- helpers.feedparser._LooseFeedParser - **DECLARES_METHOD** -> helpers.feedparser._LooseFeedParser.strattrs (Runtime class dictionary)
- helpers.feedparser - **IMPORTS** -> string (Runtime module namespace reference)
- helpers.feedparser - **IMPORTS** -> py2to3.compat.base64compat (Runtime module namespace reference)
- helpers.feedparser.UndeclaredNamespace - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- helpers.feedparser - **IMPORTS** -> re (Runtime module namespace reference)
- helpers.feedparser._HTMLSanitizer - **INHERITS** -> helpers.feedparser._BaseHTMLProcessor (Runtime class __bases__)
- helpers.feedparser._HTMLSanitizer - **DECLARES_METHOD** -> helpers.feedparser._HTMLSanitizer.reset (Runtime class dictionary)
- helpers.feedparser._HTMLSanitizer - **DECLARES_METHOD** -> helpers.feedparser._HTMLSanitizer.unknown_starttag (Runtime class dictionary)
- helpers.feedparser._HTMLSanitizer - **DECLARES_METHOD** -> helpers.feedparser._HTMLSanitizer.parse_comment (Runtime class dictionary)
- helpers.feedparser._HTMLSanitizer - **DECLARES_METHOD** -> helpers.feedparser._HTMLSanitizer.sanitize_style (Runtime class dictionary)
- helpers.feedparser._HTMLSanitizer - **DECLARES_METHOD** -> helpers.feedparser._HTMLSanitizer.unknown_endtag (Runtime class dictionary)
- helpers.feedparser._HTMLSanitizer - **DECLARES_METHOD** -> helpers.feedparser._HTMLSanitizer.handle_decl (Runtime class dictionary)
- helpers.feedparser._HTMLSanitizer - **DECLARES_METHOD** -> helpers.feedparser._HTMLSanitizer.handle_pi (Runtime class dictionary)
- helpers.feedparser._HTMLSanitizer - **DECLARES_METHOD** -> helpers.feedparser._HTMLSanitizer.handle_data (Runtime class dictionary)
- helpers.feedparser._EndBracketRegEx - **DECLARES_METHOD** -> helpers.feedparser._EndBracketRegEx.search (Runtime class dictionary)
- helpers.feedparser - **IMPORTS** -> cgi (Runtime module namespace reference)
- helpers.feedparser.CharacterEncodingOverride - **INHERITS** -> helpers.feedparser.ThingsNobodyCaresAboutButMe (Runtime class __bases__)
- helpers.feedparser - **IMPORTS** -> rfc822 (Runtime module namespace reference)
- helpers.feedparser.Request - **DECLARES_METHOD** -> helpers.feedparser.Request.set_proxy (Runtime class dictionary)
- helpers.feedparser.Request - **DECLARES_METHOD** -> helpers.feedparser.Request.get_host (Runtime class dictionary)
- helpers.feedparser.Request - **DECLARES_METHOD** -> helpers.feedparser.Request.is_unverifiable (Runtime class dictionary)
- helpers.feedparser.Request - **DECLARES_METHOD** -> helpers.feedparser.Request.get_data (Runtime class dictionary)
- helpers.feedparser.Request - **DECLARES_METHOD** -> helpers.feedparser.Request.add_data (Runtime class dictionary)
- helpers.feedparser.Request - **DECLARES_METHOD** -> helpers.feedparser.Request.header_items (Runtime class dictionary)
- helpers.feedparser.Request - **DECLARES_METHOD** -> helpers.feedparser.Request.get_header (Runtime class dictionary)
- helpers.feedparser.Request - **DECLARES_METHOD** -> helpers.feedparser.Request.has_proxy (Runtime class dictionary)
- helpers.feedparser.Request - **DECLARES_METHOD** -> helpers.feedparser.Request.add_header (Runtime class dictionary)
- helpers.feedparser.Request - **DECLARES_METHOD** -> helpers.feedparser.Request.get_type (Runtime class dictionary)
- helpers.feedparser.Request - **DECLARES_METHOD** -> helpers.feedparser.Request.get_selector (Runtime class dictionary)
- helpers.feedparser.Request - **DECLARES_METHOD** -> helpers.feedparser.Request.get_full_url (Runtime class dictionary)
- helpers.feedparser.Request - **DECLARES_METHOD** -> helpers.feedparser.Request.add_unredirected_header (Runtime class dictionary)
- helpers.feedparser.Request - **DECLARES_METHOD** -> helpers.feedparser.Request.get_origin_req_host (Runtime class dictionary)
- helpers.feedparser.Request - **DECLARES_METHOD** -> helpers.feedparser.Request.has_header (Runtime class dictionary)
- helpers.feedparser.Request - **DECLARES_METHOD** -> helpers.feedparser.Request.get_method (Runtime class dictionary)
- helpers.feedparser.Request - **DECLARES_METHOD** -> helpers.feedparser.Request.has_data (Runtime class dictionary)
- helpers.feedparser - **IMPORTS** -> struct (Runtime module namespace reference)
- helpers.feedparser - **IMPORTS** -> codecs (Runtime module namespace reference)
- helpers.feedparser._MicroformatsParser - **DECLARES_METHOD** -> helpers.feedparser._MicroformatsParser.normalize (Runtime class dictionary)
- helpers.feedparser._MicroformatsParser - **DECLARES_METHOD** -> helpers.feedparser._MicroformatsParser.vcardEscape (Runtime class dictionary)
- helpers.feedparser._MicroformatsParser - **DECLARES_METHOD** -> helpers.feedparser._MicroformatsParser.vcardFold (Runtime class dictionary)
- helpers.feedparser._MicroformatsParser - **DECLARES_METHOD** -> helpers.feedparser._MicroformatsParser.findXFN (Runtime class dictionary)
- helpers.feedparser._MicroformatsParser - **DECLARES_METHOD** -> helpers.feedparser._MicroformatsParser.findVCards (Runtime class dictionary)
- helpers.feedparser._MicroformatsParser - **DECLARES_METHOD** -> helpers.feedparser._MicroformatsParser.isProbablyDownloadable (Runtime class dictionary)
- helpers.feedparser._MicroformatsParser - **DECLARES_METHOD** -> helpers.feedparser._MicroformatsParser.findTags (Runtime class dictionary)
- helpers.feedparser._MicroformatsParser - **DECLARES_METHOD** -> helpers.feedparser._MicroformatsParser.toISO8601 (Runtime class dictionary)
- helpers.feedparser._MicroformatsParser - **DECLARES_METHOD** -> helpers.feedparser._MicroformatsParser.getPropertyValue (Runtime class dictionary)
- helpers.feedparser._MicroformatsParser - **DECLARES_METHOD** -> helpers.feedparser._MicroformatsParser.findEnclosures (Runtime class dictionary)
- helpers.feedparser._MicroformatsParser - **DECLARES_METHOD** -> helpers.feedparser._MicroformatsParser.unique (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_itunes_name (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_expirationdate (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_description (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_created (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_email (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_itunes_summary (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_dc_date (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_width (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_creativecommons_license (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_summary (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_lastbuilddate (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_dc_subject (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_itunes_category (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_item (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._addTag (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_image (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_itunes_name (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_category (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin.handle_decl (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_url (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_title (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_uri (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_webmaster (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_feed (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_modified (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_itunes_keywords (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_image (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_media_content (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_media_player (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_homepage (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_abstract (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_updated (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_updated (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_pubdate (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_media_player (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_contributor (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_dcterms_modified (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_published (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_fullitem (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_feedburner_browserfriendly (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_dcterms_modified (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin.resolveURI (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin.popContent (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin.parse_declaration (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_language (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_dc_language (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_dc_subject (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin.handle_data (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_creativeCommons_license (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._isBase64 (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_itunes_author (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_body (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._normalize_attributes (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._mapToStandardPrefix (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_content (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._save_contributor (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_dc_author (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._getAttribute (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_rss (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin.pushContent (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_dc_date (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_dc_language (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_itunes_owner (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin.lookslikehtml (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_dc_title (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_height (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_dc_rights (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_content_encoded (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_dc_creator (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_media_category (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_id (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_newlocation (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_name (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_guid (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_issued (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin.handle_charref (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_generator (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_body (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_admin_generatoragent (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_entry (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_copyright (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_itunes_link (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_xhtml_body (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_author (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_dc_description (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._save_author (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin.handle_pi (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_textInput (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_link (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_content_encoded (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_url (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_id (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_contributor (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_uri (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._itsAnHrefDamnIt (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_itunes_email (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_modified (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_dc_contributor (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_subtitle (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_keywords (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_media_thumbnail (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_newlocation (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin.pop (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_dc_creator (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_name (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_item (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_info (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_feed (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._sync_author_detail (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_channel (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_width (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_dcterms_created (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_itunes_author (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_xhtml_body (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_tagline (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_managingeditor (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_itunes_image (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_link (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_generator (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_created (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_webmaster (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_language (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_itunes_subtitle (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_subtitle (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_creativecommons_license (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin.strattrs (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._save (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_summary (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_feedburner_browserfriendly (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_lastbuilddate (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_pubdate (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_email (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_published (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_dc_publisher (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_content (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_source (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin.trackNamespace (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_homepage (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_abstract (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_itunes_summary (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_media_title (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_issued (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_itunes_owner (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_media_thumbnail (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_dc_author (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_copyright (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_dc_contributor (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_cloud (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin.unknown_starttag (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_source (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_dc_title (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_dcterms_issued (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_fullitem (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin.handle_entityref (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_description (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_admin_errorreportsto (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin.handle_comment (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin.mapContentType (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_creativeCommons_license (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_channel (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_managingeditor (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._cdf_common (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_rights (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_itunes_subtitle (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_dcterms_issued (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_rights (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin.unknown_endtag (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_keywords (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_itunes_category (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_tagline (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_title (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_entry (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_info (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_author (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._addXFN (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_height (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_dc_description (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_textinput (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_media_category (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_media_title (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._getContext (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_itunes_block (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_cc_license (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin.decodeEntities (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_dc_publisher (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_itunes_email (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_enclosure (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_expirationdate (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_textInput (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_textinput (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_itunes_explicit (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin.push (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_dcterms_created (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_guid (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._end_dc_rights (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin - **DECLARES_METHOD** -> helpers.feedparser._FeedParserMixin._start_category (Runtime class dictionary)
- helpers.feedparser.CharacterEncodingUnknown - **INHERITS** -> helpers.feedparser.ThingsNobodyCaresAboutButMe (Runtime class __bases__)
- helpers.feedparser - **IMPORTS** -> warnings (Runtime module namespace reference)
- helpers.feedparser - **IMPORTS** -> time (Runtime module namespace reference)
- helpers.feedparser - **IMPORTS** -> gzip (Runtime module namespace reference)