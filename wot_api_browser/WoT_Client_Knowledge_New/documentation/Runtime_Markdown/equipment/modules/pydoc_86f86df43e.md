# pydoc

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/pydoc
- **Objects:** 204
- **Updated:** 2026-12-02 11:22:32

## Objects

### pydoc

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/pydoc.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 87, 
  "attribute_names": [
    "Doc", 
    "ErrorDuringImport", 
    "HTMLDoc", 
    "HTMLRepr", 
    "Helper", 
    "ModuleScanner", 
    "Repr", 
    "Scanner", 
    "TextDoc", 
    "TextRepr", 
    "_OLD_INSTANCE_TYPE", 
    "_OldStyleClass", 
    "_binstr", 
    "_encode", 
    "_encoding", 
    "_is_some_method", 
    "_re_stripid", 
    "_split_list", 
    "_unicode", 
    "allmethods", 
    "apropos", 
    "classify_class_attrs", 
    "classname", 
    "cli", 
    "cram", 
    "deque", 
    "describe", 
    "doc", 
    "expandtabs", 
    "extract_tb", 
    "find", 
    "getdoc", 
    "getpager", 
    "gui", 
    "help", 
    "html", 
    "imp", 
    "importfile", 
    "inspect", 
    "isdata", 
    "ispackage", 
    "ispath", 
    "join", 
    "locale", 
    "locate", 
    "lower", 
    "os", 
    "pager", 
    "pathdirs", 
    "pipepager", 
    "pkgutil", 
    "plain", 
    "plainpager", 
    "re", 
    "render_doc", 
    "replace", 
    "resolve", 
    "rfind", 
    "rstrip", 
    "safeimport", 
    "serve", 
    "source_synopsis", 
    "split", 
    "splitdoc", 
    "strip", 
    "stripid", 
    "synopsis", 
    "sys", 
    "tempfilepager", 
    "text", 
    "ttypager", 
    "types", 
    "visiblename", 
    "warnings", 
    "writedoc", 
    "writedocs"
  ]
}

### pydoc.Doc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "docclass", 
    "docdata", 
    "docmodule", 
    "docother", 
    "docproperty", 
    "docroutine", 
    "document", 
    "fail", 
    "getdocloc"
  ], 
  "bases": []
}

### pydoc.Doc.docclass

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.Doc"
}

### pydoc.Doc.docdata

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.Doc"
}

### pydoc.Doc.docmodule

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.Doc"
}

### pydoc.Doc.docother

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.Doc"
}

### pydoc.Doc.docproperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.Doc"
}

### pydoc.Doc.docroutine

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.Doc"
}

### pydoc.Doc.document

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.Doc"
}

### pydoc.Doc.fail

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.Doc"
}

### pydoc.Doc.getdocloc

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.Doc"
}

### pydoc.ErrorDuringImport

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### pydoc.HTMLDoc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_docdescriptor", 
    "_repr_instance", 
    "bigsection", 
    "classlink", 
    "docclass", 
    "docdata", 
    "docmodule", 
    "docother", 
    "docproperty", 
    "docroutine", 
    "escape", 
    "formattree", 
    "formatvalue", 
    "grey", 
    "heading", 
    "index", 
    "markup", 
    "modpkglink", 
    "modulelink", 
    "multicolumn", 
    "namelink", 
    "page", 
    "preformat", 
    "repr", 
    "section"
  ], 
  "bases": [
    "pydoc.Doc"
  ]
}

### pydoc.HTMLDoc._docdescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value, mod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.HTMLDoc"
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### pydoc.HTMLDoc.bigsection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, title, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.HTMLDoc"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### pydoc.HTMLDoc.classlink

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, object, modname)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.docclass

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.docdata

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.docmodule

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.docother

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.docproperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.docroutine

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.escape

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.formattree

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.formatvalue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, object)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.grey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.heading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.index

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.markup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.modpkglink

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.modulelink

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, object)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.multicolumn

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.namelink

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, *dicts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.page

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, title, contents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.preformat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.repr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, object)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.section

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.HTMLDoc"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### pydoc.HTMLRepr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "escape", 
    "repr", 
    "repr1", 
    "repr_instance", 
    "repr_str", 
    "repr_string", 
    "repr_unicode"
  ], 
  "bases": [
    "repr.Repr"
  ]
}

