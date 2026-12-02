# past.types

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/past.types
- **Objects:** 108
- **Updated:** 2026-12-02 11:22:25

## Objects

### past.types

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/site-packages/future-1.0.0/past/types/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "basestring", 
    "dict", 
    "long", 
    "str", 
    "unicode", 
    "utils"
  ]
}

### past.types.basestring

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

### past.types.dict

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

### past.types.dict.clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.clear() -> None.  Remove all items from D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.dict"
}

### past.types.dict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.dict"
}

### past.types.dict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dict.fromkeys(S[,v]) -> New dict with keys from S and values equal to v.
v defaults to None.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.dict"
}

### past.types.dict.get

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.get(k[,d]) -> D[k] if k in D, else d.  d defaults to None.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.dict"
}

### past.types.dict.has_key

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.has_key(k) -> True if D has a key k, else False

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.dict"
}

### past.types.dict.items

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.items() -> list of D's (key, value) pairs, as 2-tuples

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.dict"
}

### past.types.dict.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.iteritems() -> an iterator over the (key, value) items of D

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.dict"
}

### past.types.dict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.iterkeys() -> an iterator over the keys of D

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.dict"
}

### past.types.dict.itervalues

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.itervalues() -> an iterator over the values of D

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.dict"
}

### past.types.dict.keys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.keys() -> list of D's keys

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.dict"
}

### past.types.dict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.pop(k[,d]) -> v, remove specified key and return the corresponding value.
If key is not found, d is returned if given, otherwise KeyError is raised

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.dict"
}

### past.types.dict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.popitem() -> (k, v), remove and return some (key, value) pair as a
2-tuple; but raise KeyError if D is empty.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.dict"
}

### past.types.dict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.setdefault(k[,d]) -> D.get(k,d), also set D[k]=d if k not in D

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.dict"
}

### past.types.dict.update

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.update([E, ]**F) -> None.  Update D from dict/iterable E and F.
If E present and has a .keys() method, does:     for k in E: D[k] = E[k]
If E present and lacks .keys() method, does:     for (k, v) in E: D[k] = v
In either case, this is followed by: for k in F: D[k] = F[k]

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.dict"
}

### past.types.dict.values

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.values() -> list of D's values

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.dict"
}

### past.types.dict.viewitems

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.viewitems() -> a set-like object providing a view on D's items

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.dict"
}

**Additional Topics:** User Interface

### past.types.dict.viewkeys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.viewkeys() -> a set-like object providing a view on D's keys

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.dict"
}

**Additional Topics:** User Interface

### past.types.dict.viewvalues

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.viewvalues() -> an object providing a view on D's values

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.dict"
}

**Additional Topics:** User Interface

### past.types.long

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text

### past.types.long.bit_length

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

long.bit_length() -> int or long

Number of bits necessary to represent self in binary.
>>> bin(37L)
'0b100101'
>>> (37L).bit_length()
6

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.long"
}

### past.types.long.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Returns self, the complex conjugate of any long.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.long"
}

### past.types.str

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

### past.types.str._formatter_field_name_split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.str"
}

### past.types.str._formatter_parser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.str"
}

### past.types.str.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.capitalize() -> string

Return a copy of the string S with only its first character
capitalized.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.str"
}

### past.types.str.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.center(width[, fillchar]) -> string

Return S centered in a string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.str"
}

### past.types.str.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.count(sub[, start[, end]]) -> int

Return the number of non-overlapping occurrences of substring sub in
string S[start:end].  Optional arguments start and end are interpreted
as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.str"
}

### past.types.str.decode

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
  "owner_class": "past.types.str"
}

**Additional Topics:** Localization and Text

### past.types.str.encode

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
  "owner_class": "past.types.str"
}

**Additional Topics:** Localization and Text

### past.types.str.endswith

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
  "owner_class": "past.types.str"
}

### past.types.str.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.expandtabs([tabsize]) -> string

Return a copy of S where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.str"
}

### past.types.str.find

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
  "owner_class": "past.types.str"
}

### past.types.str.format

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.format(*args, **kwargs) -> string

Return a formatted version of S, using substitutions from args and kwargs.
The substitutions are identified by braces ('{' and '}').

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.str"
}

### past.types.str.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.index(sub [,start [,end]]) -> int

Like S.find() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.str"
}

### past.types.str.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalnum() -> bool

Return True if all characters in S are alphanumeric
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.str"
}

### past.types.str.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalpha() -> bool

Return True if all characters in S are alphabetic
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.str"
}

### past.types.str.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdigit() -> bool

Return True if all characters in S are digits
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.str"
}

### past.types.str.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.islower() -> bool

Return True if all cased characters in S are lowercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.str"
}

### past.types.str.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isspace() -> bool

Return True if all characters in S are whitespace
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.str"
}

### past.types.str.istitle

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
  "owner_class": "past.types.str"
}

