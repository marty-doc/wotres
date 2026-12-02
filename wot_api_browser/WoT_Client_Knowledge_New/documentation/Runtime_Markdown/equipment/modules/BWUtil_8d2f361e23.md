# BWUtil

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/BWUtil
- **Objects:** 81
- **Updated:** 2026-12-02 10:56:43

## Objects

### BWUtil

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/BWUtil.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "ALLOWED_DISTROS", 
    "AsyncReturn", 
    "BigWorld", 
    "ENTERPRISE_LINUX_DISTROS", 
    "ResMgr", 
    "SHORT_NAME_ENTERPRISE_LINUX", 
    "TRACE_MSG", 
    "_AttrAccessor", 
    "_BuiltinsAccessor", 
    "_BwFile", 
    "_ItemAccessor", 
    "_PY2", 
    "_basestring", 
    "_open_accessor", 
    "_unicode", 
    "absolute_import", 
    "builtins", 
    "bwResRelativeIOOpen", 
    "bwResRelativeOpen", 
    "bwResRelativePatch", 
    "bwResReplaceOpen", 
    "extendPath", 
    "finaliseShortNameFromReleaseInfo", 
    "findPlatformName", 
    "getNoarchSuffix", 
    "getPlatformArchitecutre", 
    "getPlatformSuffix", 
    "if_only_component", 
    "if_only_not_component", 
    "io", 
    "longDistroNameToShort", 
    "monkeyPatchFutureOpen", 
    "monkeyPatchOpen", 
    "os", 
    "partial", 
    "platform", 
    "revertPatchedOpen", 
    "sys"
  ]
}

### BWUtil.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication

### BWUtil.SHORT_NAME_ENTERPRISE_LINUX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

el

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Platform and System Integration

### BWUtil.TRACE_MSG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### BWUtil._AttrAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_get", 
    "_set"
  ], 
  "bases": [
    "BWUtil._BuiltinsAccessor"
  ]
}

### BWUtil._AttrAccessor._get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._AttrAccessor"
}

### BWUtil._AttrAccessor._set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._AttrAccessor"
}

### BWUtil._BuiltinsAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_get", 
    "_set", 
    "get", 
    "original", 
    "revert", 
    "set"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model

### BWUtil._BuiltinsAccessor._get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._BuiltinsAccessor"
}

**Additional Topics:** Python API and Object Model

### BWUtil._BuiltinsAccessor._set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._BuiltinsAccessor"
}

**Additional Topics:** Python API and Object Model

### BWUtil._BuiltinsAccessor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._BuiltinsAccessor"
}

**Additional Topics:** Python API and Object Model

### BWUtil._BuiltinsAccessor.original

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BWUtil._BuiltinsAccessor"
}

**Additional Topics:** Python API and Object Model

### BWUtil._BuiltinsAccessor.revert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._BuiltinsAccessor"
}

**Additional Topics:** Python API and Object Model

### BWUtil._BuiltinsAccessor.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._BuiltinsAccessor"
}

**Additional Topics:** Python API and Object Model

### BWUtil._BwFile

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

### BWUtil._ItemAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_get", 
    "_set"
  ], 
  "bases": [
    "BWUtil._BuiltinsAccessor"
  ]
}

### BWUtil._ItemAccessor._get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._ItemAccessor"
}

### BWUtil._ItemAccessor._set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._ItemAccessor"
}

### BWUtil._PY2

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### BWUtil._basestring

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

### BWUtil._open_accessor

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_field_name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_original", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "BWUtil._AttrAccessor"
}

### BWUtil._unicode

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

### BWUtil._unicode._formatter_field_name_split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode._formatter_parser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.capitalize() -> unicode

Return a capitalized version of S, i.e. make the first character
have upper case and the rest lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.center(width[, fillchar]) -> unicode

Return S centered in a Unicode string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.count(sub[, start[, end]]) -> int

Return the number of non-overlapping occurrences of substring sub in
Unicode string S[start:end].  Optional arguments start and end are
interpreted as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.decode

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
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.encode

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
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.endswith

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
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.expandtabs([tabsize]) -> unicode

Return a copy of S where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.find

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
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.format

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.format(*args, **kwargs) -> unicode

Return a formatted version of S, using substitutions from args and kwargs.
The substitutions are identified by braces ('{' and '}').

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.index(sub [,start [,end]]) -> int

Like S.find() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalnum() -> bool

Return True if all characters in S are alphanumeric
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalpha() -> bool

Return True if all characters in S are alphabetic
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.isdecimal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdecimal() -> bool

Return True if there are only decimal characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdigit() -> bool

Return True if all characters in S are digits
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.islower() -> bool

Return True if all cased characters in S are lowercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.isnumeric

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isnumeric() -> bool

Return True if there are only numeric characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isspace() -> bool

Return True if all characters in S are whitespace
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.istitle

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
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isupper() -> bool

Return True if all cased characters in S are uppercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> unicode

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.ljust(width[, fillchar]) -> int

Return S left-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lower() -> unicode

Return a copy of the string S converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lstrip([chars]) -> unicode

Return a copy of the string S with leading whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.partition(sep) -> (head, sep, tail)

Search for the separator sep in S, and return the part before it,
the separator itself, and the part after it.  If the separator is not
found, return S and two empty strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.replace(old, new[, count]) -> unicode