### pydoc.HTMLRepr.escape

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.HTMLRepr"
}

### pydoc.HTMLRepr.repr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, object)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.HTMLRepr"
}

### pydoc.HTMLRepr.repr1

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.HTMLRepr"
}

### pydoc.HTMLRepr.repr_instance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.HTMLRepr"
}

### pydoc.HTMLRepr.repr_str

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.HTMLRepr"
}

### pydoc.HTMLRepr.repr_string

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.HTMLRepr"
}

### pydoc.HTMLRepr.repr_unicode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.HTMLRepr"
}

**Additional Topics:** Localization and Text

### pydoc.Helper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_GoInteractive", 
    "_strprefixes", 
    "_symbols_inverse", 
    "getline", 
    "help", 
    "input", 
    "interact", 
    "intro", 
    "keywords", 
    "list", 
    "listkeywords", 
    "listmodules", 
    "listsymbols", 
    "listtopics", 
    "output", 
    "showsymbol", 
    "showtopic", 
    "symbol", 
    "symbols", 
    "symbols_", 
    "topic", 
    "topics"
  ], 
  "bases": []
}

### pydoc.Helper.getline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prompt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.Helper"
}

### pydoc.Helper.help

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, request)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.Helper"
}

### pydoc.Helper.input

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "pydoc.Helper"
}

**Additional Topics:** Controls and Input

### pydoc.Helper.interact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.Helper"
}

### pydoc.Helper.intro

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.Helper"
}

### pydoc.Helper.list

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.Helper"
}

### pydoc.Helper.listkeywords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.Helper"
}

### pydoc.Helper.listmodules

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.Helper"
}

### pydoc.Helper.listsymbols

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.Helper"
}

### pydoc.Helper.listtopics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.Helper"
}

### pydoc.Helper.output

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "pydoc.Helper"
}

### pydoc.Helper.showsymbol

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, symbol)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.Helper"
}

### pydoc.Helper.showtopic

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.Helper"
}

### pydoc.ModuleScanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "run"
  ], 
  "bases": []
}

### pydoc.ModuleScanner.run

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.ModuleScanner"
}

### pydoc.Repr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_repr_iterable", 
    "repr", 
    "repr1", 
    "repr_array", 
    "repr_deque", 
    "repr_dict", 
    "repr_frozenset", 
    "repr_instance", 
    "repr_list", 
    "repr_long", 
    "repr_set", 
    "repr_str", 
    "repr_tuple"
  ], 
  "bases": []
}

### pydoc.Repr._repr_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.Repr"
}

### pydoc.Repr.repr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.Repr"
}

### pydoc.Repr.repr1

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.Repr"
}

### pydoc.Repr.repr_array

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.Repr"
}

### pydoc.Repr.repr_deque

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.Repr"
}

### pydoc.Repr.repr_dict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.Repr"
}

### pydoc.Repr.repr_frozenset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.Repr"
}

### pydoc.Repr.repr_instance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.Repr"
}

### pydoc.Repr.repr_list

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.Repr"
}

### pydoc.Repr.repr_long

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.Repr"
}

### pydoc.Repr.repr_set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.Repr"
}

### pydoc.Repr.repr_str

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.Repr"
}

### pydoc.Repr.repr_tuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.Repr"
}

### pydoc.Scanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "next"
  ], 
  "bases": []
}

### pydoc.Scanner.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.Scanner"
}

### pydoc.TextDoc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_docdescriptor", 
    "_repr_instance", 
    "bold", 
    "docclass", 
    "docdata", 
    "docmodule", 
    "docother", 
    "docproperty", 
    "docroutine", 
    "formattree", 
    "formatvalue", 
    "indent", 
    "repr", 
    "section"
  ], 
  "bases": [
    "pydoc.Doc"
  ]
}

**Additional Topics:** Localization and Text

### pydoc.TextDoc._docdescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value, mod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.TextDoc"
}

**Additional Topics:** Localization and Text, Python API and Object Model, XML and Game Configuration

### pydoc.TextDoc.bold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.TextDoc"
}

**Additional Topics:** Localization and Text

### pydoc.TextDoc.docclass

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.TextDoc"
}

**Additional Topics:** Localization and Text

### pydoc.TextDoc.docdata

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.TextDoc"
}

**Additional Topics:** Localization and Text

