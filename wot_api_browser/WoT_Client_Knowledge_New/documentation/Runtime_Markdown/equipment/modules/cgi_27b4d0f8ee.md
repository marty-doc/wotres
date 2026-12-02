# cgi

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/cgi
- **Objects:** 60
- **Updated:** 2026-12-02 10:57:58

## Objects

### cgi

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/cgi.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "FieldStorage", 
    "FormContent", 
    "FormContentDict", 
    "InterpFormContentDict", 
    "MiniFieldStorage", 
    "StringIO", 
    "SvFormContentDict", 
    "UserDict", 
    "_parseparam", 
    "attrgetter", 
    "catch_warnings", 
    "dolog", 
    "escape", 
    "filterwarnings", 
    "initlog", 
    "log", 
    "logfile", 
    "logfp", 
    "maxlen", 
    "mimetools", 
    "nolog", 
    "os", 
    "parse", 
    "parse_header", 
    "parse_multipart", 
    "parse_qs", 
    "parse_qsl", 
    "print_arguments", 
    "print_directory", 
    "print_environ", 
    "print_environ_usage", 
    "print_exception", 
    "print_form", 
    "rfc822", 
    "sys", 
    "test", 
    "urlparse", 
    "valid_boundary", 
    "warn"
  ]
}

### cgi.FieldStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "FieldStorageClass", 
    "_FieldStorage__write", 
    "bufsize", 
    "getfirst", 
    "getlist", 
    "getvalue", 
    "has_key", 
    "keys", 
    "make_file", 
    "read_binary", 
    "read_lines", 
    "read_lines_to_eof", 
    "read_lines_to_outerboundary", 
    "read_multi", 
    "read_single", 
    "read_urlencoded", 
    "skip_lines"
  ], 
  "bases": []
}

### cgi.FieldStorage._FieldStorage__write

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, line)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgi.FieldStorage"
}

### cgi.FieldStorage.getfirst

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgi.FieldStorage"
}

### cgi.FieldStorage.getlist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgi.FieldStorage"
}

### cgi.FieldStorage.getvalue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgi.FieldStorage"
}

### cgi.FieldStorage.has_key

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgi.FieldStorage"
}

### cgi.FieldStorage.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgi.FieldStorage"
}

### cgi.FieldStorage.make_file

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgi.FieldStorage"
}

### cgi.FieldStorage.read_binary

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgi.FieldStorage"
}

### cgi.FieldStorage.read_lines

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgi.FieldStorage"
}

### cgi.FieldStorage.read_lines_to_eof

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgi.FieldStorage"
}

### cgi.FieldStorage.read_lines_to_outerboundary

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgi.FieldStorage"
}

### cgi.FieldStorage.read_multi

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, environ, keep_blank_values, strict_parsing)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgi.FieldStorage"
}

### cgi.FieldStorage.read_single

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgi.FieldStorage"
}

### cgi.FieldStorage.read_urlencoded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgi.FieldStorage"
}

### cgi.FieldStorage.skip_lines

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgi.FieldStorage"
}

### cgi.FormContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "indexed_value", 
    "length", 
    "pars", 
    "stripped", 
    "value", 
    "values"
  ], 
  "bases": [
    "cgi.FormContentDict"
  ]
}

### cgi.FormContent.indexed_value

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, location)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgi.FormContent"
}

### cgi.FormContent.length

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgi.FormContent"
}

### cgi.FormContent.pars

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgi.FormContent"
}

### cgi.FormContent.stripped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgi.FormContent"
}

### cgi.FormContent.value

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgi.FormContent"
}

### cgi.FormContent.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgi.FormContent"
}

### cgi.FormContentDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "UserDict.UserDict"
  ]
}

### cgi.InterpFormContentDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "items", 
    "values"
  ], 
  "bases": [
    "cgi.SvFormContentDict"
  ]
}

### cgi.InterpFormContentDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgi.InterpFormContentDict"
}

### cgi.InterpFormContentDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgi.InterpFormContentDict"
}

### cgi.MiniFieldStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "disposition", 
    "disposition_options", 
    "file", 
    "filename", 
    "headers", 
    "list", 
    "type", 
    "type_options"
  ], 
  "bases": []
}

### cgi.StringIO

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

StringIO([s]) -- Return a StringIO-like stream for reading or writing

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### cgi.SvFormContentDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getlist", 
    "items", 
    "values"
  ], 
  "bases": [
    "cgi.FormContentDict"
  ]
}

### cgi.SvFormContentDict.getlist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgi.SvFormContentDict"
}

### cgi.SvFormContentDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgi.SvFormContentDict"
}

### cgi.SvFormContentDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgi.SvFormContentDict"
}

### cgi._parseparam

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### cgi.attrgetter

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

attrgetter(attr, ...) --> attrgetter object

Return a callable object that fetches the given attribute(s) from its operand.
After f = attrgetter('name'), the call f(r) returns r.name.
After g = attrgetter('name', 'date'), the call g(r) returns (r.name, r.date).
After h = attrgetter('name.first', 'name.last'), the call h(r) returns
(r.name.first, r.name.last).

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, XML and Game Configuration

### cgi.catch_warnings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Logging and Diagnostics

