# dict2model.utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/dict2model.utils
- **Objects:** 97
- **Updated:** 2026-12-02 10:58:51

## Objects

### dict2model.utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/dict2model/utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "HOUR", 
    "SoftException", 
    "UTC", 
    "ZERO", 
    "_ISO8601_RE", 
    "_mergeDicts", 
    "absolute_import", 
    "baseStringTypes", 
    "binaryType", 
    "binary_type", 
    "castToNumber", 
    "copy", 
    "datetime", 
    "fromIso", 
    "functools", 
    "isoFormat", 
    "mergeDicts", 
    "re", 
    "string_types", 
    "typing", 
    "utc"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.SoftException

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### dict2model.utils.UTC

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_dst", 
    "_tzname", 
    "_utcoffset", 
    "dst", 
    "fromutc", 
    "localize", 
    "normalize", 
    "tzname", 
    "utcoffset", 
    "zone"
  ], 
  "bases": [
    "datetime.tzinfo"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.UTC.dst

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.UTC"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.UTC.fromutc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.UTC"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.UTC.localize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.UTC"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.UTC.normalize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.UTC"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.UTC.tzname

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.UTC"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.UTC.utcoffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.UTC"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils._mergeDicts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 64, 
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
    "isdigit", 
    "islower", 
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

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType._formatter_field_name_split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType._formatter_parser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.capitalize() -> string

Return a copy of the string S with only its first character
capitalized.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.center(width[, fillchar]) -> string

Return S centered in a string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.count(sub[, start[, end]]) -> int

Return the number of non-overlapping occurrences of substring sub in
string S[start:end].  Optional arguments start and end are interpreted
as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType.decode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.decode([encoding[,errors]]) -> object

Decodes S using the codec registered for encoding. encoding defaults
to the default encoding. errors may be given to set a different error
handling scheme. Default is 'strict' meaning that encoding errors raise
a UnicodeDecodeError. Other possible values are 'ignore' and 'replace'
as well as any other name registered with codecs.register_error that is
able to handle UnicodeDecodeErrors.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### dict2model.utils.binaryType.encode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.encode([encoding[,errors]]) -> object

Encodes S using the codec registered for encoding. encoding defaults
to the default encoding. errors may be given to set a different error
handling scheme. Default is 'strict' meaning that encoding errors raise
a UnicodeEncodeError. Other possible values are 'ignore', 'replace' and
'xmlcharrefreplace' as well as any other name registered with
codecs.register_error that is able to handle UnicodeEncodeErrors.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### dict2model.utils.binaryType.endswith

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
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.expandtabs([tabsize]) -> string

Return a copy of S where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType.find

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
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType.format

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.format(*args, **kwargs) -> string

Return a formatted version of S, using substitutions from args and kwargs.
The substitutions are identified by braces ('{' and '}').

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.index(sub [,start [,end]]) -> int

Like S.find() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalnum() -> bool

Return True if all characters in S are alphanumeric
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalpha() -> bool

Return True if all characters in S are alphabetic
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdigit() -> bool

Return True if all characters in S are digits
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.islower() -> bool

Return True if all cased characters in S are lowercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isspace() -> bool

Return True if all characters in S are whitespace
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType.istitle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.istitle() -> bool

Return True if S is a titlecased string and there is at least one
character in S, i.e. uppercase characters may only follow uncased
characters and lowercase characters only cased ones. Return False
otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isupper() -> bool

Return True if all cased characters in S are uppercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> string

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.ljust(width[, fillchar]) -> string

Return S left-justified in a string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lower() -> string

Return a copy of the string S converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lstrip([chars]) -> string or unicode

Return a copy of the string S with leading whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is unicode, S will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### dict2model.utils.binaryType.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.partition(sep) -> (head, sep, tail)

Search for the separator sep in S, and return the part before it,
the separator itself, and the part after it.  If the separator is not
found, return S and two empty strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.replace(old, new[, count]) -> string

Return a copy of string S with all occurrences of substring
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType.rfind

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
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rindex(sub [,start [,end]]) -> int

Like S.rfind() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rjust(width[, fillchar]) -> string

Return S right-justified in a string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rpartition(sep) -> (head, sep, tail)

Search for the separator sep in S, starting at the end of S, and return
the part before it, the separator itself, and the part after it.  If the
separator is not found, return two empty strings and S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType.rsplit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rsplit([sep [,maxsplit]]) -> list of strings

Return a list of the words in the string S, using sep as the
delimiter string, starting at the end of the string and working
to the front.  If maxsplit is given, at most maxsplit splits are
done. If sep is not specified or is None, any whitespace string
is a separator.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rstrip([chars]) -> string or unicode

Return a copy of the string S with trailing whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is unicode, S will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### dict2model.utils.binaryType.split

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.split([sep [,maxsplit]]) -> list of strings

Return a list of the words in the string S, using sep as the
delimiter string.  If maxsplit is given, at most maxsplit
splits are done. If sep is not specified or is None, any
whitespace string is a separator and empty strings are removed
from the result.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.splitlines(keepends=False) -> list of strings

Return a list of the lines in S, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType.startswith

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
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType.strip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.strip([chars]) -> string or unicode

Return a copy of the string S with leading and trailing
whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is unicode, S will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### dict2model.utils.binaryType.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.swapcase() -> string

Return a copy of the string S with uppercase characters
converted to lowercase and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.title() -> string

Return a titlecased version of S, i.e. words start with uppercase
characters, all remaining cased characters have lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType.translate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.translate(table [,deletechars]) -> string

Return a copy of the string S, where all characters occurring
in the optional argument deletechars are removed, and the
remaining characters have been mapped through the given
translation table, which must be a string of length 256 or None.
If the table argument is None, no translation is applied and
the operation simply removes the characters in deletechars.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### dict2model.utils.binaryType.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.upper() -> string

Return a copy of the string S converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binaryType.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.zfill(width) -> string

Pad a numeric string S with zeros on the left, to fill a field
of the specified width.  The string S is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binaryType"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 64, 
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
    "isdigit", 
    "islower", 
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

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type._formatter_field_name_split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type._formatter_parser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.capitalize() -> string

Return a copy of the string S with only its first character
capitalized.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.center(width[, fillchar]) -> string

Return S centered in a string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.count(sub[, start[, end]]) -> int

Return the number of non-overlapping occurrences of substring sub in
string S[start:end].  Optional arguments start and end are interpreted
as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type.decode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.decode([encoding[,errors]]) -> object

Decodes S using the codec registered for encoding. encoding defaults
to the default encoding. errors may be given to set a different error
handling scheme. Default is 'strict' meaning that encoding errors raise
a UnicodeDecodeError. Other possible values are 'ignore' and 'replace'
as well as any other name registered with codecs.register_error that is
able to handle UnicodeDecodeErrors.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### dict2model.utils.binary_type.encode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.encode([encoding[,errors]]) -> object

Encodes S using the codec registered for encoding. encoding defaults
to the default encoding. errors may be given to set a different error
handling scheme. Default is 'strict' meaning that encoding errors raise
a UnicodeEncodeError. Other possible values are 'ignore', 'replace' and
'xmlcharrefreplace' as well as any other name registered with
codecs.register_error that is able to handle UnicodeEncodeErrors.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### dict2model.utils.binary_type.endswith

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
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.expandtabs([tabsize]) -> string

Return a copy of S where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type.find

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
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type.format

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.format(*args, **kwargs) -> string

Return a formatted version of S, using substitutions from args and kwargs.
The substitutions are identified by braces ('{' and '}').

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.index(sub [,start [,end]]) -> int

Like S.find() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalnum() -> bool

Return True if all characters in S are alphanumeric
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalpha() -> bool

Return True if all characters in S are alphabetic
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdigit() -> bool

Return True if all characters in S are digits
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.islower() -> bool

Return True if all cased characters in S are lowercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isspace() -> bool

Return True if all characters in S are whitespace
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type.istitle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.istitle() -> bool

Return True if S is a titlecased string and there is at least one
character in S, i.e. uppercase characters may only follow uncased
characters and lowercase characters only cased ones. Return False
otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isupper() -> bool

Return True if all cased characters in S are uppercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> string

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.ljust(width[, fillchar]) -> string

Return S left-justified in a string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lower() -> string

Return a copy of the string S converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lstrip([chars]) -> string or unicode

Return a copy of the string S with leading whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is unicode, S will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### dict2model.utils.binary_type.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.partition(sep) -> (head, sep, tail)

Search for the separator sep in S, and return the part before it,
the separator itself, and the part after it.  If the separator is not
found, return S and two empty strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.replace(old, new[, count]) -> string

Return a copy of string S with all occurrences of substring
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type.rfind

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
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rindex(sub [,start [,end]]) -> int

Like S.rfind() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rjust(width[, fillchar]) -> string

Return S right-justified in a string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rpartition(sep) -> (head, sep, tail)

Search for the separator sep in S, starting at the end of S, and return
the part before it, the separator itself, and the part after it.  If the
separator is not found, return two empty strings and S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type.rsplit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rsplit([sep [,maxsplit]]) -> list of strings

Return a list of the words in the string S, using sep as the
delimiter string, starting at the end of the string and working
to the front.  If maxsplit is given, at most maxsplit splits are
done. If sep is not specified or is None, any whitespace string
is a separator.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rstrip([chars]) -> string or unicode

Return a copy of the string S with trailing whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is unicode, S will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### dict2model.utils.binary_type.split

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.split([sep [,maxsplit]]) -> list of strings

Return a list of the words in the string S, using sep as the
delimiter string.  If maxsplit is given, at most maxsplit
splits are done. If sep is not specified or is None, any
whitespace string is a separator and empty strings are removed
from the result.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.splitlines(keepends=False) -> list of strings

Return a list of the lines in S, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type.startswith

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
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type.strip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.strip([chars]) -> string or unicode

Return a copy of the string S with leading and trailing
whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is unicode, S will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### dict2model.utils.binary_type.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.swapcase() -> string

Return a copy of the string S with uppercase characters
converted to lowercase and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.title() -> string

Return a titlecased version of S, i.e. words start with uppercase
characters, all remaining cased characters have lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type.translate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.translate(table [,deletechars]) -> string

Return a copy of the string S, where all characters occurring
in the optional argument deletechars are removed, and the
remaining characters have been mapped through the given
translation table, which must be a string of length 256 or None.
If the table argument is None, no translation is applied and
the operation simply removes the characters in deletechars.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### dict2model.utils.binary_type.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.upper() -> string

Return a copy of the string S converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.binary_type.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.zfill(width) -> string

Pad a numeric string S with zeros on the left, to fill a field
of the specified width.  The string S is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.utils.binary_type"
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.castToNumber

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.fromIso

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dateString)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.isoFormat

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.mergeDicts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### dict2model.utils.utc

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "dict2model.utils.UTC"
}

