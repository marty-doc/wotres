# xmltodict

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/xmltodict
- **Objects:** 108
- **Updated:** 2026-12-02 11:23:51

## Objects

### xmltodict

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/xmltodict.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "AttributesImpl", 
    "OrderedDict", 
    "ParsingInterrupted", 
    "StringIO", 
    "XMLGenerator", 
    "_DictSAXHandler", 
    "_basestring", 
    "_emit", 
    "_process_namespace", 
    "_unicode", 
    "absolute_import", 
    "expat", 
    "lzip", 
    "parse", 
    "unparse"
  ]
}

### xmltodict.AttributesImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "copy", 
    "get", 
    "getLength", 
    "getNameByQName", 
    "getNames", 
    "getQNameByName", 
    "getQNames", 
    "getType", 
    "getValue", 
    "getValueByQName", 
    "has_key", 
    "items", 
    "keys", 
    "values"
  ], 
  "bases": []
}

**Additional Topics:** XML and Game Configuration

### xmltodict.AttributesImpl.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.AttributesImpl"
}

**Additional Topics:** XML and Game Configuration

### xmltodict.AttributesImpl.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.AttributesImpl"
}

**Additional Topics:** XML and Game Configuration

### xmltodict.AttributesImpl.getLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.AttributesImpl"
}

**Additional Topics:** XML and Game Configuration

### xmltodict.AttributesImpl.getNameByQName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.AttributesImpl"
}

**Additional Topics:** XML and Game Configuration

### xmltodict.AttributesImpl.getNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.AttributesImpl"
}

**Additional Topics:** XML and Game Configuration

### xmltodict.AttributesImpl.getQNameByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.AttributesImpl"
}

**Additional Topics:** XML and Game Configuration

### xmltodict.AttributesImpl.getQNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.AttributesImpl"
}

**Additional Topics:** XML and Game Configuration

### xmltodict.AttributesImpl.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.AttributesImpl"
}

**Additional Topics:** XML and Game Configuration

### xmltodict.AttributesImpl.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.AttributesImpl"
}

**Additional Topics:** XML and Game Configuration

### xmltodict.AttributesImpl.getValueByQName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.AttributesImpl"
}

**Additional Topics:** XML and Game Configuration

### xmltodict.AttributesImpl.has_key

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.AttributesImpl"
}

**Additional Topics:** XML and Game Configuration

### xmltodict.AttributesImpl.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.AttributesImpl"
}

**Additional Topics:** XML and Game Configuration

### xmltodict.AttributesImpl.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.AttributesImpl"
}

**Additional Topics:** XML and Game Configuration

### xmltodict.AttributesImpl.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.AttributesImpl"
}

**Additional Topics:** XML and Game Configuration

### xmltodict.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

dict() -> new empty dictionary
dict(mapping) -> new dictionary initialized from a mapping object's
    (key, value) pairs
dict(iterable) -> new dictionary initialized as if via:
    d = {}
    for k, v in iterable:
        d[k] = v
dict(**kwargs) -> new dictionary initialized with the name=value pairs
    in the keyword argument list.  For example:  dict(one=1, two=2)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "clear", 
    "copy", 
    "fromkeys", 
    "get", 
    "has_key", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values", 
    "viewitems", 
    "viewkeys", 
    "viewvalues"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### xmltodict.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.clear() -> None.  Remove all items from D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.OrderedDict"
}

### xmltodict.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.OrderedDict"
}

### xmltodict.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dict.fromkeys(S[,v]) -> New dict with keys from S and values equal to v.
v defaults to None.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.OrderedDict"
}

### xmltodict.OrderedDict.get

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.get(k[,d]) -> D[k] if k in D, else d.  d defaults to None.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.OrderedDict"
}

### xmltodict.OrderedDict.has_key

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.has_key(k) -> True if D has a key k, else False

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.OrderedDict"
}

### xmltodict.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.items() -> list of D's (key, value) pairs, as 2-tuples

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.OrderedDict"
}

### xmltodict.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.iteritems() -> an iterator over the (key, value) items of D

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.OrderedDict"
}

### xmltodict.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.iterkeys() -> an iterator over the keys of D

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.OrderedDict"
}

