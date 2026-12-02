# future.types.newbytes

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/future.types.newbytes
- **Objects:** 79
- **Updated:** 2026-12-02 11:00:01

## Objects

### future.types.newbytes

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/site-packages/future-1.0.0/future/types/newbytes.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BaseNewBytes", 
    "Integral", 
    "Iterable", 
    "PY2", 
    "PY3", 
    "_builtin_bytes", 
    "_newchr", 
    "copy", 
    "isbytes", 
    "issubset", 
    "istext", 
    "newbytes", 
    "newobject", 
    "no", 
    "string", 
    "with_metaclass"
  ]
}

### future.types.newbytes.BaseNewBytes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.type"
  ]
}

### future.types.newbytes.Integral

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "denominator", 
    "numerator"
  ], 
  "bases": [
    "numbers.Rational"
  ]
}

### future.types.newbytes.Integral.denominator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.types.newbytes.Integral"
}

### future.types.newbytes.Integral.numerator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.types.newbytes.Integral"
}

### future.types.newbytes.Iterable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.types.newbytes.PY2

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### future.types.newbytes.PY3

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### future.types.newbytes._builtin_bytes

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

### future.types.newbytes._builtin_bytes._formatter_field_name_split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes._builtin_bytes"
}

### future.types.newbytes._builtin_bytes._formatter_parser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes._builtin_bytes"
}

### future.types.newbytes._builtin_bytes.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.capitalize() -> string

Return a copy of the string S with only its first character
capitalized.

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes._builtin_bytes"
}

### future.types.newbytes._builtin_bytes.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.center(width[, fillchar]) -> string

Return S centered in a string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes._builtin_bytes"
}

### future.types.newbytes._builtin_bytes.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.count(sub[, start[, end]]) -> int

Return the number of non-overlapping occurrences of substring sub in
string S[start:end].  Optional arguments start and end are interpreted
as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes._builtin_bytes"
}

### future.types.newbytes._builtin_bytes.decode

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
  "owner_class": "future.types.newbytes._builtin_bytes"
}

**Additional Topics:** Localization and Text

### future.types.newbytes._builtin_bytes.encode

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
  "owner_class": "future.types.newbytes._builtin_bytes"
}

**Additional Topics:** Localization and Text

### future.types.newbytes._builtin_bytes.endswith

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
  "owner_class": "future.types.newbytes._builtin_bytes"
}

### future.types.newbytes._builtin_bytes.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.expandtabs([tabsize]) -> string

Return a copy of S where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes._builtin_bytes"
}

### future.types.newbytes._builtin_bytes.find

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
  "owner_class": "future.types.newbytes._builtin_bytes"
}

### future.types.newbytes._builtin_bytes.format

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.format(*args, **kwargs) -> string

Return a formatted version of S, using substitutions from args and kwargs.
The substitutions are identified by braces ('{' and '}').

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes._builtin_bytes"
}

### future.types.newbytes._builtin_bytes.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.index(sub [,start [,end]]) -> int

Like S.find() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes._builtin_bytes"
}

### future.types.newbytes._builtin_bytes.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalnum() -> bool

Return True if all characters in S are alphanumeric
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes._builtin_bytes"
}

### future.types.newbytes._builtin_bytes.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalpha() -> bool

Return True if all characters in S are alphabetic
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes._builtin_bytes"
}

### future.types.newbytes._builtin_bytes.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdigit() -> bool

Return True if all characters in S are digits
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes._builtin_bytes"
}

### future.types.newbytes._builtin_bytes.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.islower() -> bool

Return True if all cased characters in S are lowercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes._builtin_bytes"
}

### future.types.newbytes._builtin_bytes.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isspace() -> bool

Return True if all characters in S are whitespace
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes._builtin_bytes"
}

### future.types.newbytes._builtin_bytes.istitle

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
  "owner_class": "future.types.newbytes._builtin_bytes"
}

### future.types.newbytes._builtin_bytes.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isupper() -> bool

Return True if all cased characters in S are uppercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes._builtin_bytes"
}

### future.types.newbytes._builtin_bytes.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> string

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes._builtin_bytes"
}

### future.types.newbytes._builtin_bytes.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.ljust(width[, fillchar]) -> string

Return S left-justified in a string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes._builtin_bytes"
}

### future.types.newbytes._builtin_bytes.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lower() -> string

Return a copy of the string S converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes._builtin_bytes"
}

### future.types.newbytes._builtin_bytes.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lstrip([chars]) -> string or unicode

Return a copy of the string S with leading whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is unicode, S will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes._builtin_bytes"
}

**Additional Topics:** Localization and Text

### future.types.newbytes._builtin_bytes.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.partition(sep) -> (head, sep, tail)

Search for the separator sep in S, and return the part before it,
the separator itself, and the part after it.  If the separator is not
found, return S and two empty strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes._builtin_bytes"
}