Return a copy of S with all occurrences of substring
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.rfind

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
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rindex(sub [,start [,end]]) -> int

Like S.rfind() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rjust(width[, fillchar]) -> unicode

Return S right-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rpartition(sep) -> (head, sep, tail)

Search for the separator sep in S, starting at the end of S, and return
the part before it, the separator itself, and the part after it.  If the
separator is not found, return two empty strings and S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.rsplit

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
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rstrip([chars]) -> unicode

Return a copy of the string S with trailing whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.split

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
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.splitlines(keepends=False) -> list of strings

Return a list of the lines in S, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.startswith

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
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.strip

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
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.swapcase() -> unicode

Return a copy of S with uppercase characters converted to lowercase
and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.title() -> unicode

Return a titlecased version of S, i.e. words start with title case
characters, all remaining cased characters have lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.translate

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
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.upper() -> unicode

Return a copy of S converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil._unicode.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.zfill(width) -> unicode

Pad a numeric string S with zeros on the left, to fill a field
of the specified width. The string S is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWUtil._unicode"
}

**Additional Topics:** Localization and Text

### BWUtil.bwResRelativeIOOpen

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### BWUtil.bwResRelativeOpen

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### BWUtil.bwResRelativePatch

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (function, name, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### BWUtil.bwResReplaceOpen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### BWUtil.extendPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path, name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

### BWUtil.finaliseShortNameFromReleaseInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (longDistroName, versionStr, releaseName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### BWUtil.findPlatformName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### BWUtil.getNoarchSuffix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### BWUtil.getPlatformArchitecutre

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### BWUtil.getPlatformSuffix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### BWUtil.if_only_component

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*components)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### BWUtil.if_only_not_component

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*components)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### BWUtil.longDistroNameToShort

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (longDistroName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### BWUtil.monkeyPatchFutureOpen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### BWUtil.monkeyPatchOpen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (full_replace=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### BWUtil.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### BWUtil.revertPatchedOpen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- BWUtil._BuiltinsAccessor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BWUtil._BuiltinsAccessor - **DECLARES_METHOD** -> BWUtil._BuiltinsAccessor.set (Runtime class dictionary)
- BWUtil._BuiltinsAccessor - **DECLARES_METHOD** -> BWUtil._BuiltinsAccessor.get (Runtime class dictionary)
- BWUtil._BuiltinsAccessor - **DECLARES_METHOD** -> BWUtil._BuiltinsAccessor.revert (Runtime class dictionary)
- BWUtil._BuiltinsAccessor - **DECLARES_PROPERTY** -> BWUtil._BuiltinsAccessor.original (Runtime property descriptor)
- BWUtil._BuiltinsAccessor - **DECLARES_METHOD** -> BWUtil._BuiltinsAccessor._get (Runtime class dictionary)
- BWUtil._BuiltinsAccessor - **DECLARES_METHOD** -> BWUtil._BuiltinsAccessor._set (Runtime class dictionary)
- BWUtil.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BWUtil.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- BWUtil._AttrAccessor - **INHERITS** -> BWUtil._BuiltinsAccessor (Runtime class __bases__)
- BWUtil._AttrAccessor - **DECLARES_METHOD** -> BWUtil._AttrAccessor._get (Runtime class dictionary)
- BWUtil._AttrAccessor - **DECLARES_METHOD** -> BWUtil._AttrAccessor._set (Runtime class dictionary)
- BWUtil._unicode - **INHERITS** -> __builtin__.basestring (Runtime class __bases__)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.upper (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.isnumeric (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.startswith (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.lstrip (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.rpartition (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.replace (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.isdigit (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.endswith (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.splitlines (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.expandtabs (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.strip (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.ljust (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.isdecimal (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.rjust (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.isalnum (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.rindex (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.capitalize (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.format (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.find (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.decode (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.isalpha (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.split (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.rstrip (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode._formatter_parser (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.translate (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.istitle (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.index (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.swapcase (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.islower (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.zfill (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.rsplit (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.encode (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.count (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.lower (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.join (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.center (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.partition (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.rfind (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.isspace (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode._formatter_field_name_split (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.title (Runtime class dictionary)
- BWUtil._unicode - **DECLARES_METHOD** -> BWUtil._unicode.isupper (Runtime class dictionary)
- BWUtil - **EXPOSES_RUNTIME_INSTANCE** -> BWUtil._AttrAccessor (Instance found in module global namespace)
- BWUtil - **IMPORTS** -> io (Runtime module namespace reference)
- BWUtil._BwFile - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BWUtil - **IMPORTS** -> sys (Runtime module namespace reference)
- BWUtil - **IMPORTS** -> __builtin__ (Runtime module namespace reference)
- BWUtil - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- BWUtil - **IMPORTS** -> platform (Runtime module namespace reference)
- BWUtil._basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BWUtil._ItemAccessor - **INHERITS** -> BWUtil._BuiltinsAccessor (Runtime class __bases__)
- BWUtil._ItemAccessor - **DECLARES_METHOD** -> BWUtil._ItemAccessor._get (Runtime class dictionary)
- BWUtil._ItemAccessor - **DECLARES_METHOD** -> BWUtil._ItemAccessor._set (Runtime class dictionary)
- BWUtil - **IMPORTS** -> os (Runtime module namespace reference)
- BWUtil - **IMPORTS** -> BigWorld (Runtime module namespace reference)