### xmltodict.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.itervalues() -> an iterator over the values of D

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.OrderedDict"
}

### xmltodict.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.keys() -> list of D's keys

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.OrderedDict"
}

### xmltodict.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.pop(k[,d]) -> v, remove specified key and return the corresponding value.
If key is not found, d is returned if given, otherwise KeyError is raised

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.OrderedDict"
}

### xmltodict.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.popitem() -> (k, v), remove and return some (key, value) pair as a
2-tuple; but raise KeyError if D is empty.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.OrderedDict"
}

### xmltodict.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.setdefault(k[,d]) -> D.get(k,d), also set D[k]=d if k not in D

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.OrderedDict"
}

### xmltodict.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.update([E, ]**F) -> None.  Update D from dict/iterable E and F.
If E present and has a .keys() method, does:     for k in E: D[k] = E[k]
If E present and lacks .keys() method, does:     for (k, v) in E: D[k] = v
In either case, this is followed by: for k in F: D[k] = F[k]

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.OrderedDict"
}

### xmltodict.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.values() -> list of D's values

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.OrderedDict"
}

### xmltodict.OrderedDict.viewitems

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.viewitems() -> a set-like object providing a view on D's items

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.OrderedDict"
}

**Additional Topics:** User Interface

### xmltodict.OrderedDict.viewkeys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.viewkeys() -> a set-like object providing a view on D's keys

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.OrderedDict"
}

**Additional Topics:** User Interface

### xmltodict.OrderedDict.viewvalues

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.viewvalues() -> an object providing a view on D's values

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.OrderedDict"
}

**Additional Topics:** User Interface

### xmltodict.ParsingInterrupted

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

### xmltodict.StringIO

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

StringIO([s]) -- Return a StringIO-like stream for reading or writing

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### xmltodict.XMLGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_qname", 
    "characters", 
    "endDocument", 
    "endElement", 
    "endElementNS", 
    "endPrefixMapping", 
    "ignorableWhitespace", 
    "processingInstruction", 
    "startDocument", 
    "startElement", 
    "startElementNS", 
    "startPrefixMapping"
  ], 
  "bases": [
    "xml.sax.handler.ContentHandler"
  ]
}

### xmltodict.XMLGenerator._qname

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.XMLGenerator"
}

### xmltodict.XMLGenerator.characters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.XMLGenerator"
}

### xmltodict.XMLGenerator.endDocument

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.XMLGenerator"
}

### xmltodict.XMLGenerator.endElement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.XMLGenerator"
}

### xmltodict.XMLGenerator.endElementNS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, qname)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.XMLGenerator"
}

### xmltodict.XMLGenerator.endPrefixMapping

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.XMLGenerator"
}

### xmltodict.XMLGenerator.ignorableWhitespace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.XMLGenerator"
}

### xmltodict.XMLGenerator.processingInstruction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, target, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.XMLGenerator"
}

**Additional Topics:** Platform and System Integration

### xmltodict.XMLGenerator.startDocument

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.XMLGenerator"
}

### xmltodict.XMLGenerator.startElement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, attrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.XMLGenerator"
}

### xmltodict.XMLGenerator.startElementNS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, qname, attrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.XMLGenerator"
}

### xmltodict.XMLGenerator.startPrefixMapping

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefix, uri)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict.XMLGenerator"
}

### xmltodict._DictSAXHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_attrs_to_dict", 
    "_build_name", 
    "_should_force_list", 
    "characters", 
    "endElement", 
    "push_data", 
    "startElement", 
    "startNamespaceDecl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### xmltodict._DictSAXHandler._attrs_to_dict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._DictSAXHandler"
}

**Additional Topics:** Events and Handlers

### xmltodict._DictSAXHandler._build_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, full_name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._DictSAXHandler"
}

**Additional Topics:** Events and Handlers

### xmltodict._DictSAXHandler._should_force_list

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._DictSAXHandler"
}

**Additional Topics:** Events and Handlers

### xmltodict._DictSAXHandler.characters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._DictSAXHandler"
}

**Additional Topics:** Events and Handlers

### xmltodict._DictSAXHandler.endElement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, full_name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._DictSAXHandler"
}

**Additional Topics:** Events and Handlers