### future.types.newbytes._builtin_bytes.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.replace(old, new[, count]) -> string

Return a copy of string S with all occurrences of substring
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes._builtin_bytes"
}

### future.types.newbytes._builtin_bytes.rfind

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
  "owner_class": "future.types.newbytes._builtin_bytes"
}

### future.types.newbytes._builtin_bytes.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rindex(sub [,start [,end]]) -> int

Like S.rfind() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes._builtin_bytes"
}

### future.types.newbytes._builtin_bytes.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rjust(width[, fillchar]) -> string

Return S right-justified in a string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes._builtin_bytes"
}

### future.types.newbytes._builtin_bytes.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rpartition(sep) -> (head, sep, tail)

Search for the separator sep in S, starting at the end of S, and return
the part before it, the separator itself, and the part after it.  If the
separator is not found, return two empty strings and S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes._builtin_bytes"
}

### future.types.newbytes._builtin_bytes.rsplit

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
  "owner_class": "future.types.newbytes._builtin_bytes"
}

### future.types.newbytes._builtin_bytes.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rstrip([chars]) -> string or unicode

Return a copy of the string S with trailing whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is unicode, S will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes._builtin_bytes"
}

**Additional Topics:** Localization and Text

### future.types.newbytes._builtin_bytes.split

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
  "owner_class": "future.types.newbytes._builtin_bytes"
}

### future.types.newbytes._builtin_bytes.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.splitlines(keepends=False) -> list of strings

Return a list of the lines in S, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes._builtin_bytes"
}

### future.types.newbytes._builtin_bytes.startswith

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
  "owner_class": "future.types.newbytes._builtin_bytes"
}

### future.types.newbytes._builtin_bytes.strip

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
  "owner_class": "future.types.newbytes._builtin_bytes"
}

**Additional Topics:** Localization and Text

### future.types.newbytes._builtin_bytes.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.swapcase() -> string

Return a copy of the string S with uppercase characters
converted to lowercase and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes._builtin_bytes"
}

### future.types.newbytes._builtin_bytes.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.title() -> string

Return a titlecased version of S, i.e. words start with uppercase
characters, all remaining cased characters have lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes._builtin_bytes"
}

### future.types.newbytes._builtin_bytes.translate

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
  "owner_class": "future.types.newbytes._builtin_bytes"
}

**Additional Topics:** Localization and Text, Missions and Objectives

### future.types.newbytes._builtin_bytes.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.upper() -> string

Return a copy of the string S converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes._builtin_bytes"
}

### future.types.newbytes._builtin_bytes.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.zfill(width) -> string

Pad a numeric string S with zeros on the left, to fill a field
of the specified width.  The string S is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes._builtin_bytes"
}

### future.types.newbytes._newchr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### future.types.newbytes.isbytes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### future.types.newbytes.issubset

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (list1, list2)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### future.types.newbytes.istext

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### future.types.newbytes.newbytes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "decode", 
    "encode", 
    "endswith", 
    "find", 
    "fromhex", 
    "index", 
    "join", 
    "lower", 
    "maketrans", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "unorderable_err", 
    "upper"
  ], 
  "bases": [
    "__builtin__.str"
  ]
}

### future.types.newbytes.newbytes.decode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes.newbytes"
}

### future.types.newbytes.newbytes.encode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes.newbytes"
}

### future.types.newbytes.newbytes.endswith

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes.newbytes"
}

### future.types.newbytes.newbytes.find

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes.newbytes"
}

### future.types.newbytes.newbytes.fromhex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, string)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes.newbytes"
}

### future.types.newbytes.newbytes.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes.newbytes"
}

### future.types.newbytes.newbytes.join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iterable_of_bytes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes.newbytes"
}

### future.types.newbytes.newbytes.lower

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes.newbytes"
}

### future.types.newbytes.newbytes.maketrans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes.newbytes"
}

### future.types.newbytes.newbytes.partition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes.newbytes"
}

### future.types.newbytes.newbytes.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes.newbytes"
}

### future.types.newbytes.newbytes.rfind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes.newbytes"
}

### future.types.newbytes.newbytes.rindex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes.newbytes"
}

### future.types.newbytes.newbytes.rpartition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes.newbytes"
}

### future.types.newbytes.newbytes.rsplit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes.newbytes"
}

### future.types.newbytes.newbytes.rstrip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes.newbytes"
}

### future.types.newbytes.newbytes.split

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes.newbytes"
}

### future.types.newbytes.newbytes.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes.newbytes"
}

### future.types.newbytes.newbytes.startswith

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes.newbytes"
}

### future.types.newbytes.newbytes.strip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes.newbytes"
}

### future.types.newbytes.newbytes.upper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes.newbytes"
}

### future.types.newbytes.newobject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.types.newbytes.newobject.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newbytes.newobject"
}

### future.types.newbytes.no

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### future.types.newbytes.with_metaclass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (meta, *bases)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

