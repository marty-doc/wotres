# future.moves.itertools

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/future.moves.itertools
- **Objects:** 45
- **Updated:** 2026-12-02 10:59:59

## Objects

### future.moves.itertools

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/site-packages/future-1.0.0/future/moves/itertools.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "absolute_import", 
    "chain", 
    "combinations", 
    "combinations_with_replacement", 
    "compress", 
    "count", 
    "cycle", 
    "dropwhile", 
    "filterfalse", 
    "groupby", 
    "ifilter", 
    "ifilterfalse", 
    "imap", 
    "islice", 
    "izip", 
    "izip_longest", 
    "permutations", 
    "product", 
    "repeat", 
    "starmap", 
    "takewhile", 
    "tee", 
    "zip_longest"
  ]
}

### future.moves.itertools.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.itertools.chain"
}

### future.moves.itertools.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.itertools.chain"
}

### future.moves.itertools.combinations

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

combinations(iterable, r) --> combinations object

Return successive r-length combinations of elements in the iterable.

combinations(range(4), 3) --> (0,1,2), (0,1,3), (0,2,3), (1,2,3)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.combinations.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.itertools.combinations"
}

### future.moves.itertools.combinations_with_replacement

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

combinations_with_replacement(iterable, r) --> combinations_with_replacement object

Return successive r-length combinations of elements in the iterable
allowing individual elements to have successive repeats.
combinations_with_replacement('ABC', 2) --> AA AB AC BB BC CC

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.combinations_with_replacement.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.itertools.combinations_with_replacement"
}

### future.moves.itertools.compress

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

compress(data, selectors) --> iterator over selected data

Return data elements corresponding to true selector elements.
Forms a shorter iterator from selected data elements using the
selectors to choose the data elements.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.compress.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.itertools.compress"
}

### future.moves.itertools.count

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

count(start=0, step=1) --> count object

Return a count object whose .next() method returns consecutive values.
Equivalent to:

    def count(firstval=0, step=1):
        x = firstval
        while 1:
            yield x
            x += step

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.count.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.itertools.count"
}

### future.moves.itertools.cycle

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

cycle(iterable) --> cycle object

Return elements from the iterable until it is exhausted.
Then repeat the sequence indefinitely.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.cycle.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.itertools.cycle"
}

### future.moves.itertools.dropwhile

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

dropwhile(predicate, iterable) --> dropwhile object

Drop items from the iterable while predicate(item) is true.
Afterwards, return every element until the iterable is exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.dropwhile.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.itertools.dropwhile"
}

### future.moves.itertools.filterfalse

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ifilterfalse(function or None, sequence) --> ifilterfalse object

Return those items of sequence for which function(item) is false.
If function is None, return the items that are false.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.filterfalse.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.itertools.filterfalse"
}

### future.moves.itertools.groupby

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

groupby(iterable[, keyfunc]) -> create an iterator which returns
(key, sub-iterator) grouped by each value of key(value).

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.groupby.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.itertools.groupby"
}

### future.moves.itertools.ifilter

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ifilter(function or None, sequence) --> ifilter object

Return those items of sequence for which function(item) is true.
If function is None, return the items that are true.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.ifilter.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.itertools.ifilter"
}

### future.moves.itertools.ifilterfalse

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ifilterfalse(function or None, sequence) --> ifilterfalse object

Return those items of sequence for which function(item) is false.
If function is None, return the items that are false.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.ifilterfalse.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.itertools.ifilterfalse"
}

### future.moves.itertools.imap

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

imap(func, *iterables) --> imap object

Make an iterator that computes the function using arguments from
each of the iterables.  Like map() except that it returns
an iterator instead of a list and that it stops when the shortest
iterable is exhausted instead of filling in None for shorter
iterables.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Maps and Environment

### future.moves.itertools.imap.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.itertools.imap"
}

### future.moves.itertools.islice

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

islice(iterable, [start,] stop [, step]) --> islice object

Return an iterator whose next() method returns selected values from an
iterable.  If start is specified, will skip all preceding elements;
otherwise, start defaults to zero.  Step defaults to one.  If
specified as another value, step determines how many values are 
skipped between successive calls.  Works like a slice() on a list
but returns an iterator.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication

### future.moves.itertools.islice.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.itertools.islice"
}

### future.moves.itertools.izip

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.izip.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.itertools.izip"
}

### future.moves.itertools.izip_longest

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

izip_longest(iter1 [,iter2 [...]], [fillvalue=None]) --> izip_longest object

Return an izip_longest object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the longest iterable in the argument sequence
is exhausted and then it raises StopIteration.  When the shorter iterables
are exhausted, the fillvalue is substituted in their place.  The fillvalue
defaults to None or can be specified by a keyword argument.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.izip_longest.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.itertools.izip_longest"
}

### future.moves.itertools.permutations

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

permutations(iterable[, r]) --> permutations object

Return successive r-length permutations of elements in the iterable.

permutations(range(3), 2) --> (0,1), (0,2), (1,0), (1,2), (2,0), (2,1)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.permutations.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.itertools.permutations"
}

### future.moves.itertools.product

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

product(*iterables) --> product object

Cartesian product of input iterables.  Equivalent to nested for-loops.

For example, product(A, B) returns the same as:  ((x,y) for x in A for y in B).
The leftmost iterators are in the outermost for-loop, so the output tuples
cycle in a manner similar to an odometer (with the rightmost element changing
on every iteration).