### past.types.str.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isupper() -> bool

Return True if all cased characters in S are uppercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.str"
}

### past.types.str.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> string

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.str"
}

### past.types.str.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.ljust(width[, fillchar]) -> string

Return S left-justified in a string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.str"
}

### past.types.str.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lower() -> string

Return a copy of the string S converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.str"
}

### past.types.str.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lstrip([chars]) -> string or unicode

Return a copy of the string S with leading whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is unicode, S will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.str"
}

**Additional Topics:** Localization and Text

### past.types.str.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.partition(sep) -> (head, sep, tail)

Search for the separator sep in S, and return the part before it,
the separator itself, and the part after it.  If the separator is not
found, return S and two empty strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.str"
}

### past.types.str.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.replace(old, new[, count]) -> string

Return a copy of string S with all occurrences of substring
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.str"
}

### past.types.str.rfind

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
  "owner_class": "past.types.str"
}

### past.types.str.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rindex(sub [,start [,end]]) -> int

Like S.rfind() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.str"
}

### past.types.str.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rjust(width[, fillchar]) -> string

Return S right-justified in a string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.str"
}

### past.types.str.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rpartition(sep) -> (head, sep, tail)

Search for the separator sep in S, starting at the end of S, and return
the part before it, the separator itself, and the part after it.  If the
separator is not found, return two empty strings and S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.str"
}

### past.types.str.rsplit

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
  "owner_class": "past.types.str"
}

### past.types.str.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rstrip([chars]) -> string or unicode

Return a copy of the string S with trailing whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is unicode, S will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.str"
}

**Additional Topics:** Localization and Text

### past.types.str.split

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
  "owner_class": "past.types.str"
}

### past.types.str.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.splitlines(keepends=False) -> list of strings

Return a list of the lines in S, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.str"
}

### past.types.str.startswith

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
  "owner_class": "past.types.str"
}

### past.types.str.strip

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
  "owner_class": "past.types.str"
}

**Additional Topics:** Localization and Text

### past.types.str.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.swapcase() -> string

Return a copy of the string S with uppercase characters
converted to lowercase and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.str"
}

### past.types.str.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.title() -> string

Return a titlecased version of S, i.e. words start with uppercase
characters, all remaining cased characters have lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.str"
}

### past.types.str.translate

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
  "owner_class": "past.types.str"
}

**Additional Topics:** Localization and Text, Missions and Objectives

### past.types.str.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.upper() -> string

Return a copy of the string S converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.str"
}

### past.types.str.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.zfill(width) -> string

Pad a numeric string S with zeros on the left, to fill a field
of the specified width.  The string S is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.str"
}

### past.types.unicode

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

### past.types.unicode._formatter_field_name_split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode._formatter_parser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.capitalize() -> unicode

Return a capitalized version of S, i.e. make the first character
have upper case and the rest lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.center(width[, fillchar]) -> unicode

Return S centered in a Unicode string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.count(sub[, start[, end]]) -> int

Return the number of non-overlapping occurrences of substring sub in
Unicode string S[start:end].  Optional arguments start and end are
interpreted as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.decode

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
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.encode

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
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.endswith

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
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.expandtabs([tabsize]) -> unicode

Return a copy of S where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.find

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
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.format

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.format(*args, **kwargs) -> unicode

Return a formatted version of S, using substitutions from args and kwargs.
The substitutions are identified by braces ('{' and '}').

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.index(sub [,start [,end]]) -> int

Like S.find() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalnum() -> bool

Return True if all characters in S are alphanumeric
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalpha() -> bool

Return True if all characters in S are alphabetic
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.isdecimal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdecimal() -> bool

Return True if there are only decimal characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdigit() -> bool

Return True if all characters in S are digits
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.islower() -> bool

Return True if all cased characters in S are lowercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.isnumeric

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isnumeric() -> bool

Return True if there are only numeric characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isspace() -> bool

Return True if all characters in S are whitespace
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.istitle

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
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isupper() -> bool

Return True if all cased characters in S are uppercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> unicode

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.ljust(width[, fillchar]) -> int

Return S left-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lower() -> unicode

Return a copy of the string S converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lstrip([chars]) -> unicode

Return a copy of the string S with leading whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.partition(sep) -> (head, sep, tail)

Search for the separator sep in S, and return the part before it,
the separator itself, and the part after it.  If the separator is not
found, return S and two empty strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.replace(old, new[, count]) -> unicode

Return a copy of S with all occurrences of substring
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.rfind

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
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rindex(sub [,start [,end]]) -> int

Like S.rfind() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rjust(width[, fillchar]) -> unicode

Return S right-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rpartition(sep) -> (head, sep, tail)

Search for the separator sep in S, starting at the end of S, and return
the part before it, the separator itself, and the part after it.  If the
separator is not found, return two empty strings and S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.rsplit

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
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rstrip([chars]) -> unicode

