# textwrap

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Localization and Text
- **Identifier:** REPL://module/textwrap
- **Objects:** 56
- **Updated:** 2026-12-02 11:23:05

## Objects

### textwrap

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/textwrap.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "TextWrapper", 
    "_leading_whitespace_re", 
    "_unicode", 
    "_whitespace", 
    "_whitespace_only_re", 
    "dedent", 
    "fill", 
    "re", 
    "string", 
    "wrap"
  ]
}

**Additional Topics:** Equipment and Consumables

### textwrap.TextWrapper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_fix_sentence_endings", 
    "_handle_long_word", 
    "_munge_whitespace", 
    "_split", 
    "_wrap_chunks", 
    "fill", 
    "sentence_end_re", 
    "unicode_whitespace_trans", 
    "uspace", 
    "whitespace_trans", 
    "wordsep_re", 
    "wordsep_simple_re", 
    "wrap", 
    "x"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### textwrap.TextWrapper._fix_sentence_endings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap.TextWrapper"
}

**Additional Topics:** Equipment and Consumables

### textwrap.TextWrapper._handle_long_word

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reversed_chunks, cur_line, cur_len, width)

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap.TextWrapper"
}

**Additional Topics:** Equipment and Consumables

### textwrap.TextWrapper._munge_whitespace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap.TextWrapper"
}

**Additional Topics:** Equipment and Consumables

### textwrap.TextWrapper._split

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap.TextWrapper"
}

**Additional Topics:** Equipment and Consumables

### textwrap.TextWrapper._wrap_chunks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap.TextWrapper"
}

**Additional Topics:** Equipment and Consumables

### textwrap.TextWrapper.fill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap.TextWrapper"
}

**Additional Topics:** Equipment and Consumables

### textwrap.TextWrapper.wrap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap.TextWrapper"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode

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

**Additional Topics:** Equipment and Consumables

### textwrap._unicode._formatter_field_name_split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode._formatter_parser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.capitalize() -> unicode

Return a capitalized version of S, i.e. make the first character
have upper case and the rest lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.center(width[, fillchar]) -> unicode

Return S centered in a Unicode string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.count(sub[, start[, end]]) -> int

Return the number of non-overlapping occurrences of substring sub in
Unicode string S[start:end].  Optional arguments start and end are
interpreted as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.decode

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
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.encode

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
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.endswith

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
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.expandtabs([tabsize]) -> unicode

Return a copy of S where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.find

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
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.format

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.format(*args, **kwargs) -> unicode

Return a formatted version of S, using substitutions from args and kwargs.
The substitutions are identified by braces ('{' and '}').

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.index(sub [,start [,end]]) -> int

Like S.find() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalnum() -> bool

Return True if all characters in S are alphanumeric
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalpha() -> bool

Return True if all characters in S are alphabetic
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.isdecimal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdecimal() -> bool

Return True if there are only decimal characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdigit() -> bool

Return True if all characters in S are digits
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.islower() -> bool

Return True if all cased characters in S are lowercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.isnumeric

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isnumeric() -> bool

Return True if there are only numeric characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isspace() -> bool

Return True if all characters in S are whitespace
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.istitle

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
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isupper() -> bool

Return True if all cased characters in S are uppercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> unicode

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.ljust(width[, fillchar]) -> int

Return S left-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lower() -> unicode

Return a copy of the string S converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lstrip([chars]) -> unicode

Return a copy of the string S with leading whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.partition(sep) -> (head, sep, tail)

Search for the separator sep in S, and return the part before it,
the separator itself, and the part after it.  If the separator is not
found, return S and two empty strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.replace(old, new[, count]) -> unicode

Return a copy of S with all occurrences of substring
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.rfind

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
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rindex(sub [,start [,end]]) -> int

Like S.rfind() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rjust(width[, fillchar]) -> unicode

Return S right-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rpartition(sep) -> (head, sep, tail)

Search for the separator sep in S, starting at the end of S, and return
the part before it, the separator itself, and the part after it.  If the
separator is not found, return two empty strings and S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.rsplit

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
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rstrip([chars]) -> unicode

Return a copy of the string S with trailing whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.split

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
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.splitlines(keepends=False) -> list of strings

Return a list of the lines in S, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.startswith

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
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.strip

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
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.swapcase() -> unicode

Return a copy of S with uppercase characters converted to lowercase
and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.title() -> unicode

Return a titlecased version of S, i.e. words start with title case
characters, all remaining cased characters have lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.translate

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
  "owner_class": "textwrap._unicode"
}

### textwrap._unicode.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.upper() -> unicode

Return a copy of S converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._unicode.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.zfill(width) -> unicode

Pad a numeric string S with zeros on the left, to fill a field
of the specified width. The string S is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "textwrap._unicode"
}

**Additional Topics:** Equipment and Consumables

### textwrap._whitespace

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

	
 

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### textwrap.dedent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### textwrap.fill

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### textwrap.wrap

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- textwrap - **IMPORTS** -> string (Runtime module namespace reference)
- textwrap.TextWrapper - **DECLARES_METHOD** -> textwrap.TextWrapper._fix_sentence_endings (Runtime class dictionary)
- textwrap.TextWrapper - **DECLARES_METHOD** -> textwrap.TextWrapper._handle_long_word (Runtime class dictionary)
- textwrap.TextWrapper - **DECLARES_METHOD** -> textwrap.TextWrapper.wrap (Runtime class dictionary)
- textwrap.TextWrapper - **DECLARES_METHOD** -> textwrap.TextWrapper._munge_whitespace (Runtime class dictionary)
- textwrap.TextWrapper - **DECLARES_METHOD** -> textwrap.TextWrapper.fill (Runtime class dictionary)
- textwrap.TextWrapper - **DECLARES_METHOD** -> textwrap.TextWrapper._wrap_chunks (Runtime class dictionary)
- textwrap.TextWrapper - **DECLARES_METHOD** -> textwrap.TextWrapper._split (Runtime class dictionary)
- textwrap._unicode - **INHERITS** -> __builtin__.basestring (Runtime class __bases__)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.upper (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.isnumeric (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.startswith (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.lstrip (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.rpartition (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.replace (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.isdigit (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.endswith (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.splitlines (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.expandtabs (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.strip (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.ljust (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.isdecimal (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.rjust (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.isalnum (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.rindex (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.capitalize (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.format (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.find (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.decode (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.isalpha (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.split (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.rstrip (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode._formatter_parser (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.translate (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.istitle (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.index (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.swapcase (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.islower (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.zfill (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.rsplit (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.encode (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.count (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.lower (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.join (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.center (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.partition (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.rfind (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.isspace (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode._formatter_field_name_split (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.title (Runtime class dictionary)
- textwrap._unicode - **DECLARES_METHOD** -> textwrap._unicode.isupper (Runtime class dictionary)
- textwrap - **IMPORTS** -> re (Runtime module namespace reference)