### pydoc.TextDoc.docmodule

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.TextDoc"
}

**Additional Topics:** Localization and Text

### pydoc.TextDoc.docother

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.TextDoc"
}

**Additional Topics:** Localization and Text

### pydoc.TextDoc.docproperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.TextDoc"
}

**Additional Topics:** Localization and Text

### pydoc.TextDoc.docroutine

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.TextDoc"
}

**Additional Topics:** Localization and Text

### pydoc.TextDoc.formattree

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.TextDoc"
}

**Additional Topics:** Localization and Text

### pydoc.TextDoc.formatvalue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, object)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.TextDoc"
}

**Additional Topics:** Localization and Text

### pydoc.TextDoc.indent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.TextDoc"
}

**Additional Topics:** Localization and Text

### pydoc.TextDoc.repr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.TextDoc"
}

**Additional Topics:** Localization and Text

### pydoc.TextDoc.section

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, title, contents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.TextDoc"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### pydoc.TextRepr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "repr1", 
    "repr_instance", 
    "repr_str", 
    "repr_string"
  ], 
  "bases": [
    "repr.Repr"
  ]
}

**Additional Topics:** Localization and Text

### pydoc.TextRepr.repr1

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.TextRepr"
}

**Additional Topics:** Localization and Text

### pydoc.TextRepr.repr_instance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.TextRepr"
}

**Additional Topics:** Localization and Text

### pydoc.TextRepr.repr_str

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.TextRepr"
}

**Additional Topics:** Localization and Text

### pydoc.TextRepr.repr_string

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.TextRepr"
}

**Additional Topics:** Localization and Text

### pydoc._OLD_INSTANCE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

instance(class[, dict])

Create an instance without calling its __init__() method.
The class must be a classic class.
If present, dict must be a dictionary or None.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 79, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication

### pydoc._OLD_INSTANCE_TYPE.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc._OLD_INSTANCE_TYPE"
}

### pydoc._OldStyleClass

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": []
}

**Additional Topics:** Vehicle Customization

### pydoc._binstr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc._encode

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc._encoding

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

cp1251

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### pydoc._is_some_method

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc._split_list

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s, predicate)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc._unicode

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

### pydoc._unicode._formatter_field_name_split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode._formatter_parser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.capitalize() -> unicode

Return a capitalized version of S, i.e. make the first character
have upper case and the rest lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.center(width[, fillchar]) -> unicode

Return S centered in a Unicode string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.count(sub[, start[, end]]) -> int

Return the number of non-overlapping occurrences of substring sub in
Unicode string S[start:end].  Optional arguments start and end are
interpreted as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.decode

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
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.encode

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
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.endswith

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
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.expandtabs([tabsize]) -> unicode

Return a copy of S where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.find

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
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.format

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.format(*args, **kwargs) -> unicode

Return a formatted version of S, using substitutions from args and kwargs.
The substitutions are identified by braces ('{' and '}').

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.index(sub [,start [,end]]) -> int

Like S.find() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalnum() -> bool

Return True if all characters in S are alphanumeric
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalpha() -> bool

Return True if all characters in S are alphabetic
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.isdecimal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdecimal() -> bool

Return True if there are only decimal characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdigit() -> bool

Return True if all characters in S are digits
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.islower() -> bool

Return True if all cased characters in S are lowercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.isnumeric

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isnumeric() -> bool

Return True if there are only numeric characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isspace() -> bool

Return True if all characters in S are whitespace
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.istitle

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
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isupper() -> bool

Return True if all cased characters in S are uppercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> unicode

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.ljust(width[, fillchar]) -> int

Return S left-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lower() -> unicode

Return a copy of the string S converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lstrip([chars]) -> unicode

Return a copy of the string S with leading whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.partition(sep) -> (head, sep, tail)

Search for the separator sep in S, and return the part before it,
the separator itself, and the part after it.  If the separator is not
found, return S and two empty strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.replace(old, new[, count]) -> unicode

Return a copy of S with all occurrences of substring
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.rfind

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
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rindex(sub [,start [,end]]) -> int

Like S.rfind() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rjust(width[, fillchar]) -> unicode

Return S right-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rpartition(sep) -> (head, sep, tail)

Search for the separator sep in S, starting at the end of S, and return
the part before it, the separator itself, and the part after it.  If the
separator is not found, return two empty strings and S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.rsplit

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
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rstrip([chars]) -> unicode