**Additional Topics:** Equipment and Consumables

## Relationships

- dict2model.utils.UTC - **INHERITS** -> datetime.tzinfo (Runtime class __bases__)
- dict2model.utils.UTC - **DECLARES_METHOD** -> dict2model.utils.UTC.normalize (Runtime class dictionary)
- dict2model.utils.UTC - **DECLARES_METHOD** -> dict2model.utils.UTC.fromutc (Runtime class dictionary)
- dict2model.utils.UTC - **DECLARES_METHOD** -> dict2model.utils.UTC.dst (Runtime class dictionary)
- dict2model.utils.UTC - **DECLARES_METHOD** -> dict2model.utils.UTC.utcoffset (Runtime class dictionary)
- dict2model.utils.UTC - **DECLARES_METHOD** -> dict2model.utils.UTC.tzname (Runtime class dictionary)
- dict2model.utils.UTC - **DECLARES_METHOD** -> dict2model.utils.UTC.localize (Runtime class dictionary)
- dict2model.utils - **IMPORTS** -> functools (Runtime module namespace reference)
- dict2model.utils - **IMPORTS** -> typing (Runtime module namespace reference)
- dict2model.utils - **IMPORTS** -> datetime (Runtime module namespace reference)
- dict2model.utils.binaryType - **INHERITS** -> __builtin__.basestring (Runtime class __bases__)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.upper (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.startswith (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.lstrip (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.capitalize (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.rpartition (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.replace (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.endswith (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.splitlines (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.expandtabs (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.strip (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.isdigit (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.ljust (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.index (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.isalnum (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.rindex (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.format (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.find (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.decode (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.isalpha (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.split (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.rstrip (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.encode (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType._formatter_parser (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.translate (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.istitle (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.rjust (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.swapcase (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.islower (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.zfill (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.rsplit (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.count (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.lower (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.join (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.center (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.partition (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.rfind (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.isspace (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType._formatter_field_name_split (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.title (Runtime class dictionary)
- dict2model.utils.binaryType - **DECLARES_METHOD** -> dict2model.utils.binaryType.isupper (Runtime class dictionary)
- dict2model.utils.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- dict2model.utils - **EXPOSES_RUNTIME_INSTANCE** -> dict2model.utils.UTC (Instance found in module global namespace)
- dict2model.utils.binary_type - **INHERITS** -> __builtin__.basestring (Runtime class __bases__)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.upper (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.startswith (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.lstrip (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.capitalize (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.rpartition (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.replace (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.endswith (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.splitlines (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.expandtabs (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.strip (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.isdigit (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.ljust (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.index (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.isalnum (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.rindex (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.format (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.find (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.decode (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.isalpha (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.split (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.rstrip (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.encode (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type._formatter_parser (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.translate (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.istitle (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.rjust (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.swapcase (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.islower (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.zfill (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.rsplit (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.count (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.lower (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.join (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.center (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.partition (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.rfind (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.isspace (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type._formatter_field_name_split (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.title (Runtime class dictionary)
- dict2model.utils.binary_type - **DECLARES_METHOD** -> dict2model.utils.binary_type.isupper (Runtime class dictionary)
- dict2model.utils - **IMPORTS** -> copy (Runtime module namespace reference)
- dict2model.utils - **IMPORTS** -> re (Runtime module namespace reference)