Return a copy of the string S with trailing whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.split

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
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.splitlines(keepends=False) -> list of strings

Return a list of the lines in S, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.startswith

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
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.strip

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
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.swapcase() -> unicode

Return a copy of S with uppercase characters converted to lowercase
and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.title() -> unicode

Return a titlecased version of S, i.e. words start with title case
characters, all remaining cased characters have lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.translate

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
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.upper() -> unicode

Return a copy of S converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

### past.types.unicode.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.zfill(width) -> unicode

Pad a numeric string S with zeros on the left, to fill a field
of the specified width. The string S is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.types.unicode"
}

**Additional Topics:** Localization and Text

## Relationships

- past.types.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- past.types.unicode - **INHERITS** -> __builtin__.basestring (Runtime class __bases__)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.upper (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.isnumeric (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.startswith (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.lstrip (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.rpartition (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.replace (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.isdigit (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.endswith (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.splitlines (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.expandtabs (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.strip (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.ljust (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.isdecimal (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.rjust (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.isalnum (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.rindex (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.capitalize (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.format (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.find (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.decode (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.isalpha (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.split (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.rstrip (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode._formatter_parser (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.translate (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.istitle (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.index (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.swapcase (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.islower (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.zfill (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.rsplit (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.encode (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.count (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.lower (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.join (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.center (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.partition (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.rfind (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.isspace (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode._formatter_field_name_split (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.title (Runtime class dictionary)
- past.types.unicode - **DECLARES_METHOD** -> past.types.unicode.isupper (Runtime class dictionary)
- past.types.long - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- past.types.long - **DECLARES_METHOD** -> past.types.long.conjugate (Runtime class dictionary)
- past.types.long - **DECLARES_METHOD** -> past.types.long.bit_length (Runtime class dictionary)
- past.types.dict - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- past.types.dict - **DECLARES_METHOD** -> past.types.dict.get (Runtime class dictionary)
- past.types.dict - **DECLARES_METHOD** -> past.types.dict.keys (Runtime class dictionary)
- past.types.dict - **DECLARES_METHOD** -> past.types.dict.update (Runtime class dictionary)
- past.types.dict - **DECLARES_METHOD** -> past.types.dict.pop (Runtime class dictionary)
- past.types.dict - **DECLARES_METHOD** -> past.types.dict.has_key (Runtime class dictionary)
- past.types.dict - **DECLARES_METHOD** -> past.types.dict.viewkeys (Runtime class dictionary)
- past.types.dict - **DECLARES_METHOD** -> past.types.dict.popitem (Runtime class dictionary)
- past.types.dict - **DECLARES_METHOD** -> past.types.dict.copy (Runtime class dictionary)
- past.types.dict - **DECLARES_METHOD** -> past.types.dict.setdefault (Runtime class dictionary)
- past.types.dict - **DECLARES_METHOD** -> past.types.dict.viewitems (Runtime class dictionary)
- past.types.dict - **DECLARES_METHOD** -> past.types.dict.fromkeys (Runtime class dictionary)
- past.types.dict - **DECLARES_METHOD** -> past.types.dict.items (Runtime class dictionary)
- past.types.dict - **DECLARES_METHOD** -> past.types.dict.clear (Runtime class dictionary)
- past.types.dict - **DECLARES_METHOD** -> past.types.dict.viewvalues (Runtime class dictionary)
- past.types.dict - **DECLARES_METHOD** -> past.types.dict.values (Runtime class dictionary)
- past.types.dict - **DECLARES_METHOD** -> past.types.dict.itervalues (Runtime class dictionary)
- past.types.dict - **DECLARES_METHOD** -> past.types.dict.iterkeys (Runtime class dictionary)
- past.types.dict - **DECLARES_METHOD** -> past.types.dict.iteritems (Runtime class dictionary)
- past.types.str - **INHERITS** -> __builtin__.basestring (Runtime class __bases__)
- past.types.str - **DECLARES_METHOD** -> past.types.str.upper (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.startswith (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.lstrip (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.capitalize (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.rpartition (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.replace (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.endswith (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.splitlines (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.expandtabs (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.strip (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.isdigit (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.ljust (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.index (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.isalnum (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.rindex (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.format (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.find (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.decode (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.isalpha (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.split (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.rstrip (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.encode (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str._formatter_parser (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.translate (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.istitle (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.rjust (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.swapcase (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.islower (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.zfill (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.rsplit (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.count (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.lower (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.join (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.center (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.partition (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.rfind (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.isspace (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str._formatter_field_name_split (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.title (Runtime class dictionary)
- past.types.str - **DECLARES_METHOD** -> past.types.str.isupper (Runtime class dictionary)
- past.types - **IMPORTS** -> past.utils (Runtime module namespace reference)