To compute the product of an iterable with itself, specify the number
of repetitions with the optional repeat keyword argument. For example,
product(A, repeat=4) means the same as product(A, A, A, A).

product('ab', range(3)) --> ('a',0) ('a',1) ('a',2) ('b',0) ('b',1) ('b',2)
product((0,1), (0,1), (0,1)) --> (0,0,0) (0,0,1) (0,1,0) (0,1,1) (1,0,0) ...

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Controls and Input, Store and Purchases

### future.moves.itertools.product.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.itertools.product"
}

**Additional Topics:** Store and Purchases

### future.moves.itertools.repeat

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

repeat(object [,times]) -> create an iterator which returns the object
for the specified number of times.  If not specified, returns the object
endlessly.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.repeat.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.itertools.repeat"
}

### future.moves.itertools.starmap

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

starmap(function, sequence) --> starmap object

Return an iterator whose values are returned from the function evaluated
with an argument tuple taken from the given sequence.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.starmap.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.itertools.starmap"
}

### future.moves.itertools.takewhile

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

takewhile(predicate, iterable) --> takewhile object

Return successive entries from an iterable as long as the 
predicate evaluates to true for each entry.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.takewhile.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.itertools.takewhile"
}

### future.moves.itertools.tee

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

tee(iterable, n=2) --> tuple of n independent iterators.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### future.moves.itertools.zip_longest

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

izip_longest(iter1 [,iter2 [...]], [fillvalue=None]) --> izip_longest object

Return an izip_longest object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the longest iterable in the argument sequence
is exhausted and then it raises StopIteration.  When the shorter iterables
are exhausted, the fillvalue is substituted in their place.  The fillvalue
defaults to None or can be specified by a keyword argument.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.zip_longest.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.itertools.zip_longest"
}

## Relationships

- future.moves.itertools.count - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.moves.itertools.count - **DECLARES_METHOD** -> future.moves.itertools.count.next (Runtime class dictionary)
- future.moves.itertools.product - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.moves.itertools.product - **DECLARES_METHOD** -> future.moves.itertools.product.next (Runtime class dictionary)
- future.moves.itertools.permutations - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.moves.itertools.permutations - **DECLARES_METHOD** -> future.moves.itertools.permutations.next (Runtime class dictionary)
- future.moves.itertools.starmap - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.moves.itertools.starmap - **DECLARES_METHOD** -> future.moves.itertools.starmap.next (Runtime class dictionary)
- future.moves.itertools.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.moves.itertools.chain - **DECLARES_METHOD** -> future.moves.itertools.chain.from_iterable (Runtime class dictionary)
- future.moves.itertools.chain - **DECLARES_METHOD** -> future.moves.itertools.chain.next (Runtime class dictionary)
- future.moves.itertools.izip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.moves.itertools.izip - **DECLARES_METHOD** -> future.moves.itertools.izip.next (Runtime class dictionary)
- future.moves.itertools.combinations_with_replacement - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.moves.itertools.combinations_with_replacement - **DECLARES_METHOD** -> future.moves.itertools.combinations_with_replacement.next (Runtime class dictionary)
- future.moves.itertools.compress - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.moves.itertools.compress - **DECLARES_METHOD** -> future.moves.itertools.compress.next (Runtime class dictionary)
- future.moves.itertools.groupby - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.moves.itertools.groupby - **DECLARES_METHOD** -> future.moves.itertools.groupby.next (Runtime class dictionary)
- future.moves.itertools.islice - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.moves.itertools.islice - **DECLARES_METHOD** -> future.moves.itertools.islice.next (Runtime class dictionary)
- future.moves.itertools.combinations - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.moves.itertools.combinations - **DECLARES_METHOD** -> future.moves.itertools.combinations.next (Runtime class dictionary)
- future.moves.itertools.imap - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.moves.itertools.imap - **DECLARES_METHOD** -> future.moves.itertools.imap.next (Runtime class dictionary)
- future.moves.itertools.repeat - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.moves.itertools.repeat - **DECLARES_METHOD** -> future.moves.itertools.repeat.next (Runtime class dictionary)
- future.moves.itertools.cycle - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.moves.itertools.cycle - **DECLARES_METHOD** -> future.moves.itertools.cycle.next (Runtime class dictionary)
- future.moves.itertools.ifilter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.moves.itertools.ifilter - **DECLARES_METHOD** -> future.moves.itertools.ifilter.next (Runtime class dictionary)
- future.moves.itertools.takewhile - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.moves.itertools.takewhile - **DECLARES_METHOD** -> future.moves.itertools.takewhile.next (Runtime class dictionary)
- future.moves.itertools.zip_longest - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.moves.itertools.zip_longest - **DECLARES_METHOD** -> future.moves.itertools.zip_longest.next (Runtime class dictionary)
- future.moves.itertools.izip_longest - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.moves.itertools.izip_longest - **DECLARES_METHOD** -> future.moves.itertools.izip_longest.next (Runtime class dictionary)
- future.moves.itertools.ifilterfalse - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.moves.itertools.ifilterfalse - **DECLARES_METHOD** -> future.moves.itertools.ifilterfalse.next (Runtime class dictionary)
- future.moves.itertools.filterfalse - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.moves.itertools.filterfalse - **DECLARES_METHOD** -> future.moves.itertools.filterfalse.next (Runtime class dictionary)
- future.moves.itertools.dropwhile - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.moves.itertools.dropwhile - **DECLARES_METHOD** -> future.moves.itertools.dropwhile.next (Runtime class dictionary)