### cgi.dolog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fmt, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### cgi.escape

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### cgi.filterwarnings

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### cgi.initlog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*allargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### cgi.log

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*allargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### cgi.logfile

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### cgi.logfp

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### cgi.maxlen

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### cgi.nolog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*allargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### cgi.parse

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fp=, environ={'TMP': 'C:\\Users\\User\\AppData\\Local\\Temp', 'USERNAME': 'User', 'COMPUTERNA, keep_blank_values=0, strict_parsing=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### cgi.parse_header

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (line)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### cgi.parse_multipart

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fp, pdict)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### cgi.parse_qs

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### cgi.parse_qsl

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### cgi.print_arguments

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### cgi.print_directory

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

### cgi.print_environ

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (environ={'TMP': 'C:\\Users\\User\\AppData\\Local\\Temp', 'USERNAME': 'User', 'COMPUTERNA)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### cgi.print_environ_usage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### cgi.print_exception

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (type=, value=, tb=, limit=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### cgi.print_form

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (form)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### cgi.test

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (environ={'TMP': 'C:\\Users\\User\\AppData\\Local\\Temp', 'USERNAME': 'User', 'COMPUTERNA)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### cgi.valid_boundary

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### cgi.warn

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Issue a warning, or maybe ignore it or raise an exception.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

## Relationships

- cgi - **IMPORTS** -> mimetools (Runtime module namespace reference)
- cgi - **IMPORTS** -> rfc822 (Runtime module namespace reference)
- cgi - **IMPORTS** -> UserDict (Runtime module namespace reference)
- cgi.FieldStorage - **DECLARES_METHOD** -> cgi.FieldStorage.skip_lines (Runtime class dictionary)
- cgi.FieldStorage - **DECLARES_METHOD** -> cgi.FieldStorage.keys (Runtime class dictionary)
- cgi.FieldStorage - **DECLARES_METHOD** -> cgi.FieldStorage.getlist (Runtime class dictionary)
- cgi.FieldStorage - **DECLARES_METHOD** -> cgi.FieldStorage.getvalue (Runtime class dictionary)
- cgi.FieldStorage - **DECLARES_METHOD** -> cgi.FieldStorage.has_key (Runtime class dictionary)
- cgi.FieldStorage - **DECLARES_METHOD** -> cgi.FieldStorage.read_lines_to_eof (Runtime class dictionary)
- cgi.FieldStorage - **DECLARES_METHOD** -> cgi.FieldStorage.getfirst (Runtime class dictionary)
- cgi.FieldStorage - **DECLARES_METHOD** -> cgi.FieldStorage.read_multi (Runtime class dictionary)
- cgi.FieldStorage - **DECLARES_METHOD** -> cgi.FieldStorage.read_lines (Runtime class dictionary)
- cgi.FieldStorage - **DECLARES_METHOD** -> cgi.FieldStorage.read_lines_to_outerboundary (Runtime class dictionary)
- cgi.FieldStorage - **DECLARES_METHOD** -> cgi.FieldStorage.make_file (Runtime class dictionary)
- cgi.FieldStorage - **DECLARES_METHOD** -> cgi.FieldStorage.read_urlencoded (Runtime class dictionary)
- cgi.FieldStorage - **DECLARES_METHOD** -> cgi.FieldStorage._FieldStorage__write (Runtime class dictionary)
- cgi.FieldStorage - **DECLARES_METHOD** -> cgi.FieldStorage.read_binary (Runtime class dictionary)
- cgi.FieldStorage - **DECLARES_METHOD** -> cgi.FieldStorage.read_single (Runtime class dictionary)
- cgi.FormContentDict - **INHERITS** -> UserDict.UserDict (Runtime class __bases__)
- cgi - **IMPORTS** -> sys (Runtime module namespace reference)
- cgi.SvFormContentDict - **INHERITS** -> cgi.FormContentDict (Runtime class __bases__)
- cgi.SvFormContentDict - **DECLARES_METHOD** -> cgi.SvFormContentDict.items (Runtime class dictionary)
- cgi.SvFormContentDict - **DECLARES_METHOD** -> cgi.SvFormContentDict.getlist (Runtime class dictionary)
- cgi.SvFormContentDict - **DECLARES_METHOD** -> cgi.SvFormContentDict.values (Runtime class dictionary)
- cgi - **IMPORTS** -> urlparse (Runtime module namespace reference)
- cgi.attrgetter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgi.InterpFormContentDict - **INHERITS** -> cgi.SvFormContentDict (Runtime class __bases__)
- cgi.InterpFormContentDict - **DECLARES_METHOD** -> cgi.InterpFormContentDict.items (Runtime class dictionary)
- cgi.InterpFormContentDict - **DECLARES_METHOD** -> cgi.InterpFormContentDict.values (Runtime class dictionary)
- cgi.catch_warnings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgi.FormContent - **INHERITS** -> cgi.FormContentDict (Runtime class __bases__)
- cgi.FormContent - **DECLARES_METHOD** -> cgi.FormContent.indexed_value (Runtime class dictionary)
- cgi.FormContent - **DECLARES_METHOD** -> cgi.FormContent.pars (Runtime class dictionary)
- cgi.FormContent - **DECLARES_METHOD** -> cgi.FormContent.values (Runtime class dictionary)
- cgi.FormContent - **DECLARES_METHOD** -> cgi.FormContent.stripped (Runtime class dictionary)
- cgi.FormContent - **DECLARES_METHOD** -> cgi.FormContent.length (Runtime class dictionary)
- cgi.FormContent - **DECLARES_METHOD** -> cgi.FormContent.value (Runtime class dictionary)
- cgi - **IMPORTS** -> os (Runtime module namespace reference)