Return a copy of the string S with trailing whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.split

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
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.splitlines(keepends=False) -> list of strings

Return a list of the lines in S, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.startswith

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
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.strip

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
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.swapcase() -> unicode

Return a copy of S with uppercase characters converted to lowercase
and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.title() -> unicode

Return a titlecased version of S, i.e. words start with title case
characters, all remaining cased characters have lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.translate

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
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.upper() -> unicode

Return a copy of S converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc._unicode.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.zfill(width) -> unicode

Pad a numeric string S with zeros on the left, to fill a field
of the specified width. The string S is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc._unicode"
}

**Additional Topics:** Localization and Text

### pydoc.allmethods

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cl)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.apropos

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.classify_class_attrs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.classname

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object, modname)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.cli

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.cram

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text, maxlen)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.deque

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### pydoc.deque.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the right side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.deque"
}

### pydoc.deque.appendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the left side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.deque"
}

### pydoc.deque.clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove all elements from the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.deque"
}

### pydoc.deque.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.count(value) -> integer -- return number of occurrences of value

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.deque"
}

### pydoc.deque.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the right side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.deque"
}

### pydoc.deque.extendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the left side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.deque"
}

### pydoc.deque.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the rightmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.deque"
}

### pydoc.deque.popleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the leftmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.deque"
}

### pydoc.deque.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.remove(value) -- remove first occurrence of value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.deque"
}

### pydoc.deque.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.reverse() -- reverse *IN PLACE*

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.deque"
}

### pydoc.deque.rotate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Rotate the deque n steps to the right (default n=1).  If n is negative, rotates left.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pydoc.deque"
}

### pydoc.describe

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (thing)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.doc

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.expandtabs

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.extract_tb

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.find

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.getdoc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.getpager

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.gui

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### pydoc.help

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.importfile

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.isdata

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.ispackage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages, Resources and Configuration

### pydoc.ispath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

### pydoc.join

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.locate

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.lower

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.pager

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.pathdirs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

### pydoc.pipepager

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text, cmd)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.plain

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.plainpager

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.render_doc

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Graphics and Rendering