### xmltodict._DictSAXHandler.push_data

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, key, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._DictSAXHandler"
}

**Additional Topics:** Events and Handlers

### xmltodict._DictSAXHandler.startElement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, full_name, attrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._DictSAXHandler"
}

**Additional Topics:** Events and Handlers

### xmltodict._DictSAXHandler.startNamespaceDecl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefix, uri)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._DictSAXHandler"
}

**Additional Topics:** Events and Handlers

### xmltodict._basestring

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

### xmltodict._emit

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### xmltodict._process_namespace

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### xmltodict._unicode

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

### xmltodict._unicode._formatter_field_name_split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode._formatter_parser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.capitalize() -> unicode

Return a capitalized version of S, i.e. make the first character
have upper case and the rest lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.center(width[, fillchar]) -> unicode

Return S centered in a Unicode string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.count(sub[, start[, end]]) -> int

Return the number of non-overlapping occurrences of substring sub in
Unicode string S[start:end].  Optional arguments start and end are
interpreted as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.decode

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
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.encode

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
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.endswith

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
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.expandtabs([tabsize]) -> unicode

Return a copy of S where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.find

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
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.format

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.format(*args, **kwargs) -> unicode

Return a formatted version of S, using substitutions from args and kwargs.
The substitutions are identified by braces ('{' and '}').

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.index(sub [,start [,end]]) -> int

Like S.find() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalnum() -> bool

Return True if all characters in S are alphanumeric
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalpha() -> bool

Return True if all characters in S are alphabetic
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.isdecimal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdecimal() -> bool

Return True if there are only decimal characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdigit() -> bool

Return True if all characters in S are digits
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.islower() -> bool

Return True if all cased characters in S are lowercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.isnumeric

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isnumeric() -> bool

Return True if there are only numeric characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isspace() -> bool

Return True if all characters in S are whitespace
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.istitle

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
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isupper() -> bool

Return True if all cased characters in S are uppercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> unicode

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.ljust(width[, fillchar]) -> int

Return S left-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lower() -> unicode

Return a copy of the string S converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lstrip([chars]) -> unicode

Return a copy of the string S with leading whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.partition(sep) -> (head, sep, tail)

Search for the separator sep in S, and return the part before it,
the separator itself, and the part after it.  If the separator is not
found, return S and two empty strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.replace(old, new[, count]) -> unicode

Return a copy of S with all occurrences of substring
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.rfind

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
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rindex(sub [,start [,end]]) -> int

Like S.rfind() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rjust(width[, fillchar]) -> unicode

Return S right-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rpartition(sep) -> (head, sep, tail)

Search for the separator sep in S, starting at the end of S, and return
the part before it, the separator itself, and the part after it.  If the
separator is not found, return two empty strings and S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.rsplit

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
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rstrip([chars]) -> unicode

Return a copy of the string S with trailing whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.split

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
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.splitlines(keepends=False) -> list of strings

Return a list of the lines in S, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.startswith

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
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.strip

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
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.swapcase() -> unicode

Return a copy of S with uppercase characters converted to lowercase
and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.title() -> unicode

Return a titlecased version of S, i.e. words start with title case
characters, all remaining cased characters have lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.translate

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
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.upper() -> unicode

Return a copy of S converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict._unicode.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.zfill(width) -> unicode

Pad a numeric string S with zeros on the left, to fill a field
of the specified width. The string S is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xmltodict._unicode"
}

**Additional Topics:** Localization and Text

### xmltodict.lzip

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]

