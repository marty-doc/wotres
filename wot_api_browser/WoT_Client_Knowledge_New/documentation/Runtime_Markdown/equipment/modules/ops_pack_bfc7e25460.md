# ops_pack

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/ops_pack
- **Objects:** 62
- **Updated:** 2026-12-02 11:22:24

## Objects

### ops_pack

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/ops_pack.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "MAX_PASCAL_STRING_LEN", 
    "OpsPacker", 
    "OpsUnpacker", 
    "SoftException", 
    "absolute_import", 
    "initOpsFormatDef", 
    "iteritems", 
    "packPascalString", 
    "struct", 
    "truncate_utf8", 
    "unicode", 
    "unpackPascalString", 
    "xrange"
  ]
}

### ops_pack.MAX_PASCAL_STRING_LEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

65535

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### ops_pack.OpsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_appendOp", 
    "_getOpPack", 
    "popPackedOps", 
    "storeOp"
  ], 
  "bases": []
}

### ops_pack.OpsPacker._appendOp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, op, packedArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.OpsPacker"
}

### ops_pack.OpsPacker._getOpPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, op, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.OpsPacker"
}

### ops_pack.OpsPacker.popPackedOps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.OpsPacker"
}

### ops_pack.OpsPacker.storeOp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, op, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.OpsPacker"
}

**Additional Topics:** Store and Purchases

### ops_pack.OpsUnpacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_appendOp", 
    "_onUnpackedOp", 
    "storeOp", 
    "unpackOps"
  ], 
  "bases": []
}

### ops_pack.OpsUnpacker._appendOp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, op, packedArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.OpsUnpacker"
}

### ops_pack.OpsUnpacker._onUnpackedOp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, opCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.OpsUnpacker"
}

### ops_pack.OpsUnpacker.storeOp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, op, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.OpsUnpacker"
}

**Additional Topics:** Store and Purchases

### ops_pack.OpsUnpacker.unpackOps

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.OpsUnpacker"
}

### ops_pack.SoftException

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

**Additional Topics:** Logging and Diagnostics

### ops_pack.initOpsFormatDef

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (opsFormatDefs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### ops_pack.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### ops_pack.packPascalString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### ops_pack.truncate_utf8

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (utf8str, maxbytes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### ops_pack.unicode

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

### ops_pack.unicode._formatter_field_name_split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode._formatter_parser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.capitalize() -> unicode

Return a capitalized version of S, i.e. make the first character
have upper case and the rest lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.center(width[, fillchar]) -> unicode

Return S centered in a Unicode string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.count(sub[, start[, end]]) -> int

Return the number of non-overlapping occurrences of substring sub in
Unicode string S[start:end].  Optional arguments start and end are
interpreted as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.decode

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
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.encode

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
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.endswith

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
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.expandtabs([tabsize]) -> unicode

Return a copy of S where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.find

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
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.format

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.format(*args, **kwargs) -> unicode

Return a formatted version of S, using substitutions from args and kwargs.
The substitutions are identified by braces ('{' and '}').

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.index(sub [,start [,end]]) -> int

Like S.find() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalnum() -> bool

Return True if all characters in S are alphanumeric
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalpha() -> bool

Return True if all characters in S are alphabetic
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.isdecimal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdecimal() -> bool

Return True if there are only decimal characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdigit() -> bool

Return True if all characters in S are digits
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.islower() -> bool

Return True if all cased characters in S are lowercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.isnumeric

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isnumeric() -> bool

Return True if there are only numeric characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isspace() -> bool

Return True if all characters in S are whitespace
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.istitle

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
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isupper() -> bool

Return True if all cased characters in S are uppercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> unicode

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.ljust(width[, fillchar]) -> int

Return S left-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lower() -> unicode

Return a copy of the string S converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lstrip([chars]) -> unicode

Return a copy of the string S with leading whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.partition(sep) -> (head, sep, tail)

Search for the separator sep in S, and return the part before it,
the separator itself, and the part after it.  If the separator is not
found, return S and two empty strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.replace(old, new[, count]) -> unicode

Return a copy of S with all occurrences of substring
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.rfind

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
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rindex(sub [,start [,end]]) -> int

Like S.rfind() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rjust(width[, fillchar]) -> unicode

Return S right-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rpartition(sep) -> (head, sep, tail)

Search for the separator sep in S, starting at the end of S, and return
the part before it, the separator itself, and the part after it.  If the
separator is not found, return two empty strings and S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.rsplit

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
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rstrip([chars]) -> unicode

Return a copy of the string S with trailing whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.split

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
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.splitlines(keepends=False) -> list of strings

Return a list of the lines in S, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.startswith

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
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.strip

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
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.swapcase() -> unicode

Return a copy of S with uppercase characters converted to lowercase
and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.title() -> unicode

Return a titlecased version of S, i.e. words start with title case
characters, all remaining cased characters have lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.translate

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
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.upper() -> unicode

Return a copy of S converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unicode.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.zfill(width) -> unicode

Pad a numeric string S with zeros on the left, to fill a field
of the specified width. The string S is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ops_pack.unicode"
}

**Additional Topics:** Localization and Text

### ops_pack.unpackPascalString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### ops_pack.xrange

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Relationships

- ops_pack - **IMPORTS** -> struct (Runtime module namespace reference)
- ops_pack.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ops_pack.OpsPacker - **DECLARES_METHOD** -> ops_pack.OpsPacker._getOpPack (Runtime class dictionary)
- ops_pack.OpsPacker - **DECLARES_METHOD** -> ops_pack.OpsPacker.popPackedOps (Runtime class dictionary)
- ops_pack.OpsPacker - **DECLARES_METHOD** -> ops_pack.OpsPacker._appendOp (Runtime class dictionary)
- ops_pack.OpsPacker - **DECLARES_METHOD** -> ops_pack.OpsPacker.storeOp (Runtime class dictionary)
- ops_pack.OpsUnpacker - **DECLARES_METHOD** -> ops_pack.OpsUnpacker.unpackOps (Runtime class dictionary)
- ops_pack.OpsUnpacker - **DECLARES_METHOD** -> ops_pack.OpsUnpacker._appendOp (Runtime class dictionary)
- ops_pack.OpsUnpacker - **DECLARES_METHOD** -> ops_pack.OpsUnpacker._onUnpackedOp (Runtime class dictionary)
- ops_pack.OpsUnpacker - **DECLARES_METHOD** -> ops_pack.OpsUnpacker.storeOp (Runtime class dictionary)
- ops_pack.unicode - **INHERITS** -> __builtin__.basestring (Runtime class __bases__)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.upper (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.isnumeric (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.startswith (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.lstrip (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.rpartition (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.replace (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.isdigit (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.endswith (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.splitlines (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.expandtabs (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.strip (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.ljust (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.isdecimal (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.rjust (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.isalnum (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.rindex (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.capitalize (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.format (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.find (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.decode (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.isalpha (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.split (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.rstrip (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode._formatter_parser (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.translate (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.istitle (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.index (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.swapcase (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.islower (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.zfill (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.rsplit (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.encode (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.count (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.lower (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.join (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.center (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.partition (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.rfind (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.isspace (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode._formatter_field_name_split (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.title (Runtime class dictionary)
- ops_pack.unicode - **DECLARES_METHOD** -> ops_pack.unicode.isupper (Runtime class dictionary)
- ops_pack.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)