### pydoc.replace

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text, *pairs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.resolve

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.rfind

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.rstrip

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.safeimport

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.serve

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.source_synopsis

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (file)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.split

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.splitdoc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (doc)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.strip

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.stripid

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.synopsis

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.tempfilepager

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text, cmd)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.ttypager

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.visiblename

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.writedoc

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pydoc.writedocs

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- pydoc.HTMLDoc - **INHERITS** -> pydoc.Doc (Runtime class __bases__)
- pydoc.HTMLDoc - **DECLARES_METHOD** -> pydoc.HTMLDoc.classlink (Runtime class dictionary)
- pydoc.HTMLDoc - **DECLARES_METHOD** -> pydoc.HTMLDoc.preformat (Runtime class dictionary)
- pydoc.HTMLDoc - **DECLARES_METHOD** -> pydoc.HTMLDoc.namelink (Runtime class dictionary)
- pydoc.HTMLDoc - **DECLARES_METHOD** -> pydoc.HTMLDoc._docdescriptor (Runtime class dictionary)
- pydoc.HTMLDoc - **DECLARES_METHOD** -> pydoc.HTMLDoc.docmodule (Runtime class dictionary)
- pydoc.HTMLDoc - **DECLARES_METHOD** -> pydoc.HTMLDoc.formatvalue (Runtime class dictionary)
- pydoc.HTMLDoc - **DECLARES_METHOD** -> pydoc.HTMLDoc.docother (Runtime class dictionary)
- pydoc.HTMLDoc - **DECLARES_METHOD** -> pydoc.HTMLDoc.docdata (Runtime class dictionary)
- pydoc.HTMLDoc - **DECLARES_METHOD** -> pydoc.HTMLDoc.repr (Runtime class dictionary)
- pydoc.HTMLDoc - **DECLARES_METHOD** -> pydoc.HTMLDoc.modpkglink (Runtime class dictionary)
- pydoc.HTMLDoc - **DECLARES_METHOD** -> pydoc.HTMLDoc.bigsection (Runtime class dictionary)
- pydoc.HTMLDoc - **DECLARES_METHOD** -> pydoc.HTMLDoc.escape (Runtime class dictionary)
- pydoc.HTMLDoc - **DECLARES_METHOD** -> pydoc.HTMLDoc.docroutine (Runtime class dictionary)
- pydoc.HTMLDoc - **DECLARES_METHOD** -> pydoc.HTMLDoc.modulelink (Runtime class dictionary)
- pydoc.HTMLDoc - **DECLARES_METHOD** -> pydoc.HTMLDoc.formattree (Runtime class dictionary)
- pydoc.HTMLDoc - **DECLARES_METHOD** -> pydoc.HTMLDoc.page (Runtime class dictionary)
- pydoc.HTMLDoc - **DECLARES_METHOD** -> pydoc.HTMLDoc.index (Runtime class dictionary)
- pydoc.HTMLDoc - **DECLARES_METHOD** -> pydoc.HTMLDoc.section (Runtime class dictionary)
- pydoc.HTMLDoc - **DECLARES_METHOD** -> pydoc.HTMLDoc.grey (Runtime class dictionary)
- pydoc.HTMLDoc - **DECLARES_METHOD** -> pydoc.HTMLDoc.heading (Runtime class dictionary)
- pydoc.HTMLDoc - **DECLARES_METHOD** -> pydoc.HTMLDoc.docclass (Runtime class dictionary)
- pydoc.HTMLDoc - **DECLARES_METHOD** -> pydoc.HTMLDoc.docproperty (Runtime class dictionary)
- pydoc.HTMLDoc - **DECLARES_METHOD** -> pydoc.HTMLDoc.multicolumn (Runtime class dictionary)
- pydoc.HTMLDoc - **DECLARES_METHOD** -> pydoc.HTMLDoc.markup (Runtime class dictionary)
- pydoc.TextRepr - **INHERITS** -> repr.Repr (Runtime class __bases__)
- pydoc.TextRepr - **DECLARES_METHOD** -> pydoc.TextRepr.repr_instance (Runtime class dictionary)
- pydoc.TextRepr - **DECLARES_METHOD** -> pydoc.TextRepr.repr_str (Runtime class dictionary)
- pydoc.TextRepr - **DECLARES_METHOD** -> pydoc.TextRepr.repr_string (Runtime class dictionary)
- pydoc.TextRepr - **DECLARES_METHOD** -> pydoc.TextRepr.repr1 (Runtime class dictionary)
- pydoc._OLD_INSTANCE_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- pydoc._OLD_INSTANCE_TYPE - **DECLARES_METHOD** -> pydoc._OLD_INSTANCE_TYPE.next (Runtime class dictionary)
- pydoc - **IMPORTS** -> locale (Runtime module namespace reference)
- pydoc.ErrorDuringImport - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- pydoc._unicode - **INHERITS** -> __builtin__.basestring (Runtime class __bases__)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.upper (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.isnumeric (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.startswith (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.lstrip (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.rpartition (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.replace (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.isdigit (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.endswith (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.splitlines (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.expandtabs (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.strip (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.ljust (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.isdecimal (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.rjust (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.isalnum (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.rindex (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.capitalize (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.format (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.find (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.decode (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.isalpha (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.split (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.rstrip (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode._formatter_parser (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.translate (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.istitle (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.index (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.swapcase (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.islower (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.zfill (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.rsplit (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.encode (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.count (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.lower (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.join (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.center (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.partition (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.rfind (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.isspace (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode._formatter_field_name_split (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.title (Runtime class dictionary)
- pydoc._unicode - **DECLARES_METHOD** -> pydoc._unicode.isupper (Runtime class dictionary)
- pydoc - **IMPORTS** -> pkgutil (Runtime module namespace reference)
- pydoc - **IMPORTS** -> re (Runtime module namespace reference)
- pydoc.HTMLRepr - **INHERITS** -> repr.Repr (Runtime class __bases__)
- pydoc.HTMLRepr - **DECLARES_METHOD** -> pydoc.HTMLRepr.repr_instance (Runtime class dictionary)
- pydoc.HTMLRepr - **DECLARES_METHOD** -> pydoc.HTMLRepr.repr_str (Runtime class dictionary)
- pydoc.HTMLRepr - **DECLARES_METHOD** -> pydoc.HTMLRepr.repr_string (Runtime class dictionary)
- pydoc.HTMLRepr - **DECLARES_METHOD** -> pydoc.HTMLRepr.escape (Runtime class dictionary)
- pydoc.HTMLRepr - **DECLARES_METHOD** -> pydoc.HTMLRepr.repr_unicode (Runtime class dictionary)
- pydoc.HTMLRepr - **DECLARES_METHOD** -> pydoc.HTMLRepr.repr (Runtime class dictionary)
- pydoc.HTMLRepr - **DECLARES_METHOD** -> pydoc.HTMLRepr.repr1 (Runtime class dictionary)
- pydoc.Repr - **DECLARES_METHOD** -> pydoc.Repr.repr_instance (Runtime class dictionary)
- pydoc.Repr - **DECLARES_METHOD** -> pydoc.Repr.repr_array (Runtime class dictionary)
- pydoc.Repr - **DECLARES_METHOD** -> pydoc.Repr.repr_frozenset (Runtime class dictionary)
- pydoc.Repr - **DECLARES_METHOD** -> pydoc.Repr.repr_list (Runtime class dictionary)
- pydoc.Repr - **DECLARES_METHOD** -> pydoc.Repr.repr_str (Runtime class dictionary)
- pydoc.Repr - **DECLARES_METHOD** -> pydoc.Repr.repr_long (Runtime class dictionary)
- pydoc.Repr - **DECLARES_METHOD** -> pydoc.Repr.repr_dict (Runtime class dictionary)
- pydoc.Repr - **DECLARES_METHOD** -> pydoc.Repr.repr (Runtime class dictionary)
- pydoc.Repr - **DECLARES_METHOD** -> pydoc.Repr.repr1 (Runtime class dictionary)
- pydoc.Repr - **DECLARES_METHOD** -> pydoc.Repr._repr_iterable (Runtime class dictionary)
- pydoc.Repr - **DECLARES_METHOD** -> pydoc.Repr.repr_set (Runtime class dictionary)
- pydoc.Repr - **DECLARES_METHOD** -> pydoc.Repr.repr_tuple (Runtime class dictionary)
- pydoc.Repr - **DECLARES_METHOD** -> pydoc.Repr.repr_deque (Runtime class dictionary)
- pydoc - **IMPORTS** -> imp (Runtime module namespace reference)
- pydoc.Helper - **DECLARES_METHOD** -> pydoc.Helper.help (Runtime class dictionary)
- pydoc.Helper - **DECLARES_METHOD** -> pydoc.Helper.intro (Runtime class dictionary)
- pydoc.Helper - **DECLARES_METHOD** -> pydoc.Helper.listsymbols (Runtime class dictionary)
- pydoc.Helper - **DECLARES_METHOD** -> pydoc.Helper.showsymbol (Runtime class dictionary)
- pydoc.Helper - **DECLARES_METHOD** -> pydoc.Helper.listkeywords (Runtime class dictionary)
- pydoc.Helper - **DECLARES_PROPERTY** -> pydoc.Helper.input (Runtime property descriptor)
- pydoc.Helper - **DECLARES_METHOD** -> pydoc.Helper.showtopic (Runtime class dictionary)
- pydoc.Helper - **DECLARES_METHOD** -> pydoc.Helper.interact (Runtime class dictionary)
- pydoc.Helper - **DECLARES_METHOD** -> pydoc.Helper.list (Runtime class dictionary)
- pydoc.Helper - **DECLARES_METHOD** -> pydoc.Helper.listmodules (Runtime class dictionary)
- pydoc.Helper - **DECLARES_PROPERTY** -> pydoc.Helper.output (Runtime property descriptor)
- pydoc.Helper - **DECLARES_METHOD** -> pydoc.Helper.getline (Runtime class dictionary)
- pydoc.Helper - **DECLARES_METHOD** -> pydoc.Helper.listtopics (Runtime class dictionary)
- pydoc.deque - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- pydoc.deque - **DECLARES_METHOD** -> pydoc.deque.extend (Runtime class dictionary)
- pydoc.deque - **DECLARES_METHOD** -> pydoc.deque.appendleft (Runtime class dictionary)
- pydoc.deque - **DECLARES_METHOD** -> pydoc.deque.popleft (Runtime class dictionary)
- pydoc.deque - **DECLARES_METHOD** -> pydoc.deque.pop (Runtime class dictionary)
- pydoc.deque - **DECLARES_METHOD** -> pydoc.deque.remove (Runtime class dictionary)
- pydoc.deque - **DECLARES_METHOD** -> pydoc.deque.append (Runtime class dictionary)
- pydoc.deque - **DECLARES_METHOD** -> pydoc.deque.reverse (Runtime class dictionary)
- pydoc.deque - **DECLARES_METHOD** -> pydoc.deque.count (Runtime class dictionary)
- pydoc.deque - **DECLARES_METHOD** -> pydoc.deque.rotate (Runtime class dictionary)
- pydoc.deque - **DECLARES_METHOD** -> pydoc.deque.clear (Runtime class dictionary)
- pydoc.deque - **DECLARES_METHOD** -> pydoc.deque.extendleft (Runtime class dictionary)
- pydoc - **IMPORTS** -> warnings (Runtime module namespace reference)
- pydoc.Doc - **DECLARES_METHOD** -> pydoc.Doc.docroutine (Runtime class dictionary)
- pydoc.Doc - **DECLARES_METHOD** -> pydoc.Doc.docproperty (Runtime class dictionary)
- pydoc.Doc - **DECLARES_METHOD** -> pydoc.Doc.getdocloc (Runtime class dictionary)
- pydoc.Doc - **DECLARES_METHOD** -> pydoc.Doc.docmodule (Runtime class dictionary)
- pydoc.Doc - **DECLARES_METHOD** -> pydoc.Doc.fail (Runtime class dictionary)
- pydoc.Doc - **DECLARES_METHOD** -> pydoc.Doc.document (Runtime class dictionary)
- pydoc.Doc - **DECLARES_METHOD** -> pydoc.Doc.docother (Runtime class dictionary)
- pydoc.Doc - **DECLARES_METHOD** -> pydoc.Doc.docclass (Runtime class dictionary)
- pydoc.Doc - **DECLARES_METHOD** -> pydoc.Doc.docdata (Runtime class dictionary)
- pydoc - **IMPORTS** -> inspect (Runtime module namespace reference)
- pydoc - **IMPORTS** -> sys (Runtime module namespace reference)
- pydoc.TextDoc - **INHERITS** -> pydoc.Doc (Runtime class __bases__)
- pydoc.TextDoc - **DECLARES_METHOD** -> pydoc.TextDoc.indent (Runtime class dictionary)
- pydoc.TextDoc - **DECLARES_METHOD** -> pydoc.TextDoc.bold (Runtime class dictionary)
- pydoc.TextDoc - **DECLARES_METHOD** -> pydoc.TextDoc._docdescriptor (Runtime class dictionary)
- pydoc.TextDoc - **DECLARES_METHOD** -> pydoc.TextDoc.docmodule (Runtime class dictionary)
- pydoc.TextDoc - **DECLARES_METHOD** -> pydoc.TextDoc.section (Runtime class dictionary)
- pydoc.TextDoc - **DECLARES_METHOD** -> pydoc.TextDoc.formatvalue (Runtime class dictionary)
- pydoc.TextDoc - **DECLARES_METHOD** -> pydoc.TextDoc.docother (Runtime class dictionary)
- pydoc.TextDoc - **DECLARES_METHOD** -> pydoc.TextDoc.docproperty (Runtime class dictionary)
- pydoc.TextDoc - **DECLARES_METHOD** -> pydoc.TextDoc.docdata (Runtime class dictionary)
- pydoc.TextDoc - **DECLARES_METHOD** -> pydoc.TextDoc.repr (Runtime class dictionary)
- pydoc.TextDoc - **DECLARES_METHOD** -> pydoc.TextDoc.docclass (Runtime class dictionary)
- pydoc.TextDoc - **DECLARES_METHOD** -> pydoc.TextDoc.docroutine (Runtime class dictionary)
- pydoc.TextDoc - **DECLARES_METHOD** -> pydoc.TextDoc.formattree (Runtime class dictionary)
- pydoc.ModuleScanner - **DECLARES_METHOD** -> pydoc.ModuleScanner.run (Runtime class dictionary)
- pydoc - **IMPORTS** -> types (Runtime module namespace reference)
- pydoc.Scanner - **DECLARES_METHOD** -> pydoc.Scanner.next (Runtime class dictionary)
- pydoc - **IMPORTS** -> os (Runtime module namespace reference)