Return a list of tuples, where each tuple contains the i-th element
from each of the argument sequences.  The returned list is truncated
in length to the length of the shortest argument sequence.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### xmltodict.parse

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### xmltodict.unparse

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- xmltodict.OrderedDict - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- xmltodict.OrderedDict - **DECLARES_METHOD** -> xmltodict.OrderedDict.get (Runtime class dictionary)
- xmltodict.OrderedDict - **DECLARES_METHOD** -> xmltodict.OrderedDict.keys (Runtime class dictionary)
- xmltodict.OrderedDict - **DECLARES_METHOD** -> xmltodict.OrderedDict.update (Runtime class dictionary)
- xmltodict.OrderedDict - **DECLARES_METHOD** -> xmltodict.OrderedDict.pop (Runtime class dictionary)
- xmltodict.OrderedDict - **DECLARES_METHOD** -> xmltodict.OrderedDict.has_key (Runtime class dictionary)
- xmltodict.OrderedDict - **DECLARES_METHOD** -> xmltodict.OrderedDict.viewkeys (Runtime class dictionary)
- xmltodict.OrderedDict - **DECLARES_METHOD** -> xmltodict.OrderedDict.popitem (Runtime class dictionary)
- xmltodict.OrderedDict - **DECLARES_METHOD** -> xmltodict.OrderedDict.copy (Runtime class dictionary)
- xmltodict.OrderedDict - **DECLARES_METHOD** -> xmltodict.OrderedDict.setdefault (Runtime class dictionary)
- xmltodict.OrderedDict - **DECLARES_METHOD** -> xmltodict.OrderedDict.viewitems (Runtime class dictionary)
- xmltodict.OrderedDict - **DECLARES_METHOD** -> xmltodict.OrderedDict.fromkeys (Runtime class dictionary)
- xmltodict.OrderedDict - **DECLARES_METHOD** -> xmltodict.OrderedDict.items (Runtime class dictionary)
- xmltodict.OrderedDict - **DECLARES_METHOD** -> xmltodict.OrderedDict.clear (Runtime class dictionary)
- xmltodict.OrderedDict - **DECLARES_METHOD** -> xmltodict.OrderedDict.viewvalues (Runtime class dictionary)
- xmltodict.OrderedDict - **DECLARES_METHOD** -> xmltodict.OrderedDict.values (Runtime class dictionary)
- xmltodict.OrderedDict - **DECLARES_METHOD** -> xmltodict.OrderedDict.itervalues (Runtime class dictionary)
- xmltodict.OrderedDict - **DECLARES_METHOD** -> xmltodict.OrderedDict.iterkeys (Runtime class dictionary)
- xmltodict.OrderedDict - **DECLARES_METHOD** -> xmltodict.OrderedDict.iteritems (Runtime class dictionary)
- xmltodict - **IMPORTS** -> xml.parsers.expat (Runtime module namespace reference)
- xmltodict.ParsingInterrupted - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- xmltodict._unicode - **INHERITS** -> __builtin__.basestring (Runtime class __bases__)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.upper (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.isnumeric (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.startswith (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.lstrip (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.rpartition (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.replace (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.isdigit (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.endswith (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.splitlines (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.expandtabs (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.strip (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.ljust (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.isdecimal (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.rjust (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.isalnum (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.rindex (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.capitalize (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.format (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.find (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.decode (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.isalpha (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.split (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.rstrip (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode._formatter_parser (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.translate (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.istitle (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.index (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.swapcase (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.islower (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.zfill (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.rsplit (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.encode (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.count (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.lower (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.join (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.center (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.partition (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.rfind (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.isspace (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode._formatter_field_name_split (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.title (Runtime class dictionary)
- xmltodict._unicode - **DECLARES_METHOD** -> xmltodict._unicode.isupper (Runtime class dictionary)
- xmltodict._DictSAXHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- xmltodict._DictSAXHandler - **DECLARES_METHOD** -> xmltodict._DictSAXHandler._build_name (Runtime class dictionary)
- xmltodict._DictSAXHandler - **DECLARES_METHOD** -> xmltodict._DictSAXHandler.endElement (Runtime class dictionary)
- xmltodict._DictSAXHandler - **DECLARES_METHOD** -> xmltodict._DictSAXHandler._attrs_to_dict (Runtime class dictionary)
- xmltodict._DictSAXHandler - **DECLARES_METHOD** -> xmltodict._DictSAXHandler.startNamespaceDecl (Runtime class dictionary)
- xmltodict._DictSAXHandler - **DECLARES_METHOD** -> xmltodict._DictSAXHandler.startElement (Runtime class dictionary)
- xmltodict._DictSAXHandler - **DECLARES_METHOD** -> xmltodict._DictSAXHandler.push_data (Runtime class dictionary)
- xmltodict._DictSAXHandler - **DECLARES_METHOD** -> xmltodict._DictSAXHandler.characters (Runtime class dictionary)
- xmltodict._DictSAXHandler - **DECLARES_METHOD** -> xmltodict._DictSAXHandler._should_force_list (Runtime class dictionary)
- xmltodict.XMLGenerator - **INHERITS** -> xml.sax.handler.ContentHandler (Runtime class __bases__)
- xmltodict.XMLGenerator - **DECLARES_METHOD** -> xmltodict.XMLGenerator.startPrefixMapping (Runtime class dictionary)
- xmltodict.XMLGenerator - **DECLARES_METHOD** -> xmltodict.XMLGenerator.endPrefixMapping (Runtime class dictionary)
- xmltodict.XMLGenerator - **DECLARES_METHOD** -> xmltodict.XMLGenerator.endElementNS (Runtime class dictionary)
- xmltodict.XMLGenerator - **DECLARES_METHOD** -> xmltodict.XMLGenerator.processingInstruction (Runtime class dictionary)
- xmltodict.XMLGenerator - **DECLARES_METHOD** -> xmltodict.XMLGenerator.endElement (Runtime class dictionary)
- xmltodict.XMLGenerator - **DECLARES_METHOD** -> xmltodict.XMLGenerator.startElement (Runtime class dictionary)
- xmltodict.XMLGenerator - **DECLARES_METHOD** -> xmltodict.XMLGenerator.startDocument (Runtime class dictionary)
- xmltodict.XMLGenerator - **DECLARES_METHOD** -> xmltodict.XMLGenerator._qname (Runtime class dictionary)
- xmltodict.XMLGenerator - **DECLARES_METHOD** -> xmltodict.XMLGenerator.characters (Runtime class dictionary)
- xmltodict.XMLGenerator - **DECLARES_METHOD** -> xmltodict.XMLGenerator.endDocument (Runtime class dictionary)
- xmltodict.XMLGenerator - **DECLARES_METHOD** -> xmltodict.XMLGenerator.ignorableWhitespace (Runtime class dictionary)
- xmltodict.XMLGenerator - **DECLARES_METHOD** -> xmltodict.XMLGenerator.startElementNS (Runtime class dictionary)
- xmltodict.AttributesImpl - **DECLARES_METHOD** -> xmltodict.AttributesImpl.getQNameByName (Runtime class dictionary)
- xmltodict.AttributesImpl - **DECLARES_METHOD** -> xmltodict.AttributesImpl.getType (Runtime class dictionary)
- xmltodict.AttributesImpl - **DECLARES_METHOD** -> xmltodict.AttributesImpl.keys (Runtime class dictionary)
- xmltodict.AttributesImpl - **DECLARES_METHOD** -> xmltodict.AttributesImpl.getLength (Runtime class dictionary)
- xmltodict.AttributesImpl - **DECLARES_METHOD** -> xmltodict.AttributesImpl.getValueByQName (Runtime class dictionary)
- xmltodict.AttributesImpl - **DECLARES_METHOD** -> xmltodict.AttributesImpl.getQNames (Runtime class dictionary)
- xmltodict.AttributesImpl - **DECLARES_METHOD** -> xmltodict.AttributesImpl.getValue (Runtime class dictionary)
- xmltodict.AttributesImpl - **DECLARES_METHOD** -> xmltodict.AttributesImpl.getNameByQName (Runtime class dictionary)
- xmltodict.AttributesImpl - **DECLARES_METHOD** -> xmltodict.AttributesImpl.has_key (Runtime class dictionary)
- xmltodict.AttributesImpl - **DECLARES_METHOD** -> xmltodict.AttributesImpl.values (Runtime class dictionary)
- xmltodict.AttributesImpl - **DECLARES_METHOD** -> xmltodict.AttributesImpl.items (Runtime class dictionary)
- xmltodict.AttributesImpl - **DECLARES_METHOD** -> xmltodict.AttributesImpl.get (Runtime class dictionary)
- xmltodict.AttributesImpl - **DECLARES_METHOD** -> xmltodict.AttributesImpl.copy (Runtime class dictionary)
- xmltodict.AttributesImpl - **DECLARES_METHOD** -> xmltodict.AttributesImpl.getNames (Runtime class dictionary)
- xmltodict._basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)