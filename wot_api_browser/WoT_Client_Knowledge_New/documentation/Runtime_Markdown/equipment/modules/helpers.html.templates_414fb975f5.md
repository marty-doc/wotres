# helpers.html.templates

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/helpers.html.templates
- **Objects:** 62
- **Updated:** 2026-12-02 11:18:16

## Objects

### helpers.html.templates

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/html/templates.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "Collection", 
    "DummyTemplate", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "ResMgr", 
    "TYPE_CHECKING", 
    "Template", 
    "XMLCollection", 
    "absolute_import", 
    "defaultdict", 
    "html", 
    "unicode"
  ]
}

### helpers.html.templates.Collection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_make", 
    "format", 
    "load", 
    "unload"
  ], 
  "bases": [
    "collections.defaultdict"
  ]
}

### helpers.html.templates.Collection._make

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.Collection"
}

### helpers.html.templates.Collection.format

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.Collection"
}

### helpers.html.templates.Collection.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.Collection"
}

### helpers.html.templates.Collection.unload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.Collection"
}

### helpers.html.templates.DummyTemplate

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "format"
  ], 
  "bases": [
    "helpers.html.templates.Template"
  ]
}

### helpers.html.templates.DummyTemplate.format

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.DummyTemplate"
}

### helpers.html.templates.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### helpers.html.templates.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.html.templates.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### helpers.html.templates.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### helpers.html.templates.Template

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "format"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.html.templates.Template.format

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.Template"
}

### helpers.html.templates.XMLCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_make", 
    "load"
  ], 
  "bases": [
    "helpers.html.templates.Collection"
  ]
}

### helpers.html.templates.XMLCollection._make

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.XMLCollection"
}

### helpers.html.templates.XMLCollection.load

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.XMLCollection"
}

### helpers.html.templates.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication

### helpers.html.templates.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.defaultdict"
}

### helpers.html.templates.unicode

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

### helpers.html.templates.unicode._formatter_field_name_split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode._formatter_parser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.capitalize() -> unicode

Return a capitalized version of S, i.e. make the first character
have upper case and the rest lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.center(width[, fillchar]) -> unicode

Return S centered in a Unicode string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.count(sub[, start[, end]]) -> int

Return the number of non-overlapping occurrences of substring sub in
Unicode string S[start:end].  Optional arguments start and end are
interpreted as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.decode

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
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.encode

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
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.endswith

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
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.expandtabs([tabsize]) -> unicode

Return a copy of S where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.find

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
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.format

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.format(*args, **kwargs) -> unicode

Return a formatted version of S, using substitutions from args and kwargs.
The substitutions are identified by braces ('{' and '}').

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.index(sub [,start [,end]]) -> int

Like S.find() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalnum() -> bool

Return True if all characters in S are alphanumeric
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalpha() -> bool

Return True if all characters in S are alphabetic
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.isdecimal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdecimal() -> bool

Return True if there are only decimal characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdigit() -> bool

Return True if all characters in S are digits
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.islower() -> bool

Return True if all cased characters in S are lowercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.isnumeric

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isnumeric() -> bool

Return True if there are only numeric characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isspace() -> bool

Return True if all characters in S are whitespace
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.istitle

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
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isupper() -> bool

Return True if all cased characters in S are uppercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> unicode

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.ljust(width[, fillchar]) -> int

Return S left-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lower() -> unicode

Return a copy of the string S converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lstrip([chars]) -> unicode

Return a copy of the string S with leading whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.partition(sep) -> (head, sep, tail)

Search for the separator sep in S, and return the part before it,
the separator itself, and the part after it.  If the separator is not
found, return S and two empty strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.replace(old, new[, count]) -> unicode

Return a copy of S with all occurrences of substring
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.rfind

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
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rindex(sub [,start [,end]]) -> int

Like S.rfind() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rjust(width[, fillchar]) -> unicode

Return S right-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rpartition(sep) -> (head, sep, tail)

Search for the separator sep in S, starting at the end of S, and return
the part before it, the separator itself, and the part after it.  If the
separator is not found, return two empty strings and S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.rsplit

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
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rstrip([chars]) -> unicode

Return a copy of the string S with trailing whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.split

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
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.splitlines(keepends=False) -> list of strings

Return a list of the lines in S, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.startswith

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
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.strip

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
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.swapcase() -> unicode

Return a copy of S with uppercase characters converted to lowercase
and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.title() -> unicode

Return a titlecased version of S, i.e. words start with title case
characters, all remaining cased characters have lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.translate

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
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.upper() -> unicode

Return a copy of S converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

### helpers.html.templates.unicode.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.zfill(width) -> unicode

Pad a numeric string S with zeros on the left, to fill a field
of the specified width. The string S is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.html.templates.unicode"
}

**Additional Topics:** Localization and Text

## Relationships

- helpers.html.templates.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- helpers.html.templates.defaultdict - **DECLARES_METHOD** -> helpers.html.templates.defaultdict.copy (Runtime class dictionary)
- helpers.html.templates.XMLCollection - **INHERITS** -> helpers.html.templates.Collection (Runtime class __bases__)
- helpers.html.templates.XMLCollection - **DECLARES_METHOD** -> helpers.html.templates.XMLCollection.load (Runtime class dictionary)
- helpers.html.templates.XMLCollection - **DECLARES_METHOD** -> helpers.html.templates.XMLCollection._make (Runtime class dictionary)
- helpers.html.templates.Collection - **INHERITS** -> collections.defaultdict (Runtime class __bases__)
- helpers.html.templates.Collection - **DECLARES_METHOD** -> helpers.html.templates.Collection.load (Runtime class dictionary)
- helpers.html.templates.Collection - **DECLARES_METHOD** -> helpers.html.templates.Collection.unload (Runtime class dictionary)
- helpers.html.templates.Collection - **DECLARES_METHOD** -> helpers.html.templates.Collection._make (Runtime class dictionary)
- helpers.html.templates.Collection - **DECLARES_METHOD** -> helpers.html.templates.Collection.format (Runtime class dictionary)
- helpers.html.templates.Template - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.html.templates.Template - **DECLARES_METHOD** -> helpers.html.templates.Template.format (Runtime class dictionary)
- helpers.html.templates - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- helpers.html.templates - **IMPORTS** -> helpers.html (Runtime module namespace reference)
- helpers.html.templates.unicode - **INHERITS** -> __builtin__.basestring (Runtime class __bases__)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.upper (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.isnumeric (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.startswith (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.lstrip (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.rpartition (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.replace (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.isdigit (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.endswith (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.splitlines (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.expandtabs (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.strip (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.ljust (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.isdecimal (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.rjust (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.isalnum (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.rindex (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.capitalize (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.format (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.find (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.decode (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.isalpha (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.split (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.rstrip (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode._formatter_parser (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.translate (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.istitle (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.index (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.swapcase (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.islower (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.zfill (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.rsplit (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.encode (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.count (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.lower (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.join (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.center (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.partition (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.rfind (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.isspace (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode._formatter_field_name_split (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.title (Runtime class dictionary)
- helpers.html.templates.unicode - **DECLARES_METHOD** -> helpers.html.templates.unicode.isupper (Runtime class dictionary)
- helpers.html.templates.DummyTemplate - **INHERITS** -> helpers.html.templates.Template (Runtime class __bases__)
- helpers.html.templates.DummyTemplate - **DECLARES_METHOD** -> helpers.html.templates.DummyTemplate.format (Runtime class dictionary)