## Relationships

- future.types.newbytes._builtin_bytes - **INHERITS** -> __builtin__.basestring (Runtime class __bases__)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.upper (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.startswith (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.lstrip (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.capitalize (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.rpartition (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.replace (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.endswith (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.splitlines (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.expandtabs (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.strip (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.isdigit (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.ljust (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.index (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.isalnum (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.rindex (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.format (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.find (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.decode (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.isalpha (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.split (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.rstrip (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.encode (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes._formatter_parser (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.translate (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.istitle (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.rjust (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.swapcase (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.islower (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.zfill (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.rsplit (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.count (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.lower (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.join (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.center (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.partition (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.rfind (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.isspace (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes._formatter_field_name_split (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.title (Runtime class dictionary)
- future.types.newbytes._builtin_bytes - **DECLARES_METHOD** -> future.types.newbytes._builtin_bytes.isupper (Runtime class dictionary)
- future.types.newbytes - **IMPORTS** -> string (Runtime module namespace reference)
- future.types.newbytes.Integral - **INHERITS** -> numbers.Rational (Runtime class __bases__)
- future.types.newbytes.Integral - **DECLARES_PROPERTY** -> future.types.newbytes.Integral.denominator (Runtime property descriptor)
- future.types.newbytes.Integral - **DECLARES_PROPERTY** -> future.types.newbytes.Integral.numerator (Runtime property descriptor)
- future.types.newbytes.BaseNewBytes - **INHERITS** -> __builtin__.type (Runtime class __bases__)
- future.types.newbytes.newobject - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.types.newbytes.newobject - **DECLARES_METHOD** -> future.types.newbytes.newobject.next (Runtime class dictionary)
- future.types.newbytes - **IMPORTS** -> copy (Runtime module namespace reference)
- future.types.newbytes.Iterable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.types.newbytes.newbytes - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- future.types.newbytes.newbytes - **DECLARES_METHOD** -> future.types.newbytes.newbytes.upper (Runtime class dictionary)
- future.types.newbytes.newbytes - **DECLARES_METHOD** -> future.types.newbytes.newbytes.rpartition (Runtime class dictionary)
- future.types.newbytes.newbytes - **DECLARES_METHOD** -> future.types.newbytes.newbytes.endswith (Runtime class dictionary)
- future.types.newbytes.newbytes - **DECLARES_METHOD** -> future.types.newbytes.newbytes.splitlines (Runtime class dictionary)
- future.types.newbytes.newbytes - **DECLARES_METHOD** -> future.types.newbytes.newbytes.strip (Runtime class dictionary)
- future.types.newbytes.newbytes - **DECLARES_METHOD** -> future.types.newbytes.newbytes.find (Runtime class dictionary)
- future.types.newbytes.newbytes - **DECLARES_METHOD** -> future.types.newbytes.newbytes.index (Runtime class dictionary)
- future.types.newbytes.newbytes - **DECLARES_METHOD** -> future.types.newbytes.newbytes.rindex (Runtime class dictionary)
- future.types.newbytes.newbytes - **DECLARES_METHOD** -> future.types.newbytes.newbytes.decode (Runtime class dictionary)
- future.types.newbytes.newbytes - **DECLARES_METHOD** -> future.types.newbytes.newbytes.split (Runtime class dictionary)
- future.types.newbytes.newbytes - **DECLARES_METHOD** -> future.types.newbytes.newbytes.rstrip (Runtime class dictionary)
- future.types.newbytes.newbytes - **DECLARES_METHOD** -> future.types.newbytes.newbytes.encode (Runtime class dictionary)
- future.types.newbytes.newbytes - **DECLARES_METHOD** -> future.types.newbytes.newbytes.startswith (Runtime class dictionary)
- future.types.newbytes.newbytes - **DECLARES_METHOD** -> future.types.newbytes.newbytes.fromhex (Runtime class dictionary)
- future.types.newbytes.newbytes - **DECLARES_METHOD** -> future.types.newbytes.newbytes.replace (Runtime class dictionary)
- future.types.newbytes.newbytes - **DECLARES_METHOD** -> future.types.newbytes.newbytes.rsplit (Runtime class dictionary)
- future.types.newbytes.newbytes - **DECLARES_METHOD** -> future.types.newbytes.newbytes.lower (Runtime class dictionary)
- future.types.newbytes.newbytes - **DECLARES_METHOD** -> future.types.newbytes.newbytes.join (Runtime class dictionary)
- future.types.newbytes.newbytes - **DECLARES_METHOD** -> future.types.newbytes.newbytes.partition (Runtime class dictionary)
- future.types.newbytes.newbytes - **DECLARES_METHOD** -> future.types.newbytes.newbytes.rfind (Runtime class dictionary)
- future.types.newbytes.newbytes - **DECLARES_METHOD** -> future.types.newbytes.newbytes.maketrans (Runtime class dictionary)