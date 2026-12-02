# decimal

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/decimal
- **Objects:** 229
- **Updated:** 2026-12-02 10:58:50

## Objects

### decimal

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/decimal.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 80, 
  "attribute_names": [
    "BasicContext", 
    "Clamped", 
    "Context", 
    "ConversionSyntax", 
    "Decimal", 
    "DecimalException", 
    "DecimalTuple", 
    "DefaultContext", 
    "DivisionByZero", 
    "DivisionImpossible", 
    "DivisionUndefined", 
    "ExtendedContext", 
    "Inexact", 
    "InvalidContext", 
    "InvalidOperation", 
    "Overflow", 
    "ROUND_05UP", 
    "ROUND_CEILING", 
    "ROUND_DOWN", 
    "ROUND_FLOOR", 
    "ROUND_HALF_DOWN", 
    "ROUND_HALF_EVEN", 
    "ROUND_HALF_UP", 
    "ROUND_UP", 
    "Rounded", 
    "Subnormal", 
    "Underflow", 
    "_ContextManager", 
    "_Infinity", 
    "_Log10Memoize", 
    "_NaN", 
    "_NegativeInfinity", 
    "_NegativeOne", 
    "_One", 
    "_SignedInfinity", 
    "_WorkRep", 
    "_Zero", 
    "_all_zeros", 
    "_condition_map", 
    "_convert_other", 
    "_dec_from_triple", 
    "_decimal_lshift_exact", 
    "_dexp", 
    "_div_nearest", 
    "_dlog", 
    "_dlog10", 
    "_dpower", 
    "_exact_half", 
    "_format_align", 
    "_format_number", 
    "_format_sign", 
    "_group_lengths", 
    "_iexp", 
    "_ilog", 
    "_insert_thousands_sep", 
    "_locale", 
    "_log10_digits", 
    "_log10_lb", 
    "_math", 
    "_namedtuple", 
    "_nbits", 
    "_normalize", 
    "_numbers", 
    "_parse_format_specifier", 
    "_parse_format_specifier_regex", 
    "_parser", 
    "_rshift_nearest", 
    "_signals", 
    "_sqrt_nearest", 
    "getcontext", 
    "localcontext", 
    "setcontext"
  ]
}

### decimal.BasicContext

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    {
      "name": "flags", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ignored_flags", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "Emin", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "rounding", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "Emax", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_clamp", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "capitals", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "prec", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "traps", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Clamped

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "decimal.DecimalException"
  ]
}

### decimal.Context

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 82, 
  "attribute_names": [
    "Etiny", 
    "Etop", 
    "_apply", 
    "_ignore_all_flags", 
    "_ignore_flags", 
    "_raise_error", 
    "_regard_flags", 
    "_set_rounding", 
    "_shallow_copy", 
    "abs", 
    "add", 
    "canonical", 
    "clear_flags", 
    "compare", 
    "compare_signal", 
    "compare_total", 
    "compare_total_mag", 
    "copy", 
    "copy_abs", 
    "copy_decimal", 
    "copy_negate", 
    "copy_sign", 
    "create_decimal", 
    "create_decimal_from_float", 
    "divide", 
    "divide_int", 
    "divmod", 
    "exp", 
    "fma", 
    "is_canonical", 
    "is_finite", 
    "is_infinite", 
    "is_nan", 
    "is_normal", 
    "is_qnan", 
    "is_signed", 
    "is_snan", 
    "is_subnormal", 
    "is_zero", 
    "ln", 
    "log10", 
    "logb", 
    "logical_and", 
    "logical_invert", 
    "logical_or", 
    "logical_xor", 
    "max", 
    "max_mag", 
    "min", 
    "min_mag", 
    "minus", 
    "multiply", 
    "next_minus", 
    "next_plus", 
    "next_toward", 
    "normalize", 
    "number_class", 
    "plus", 
    "power", 
    "quantize", 
    "radix", 
    "remainder", 
    "remainder_near", 
    "rotate", 
    "same_quantum", 
    "scaleb", 
    "shift", 
    "sqrt", 
    "subtract", 
    "to_eng_string", 
    "to_integral", 
    "to_integral_exact", 
    "to_integral_value", 
    "to_sci_string"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text

### decimal.Context.Etiny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.Etop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context._apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context._ignore_all_flags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context._ignore_flags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context._raise_error

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context._regard_flags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context._set_rounding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context._shallow_copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.abs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.canonical

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.clear_flags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.compare_signal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.compare_total

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.compare_total_mag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.copy_abs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.copy_decimal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.copy_negate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.copy_sign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.create_decimal

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.create_decimal_from_float

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, f)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.divide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.divide_int

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.divmod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.exp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.fma

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a, b, c)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.is_canonical

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.is_finite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.is_infinite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.is_nan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.is_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.is_qnan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.is_signed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.is_snan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.is_subnormal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.is_zero

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.ln

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.log10

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.logb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.logical_and

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.logical_invert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.logical_or

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.logical_xor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.max_mag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.min

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.min_mag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.minus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.multiply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.next_minus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.next_plus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.next_toward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.normalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.number_class

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.plus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.power

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.quantize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.radix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.remainder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.remainder_near

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.rotate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.same_quantum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.scaleb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.shift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.sqrt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.subtract

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.to_eng_string

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.to_integral

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.to_integral_exact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.to_integral_value

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Context.to_sci_string

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.ConversionSyntax

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "handle"
  ], 
  "bases": [
    "decimal.InvalidOperation"
  ]
}

### decimal.ConversionSyntax.handle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, context, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.ConversionSyntax"
}

### decimal.Decimal

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 129, 
  "attribute_names": [
    "_check_nans", 
    "_cmp", 
    "_compare_check_nans", 
    "_divide", 
    "_exp", 
    "_fill_logical", 
    "_fix", 
    "_fix_nan", 
    "_int", 
    "_is_special", 
    "_iseven", 
    "_isinfinity", 
    "_isinteger", 
    "_islogical", 
    "_isnan", 
    "_ln_exp_bound", 
    "_log10_exp_bound", 
    "_pick_rounding_function", 
    "_power_exact", 
    "_power_modulo", 
    "_rescale", 
    "_round", 
    "_round_05up", 
    "_round_ceiling", 
    "_round_down", 
    "_round_floor", 
    "_round_half_down", 
    "_round_half_even", 
    "_round_half_up", 
    "_round_up", 
    "_sign", 
    "adjusted", 
    "as_tuple", 
    "canonical", 
    "compare", 
    "compare_signal", 
    "compare_total", 
    "compare_total_mag", 
    "conjugate", 
    "copy_abs", 
    "copy_negate", 
    "copy_sign", 
    "exp", 
    "fma", 
    "from_float", 
    "imag", 
    "is_canonical", 
    "is_finite", 
    "is_infinite", 
    "is_nan", 
    "is_normal", 
    "is_qnan", 
    "is_signed", 
    "is_snan", 
    "is_subnormal", 
    "is_zero", 
    "ln", 
    "log10", 
    "logb", 
    "logical_and", 
    "logical_invert", 
    "logical_or", 
    "logical_xor", 
    "max", 
    "max_mag", 
    "min", 
    "min_mag", 
    "next_minus", 
    "next_plus", 
    "next_toward", 
    "normalize", 
    "number_class", 
    "quantize", 
    "radix", 
    "real", 
    "remainder_near", 
    "rotate", 
    "same_quantum", 
    "scaleb", 
    "shift", 
    "sqrt", 
    "to_eng_string", 
    "to_integral", 
    "to_integral_exact", 
    "to_integral_value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### decimal.Decimal._check_nans

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal._compare_check_nans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other, context)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal._divide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other, context)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal._fill_logical

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, context, opa, opb)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal._fix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, context)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal._fix_nan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, context)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal._iseven

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal._isinfinity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal._isinteger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal._islogical

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal._isnan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal._ln_exp_bound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal._log10_exp_bound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal._power_exact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other, p)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal._power_modulo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal._rescale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, exp, rounding)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal._round

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, places, rounding)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal._round_05up

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal._round_ceiling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal._round_down

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal._round_floor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal._round_half_down

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal._round_half_even

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal._round_half_up

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal._round_up

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.adjusted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.as_tuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.canonical

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.compare

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.compare_signal

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.compare_total

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.compare_total_mag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.conjugate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.copy_abs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.copy_negate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.copy_sign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.exp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.fma

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.from_float

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, f)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.imag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.is_canonical

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.is_finite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.is_infinite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.is_nan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.is_normal

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.is_qnan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.is_signed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.is_snan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.is_subnormal

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.is_zero

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.ln

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.log10

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.logb

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.logical_and

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.logical_invert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.logical_or

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.logical_xor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.max

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.max_mag

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.min

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.min_mag

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.next_minus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.next_plus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.next_toward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.normalize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.number_class

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.quantize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.radix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.real

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.remainder_near

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.rotate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.same_quantum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.scaleb

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.shift

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.sqrt

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.to_eng_string

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.to_integral

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.to_integral_exact

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.to_integral_value

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Decimal"
}

### decimal.DecimalException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "handle"
  ], 
  "bases": [
    "exceptions.ArithmeticError"
  ]
}

**Additional Topics:** Logging and Diagnostics

### decimal.DecimalException.handle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, context, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.DecimalException"
}

**Additional Topics:** Logging and Diagnostics

### decimal.DecimalTuple

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

DecimalTuple(sign, digits, exponent)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "digits", 
    "exponent", 
    "sign"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### decimal.DecimalTuple._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.DecimalTuple"
}

### decimal.DecimalTuple._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new DecimalTuple object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.DecimalTuple"
}

### decimal.DecimalTuple._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new DecimalTuple object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.DecimalTuple"
}

### decimal.DecimalTuple.digits

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "decimal.DecimalTuple"
}

### decimal.DecimalTuple.exponent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "decimal.DecimalTuple"
}

### decimal.DecimalTuple.sign

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "decimal.DecimalTuple"
}

### decimal.DefaultContext

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    {
      "name": "flags", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ignored_flags", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "Emin", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "rounding", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "Emax", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_clamp", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "capitals", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "prec", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "traps", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.DivisionByZero

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "handle"
  ], 
  "bases": [
    "decimal.DecimalException", 
    "exceptions.ZeroDivisionError"
  ]
}

### decimal.DivisionByZero.handle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, context, sign, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.DivisionByZero"
}

### decimal.DivisionImpossible

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "handle"
  ], 
  "bases": [
    "decimal.InvalidOperation"
  ]
}

### decimal.DivisionImpossible.handle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, context, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.DivisionImpossible"
}

### decimal.DivisionUndefined

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "handle"
  ], 
  "bases": [
    "decimal.InvalidOperation", 
    "exceptions.ZeroDivisionError"
  ]
}

### decimal.DivisionUndefined.handle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, context, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.DivisionUndefined"
}

### decimal.ExtendedContext

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    {
      "name": "flags", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ignored_flags", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "Emin", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "rounding", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "Emax", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_clamp", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "capitals", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "prec", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "traps", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "decimal.Context"
}

**Additional Topics:** Localization and Text

### decimal.Inexact

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "decimal.DecimalException"
  ]
}

### decimal.InvalidContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "handle"
  ], 
  "bases": [
    "decimal.InvalidOperation"
  ]
}

**Additional Topics:** Localization and Text

### decimal.InvalidContext.handle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, context, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.InvalidContext"
}

**Additional Topics:** Localization and Text

### decimal.InvalidOperation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "handle"
  ], 
  "bases": [
    "decimal.DecimalException"
  ]
}

**Additional Topics:** Missions and Objectives

### decimal.InvalidOperation.handle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, context, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.InvalidOperation"
}

**Additional Topics:** Missions and Objectives

### decimal.Overflow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "handle"
  ], 
  "bases": [
    "decimal.Inexact", 
    "decimal.Rounded"
  ]
}

### decimal.Overflow.handle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, context, sign, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal.Overflow"
}

### decimal.ROUND_05UP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ROUND_05UP

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### decimal.ROUND_CEILING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ROUND_CEILING

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### decimal.ROUND_DOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ROUND_DOWN

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### decimal.ROUND_FLOOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ROUND_FLOOR

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### decimal.ROUND_HALF_DOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ROUND_HALF_DOWN

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### decimal.ROUND_HALF_EVEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ROUND_HALF_EVEN

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### decimal.ROUND_HALF_UP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ROUND_HALF_UP

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### decimal.ROUND_UP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ROUND_UP

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### decimal.Rounded

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "decimal.DecimalException"
  ]
}

### decimal.Subnormal

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "decimal.DecimalException"
  ]
}

### decimal.Underflow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "decimal.Inexact", 
    "decimal.Rounded", 
    "decimal.Subnormal"
  ]
}

### decimal._ContextManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text

### decimal._Log10Memoize

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getdigits"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### decimal._Log10Memoize.getdigits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, p)

**Attributes and Metadata (JSON):**

{
  "owner_class": "decimal._Log10Memoize"
}

### decimal._WorkRep

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "exp", 
    "int", 
    "sign"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### decimal._all_zeros

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

match(string[, pos[, endpos]]) --> match object or None.
    Matches zero or more characters at the beginning of the string

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### decimal._convert_other

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### decimal._dec_from_triple

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### decimal._decimal_lshift_exact

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (n, e)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### decimal._dexp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (c, e, p)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### decimal._div_nearest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a, b)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### decimal._dlog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (c, e, p)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### decimal._dlog10

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (c, e, p)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### decimal._dpower

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xc, xe, yc, ye, p)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### decimal._exact_half

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

match(string[, pos[, endpos]]) --> match object or None.
    Matches zero or more characters at the beginning of the string

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### decimal._format_align

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sign, body, spec)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### decimal._format_number

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (is_negative, intpart, fracpart, exp, spec)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### decimal._format_sign

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (is_negative, spec)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### decimal._group_lengths

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (grouping)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### decimal._iexp

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### decimal._ilog

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### decimal._insert_thousands_sep

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### decimal._log10_digits

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (self, p)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### decimal._log10_lb

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### decimal._namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### decimal._nbits

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### decimal._normalize

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### decimal._parse_format_specifier

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### decimal._parser

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

match(string[, pos[, endpos]]) --> match object or None.
    Matches zero or more characters at the beginning of the string

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### decimal._rshift_nearest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x, shift)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### decimal._sqrt_nearest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (n, a)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### decimal.getcontext

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_local=<thread._local object at 0x0000000045C069A8>)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### decimal.localcontext

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctx=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### decimal.setcontext

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

## Relationships

- decimal - **EXPOSES_RUNTIME_INSTANCE** -> decimal.Context (Instance found in module global namespace)
- decimal.InvalidContext - **INHERITS** -> decimal.InvalidOperation (Runtime class __bases__)
- decimal.InvalidContext - **DECLARES_METHOD** -> decimal.InvalidContext.handle (Runtime class dictionary)
- decimal._WorkRep - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- decimal.Underflow - **INHERITS** -> decimal.Inexact (Runtime class __bases__)
- decimal.Underflow - **INHERITS** -> decimal.Rounded (Runtime class __bases__)
- decimal.Underflow - **INHERITS** -> decimal.Subnormal (Runtime class __bases__)
- decimal.DecimalException - **INHERITS** -> exceptions.ArithmeticError (Runtime class __bases__)
- decimal.DecimalException - **DECLARES_METHOD** -> decimal.DecimalException.handle (Runtime class dictionary)
- decimal.DivisionByZero - **INHERITS** -> decimal.DecimalException (Runtime class __bases__)
- decimal.DivisionByZero - **INHERITS** -> exceptions.ZeroDivisionError (Runtime class __bases__)
- decimal.DivisionByZero - **DECLARES_METHOD** -> decimal.DivisionByZero.handle (Runtime class dictionary)
- decimal - **IMPORTS** -> math (Runtime module namespace reference)
- decimal.Inexact - **INHERITS** -> decimal.DecimalException (Runtime class __bases__)
- decimal.ConversionSyntax - **INHERITS** -> decimal.InvalidOperation (Runtime class __bases__)
- decimal.ConversionSyntax - **DECLARES_METHOD** -> decimal.ConversionSyntax.handle (Runtime class dictionary)
- decimal._Log10Memoize - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- decimal._Log10Memoize - **DECLARES_METHOD** -> decimal._Log10Memoize.getdigits (Runtime class dictionary)
- decimal.InvalidOperation - **INHERITS** -> decimal.DecimalException (Runtime class __bases__)
- decimal.InvalidOperation - **DECLARES_METHOD** -> decimal.InvalidOperation.handle (Runtime class dictionary)
- decimal.DecimalTuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- decimal.DecimalTuple - **DECLARES_PROPERTY** -> decimal.DecimalTuple.digits (Runtime property descriptor)
- decimal.DecimalTuple - **DECLARES_METHOD** -> decimal.DecimalTuple._make (Runtime class dictionary)
- decimal.DecimalTuple - **DECLARES_PROPERTY** -> decimal.DecimalTuple.sign (Runtime property descriptor)
- decimal.DecimalTuple - **DECLARES_METHOD** -> decimal.DecimalTuple._replace (Runtime class dictionary)
- decimal.DecimalTuple - **DECLARES_METHOD** -> decimal.DecimalTuple._asdict (Runtime class dictionary)
- decimal.DecimalTuple - **DECLARES_PROPERTY** -> decimal.DecimalTuple.exponent (Runtime property descriptor)
- decimal.Overflow - **INHERITS** -> decimal.Inexact (Runtime class __bases__)
- decimal.Overflow - **INHERITS** -> decimal.Rounded (Runtime class __bases__)
- decimal.Overflow - **DECLARES_METHOD** -> decimal.Overflow.handle (Runtime class dictionary)
- decimal.Decimal - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.adjusted (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.radix (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal._iseven (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal._check_nans (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal._compare_check_nans (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal._divide (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.compare_signal (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.sqrt (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.scaleb (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.as_tuple (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.same_quantum (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal._cmp (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.ln (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.is_qnan (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.to_integral (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal._fix_nan (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.is_zero (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal._round_ceiling (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal._fix (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.log10 (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.is_subnormal (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.fma (Runtime class dictionary)
- decimal.Decimal - **DECLARES_PROPERTY** -> decimal.Decimal.real (Runtime property descriptor)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal._power_exact (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.compare_total (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.is_infinite (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal._round_half_up (Runtime class dictionary)
- decimal.Decimal - **DECLARES_PROPERTY** -> decimal.Decimal.imag (Runtime property descriptor)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.remainder_near (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal._log10_exp_bound (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal._isinteger (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.rotate (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.to_integral_value (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal._rescale (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal._round (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal._isnan (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.next_toward (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.is_snan (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.is_normal (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.compare (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.from_float (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.to_eng_string (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.logical_or (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.number_class (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.logb (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.conjugate (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.is_nan (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal._round_half_down (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.copy_negate (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.canonical (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.normalize (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal._round_05up (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.min (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal._power_modulo (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.is_signed (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.next_plus (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.next_minus (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.is_canonical (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.logical_xor (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal._round_half_even (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.max (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.is_finite (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.logical_and (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal._round_floor (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.to_integral_exact (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.min_mag (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal._round_down (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal._islogical (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.max_mag (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.shift (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal._ln_exp_bound (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.logical_invert (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.quantize (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.copy_sign (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.compare_total_mag (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.exp (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal._fill_logical (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal._round_up (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal._isinfinity (Runtime class dictionary)
- decimal.Decimal - **DECLARES_METHOD** -> decimal.Decimal.copy_abs (Runtime class dictionary)
- decimal._ContextManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- decimal - **IMPORTS** -> locale (Runtime module namespace reference)
- decimal.DivisionImpossible - **INHERITS** -> decimal.InvalidOperation (Runtime class __bases__)
- decimal.DivisionImpossible - **DECLARES_METHOD** -> decimal.DivisionImpossible.handle (Runtime class dictionary)
- decimal - **EXPOSES_RUNTIME_INSTANCE** -> decimal.Context (Instance found in module global namespace)
- decimal - **IMPORTS** -> numbers (Runtime module namespace reference)
- decimal.Context - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.radix (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.divide (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context._regard_flags (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.is_subnormal (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.compare (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.clear_flags (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.compare_signal (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.divmod (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.scaleb (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.logical_xor (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.same_quantum (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.copy_sign (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.remainder (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.to_integral (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.create_decimal_from_float (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.add (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.divide_int (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.is_zero (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.log10 (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.fma (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.compare_total (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.is_infinite (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.Etiny (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.copy_abs (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.sqrt (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.remainder_near (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.copy (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.is_qnan (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.rotate (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.to_integral_value (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.quantize (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.to_eng_string (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.Etop (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context._raise_error (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.next_plus (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.next_toward (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.is_snan (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context._apply (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.logb (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.minus (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.is_normal (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context._shallow_copy (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.logical_or (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.number_class (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.logical_and (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.is_nan (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.copy_negate (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.canonical (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.normalize (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.min (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.is_signed (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.abs (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.next_minus (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.is_canonical (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.power (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.max (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.is_finite (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.to_sci_string (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context._ignore_all_flags (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.compare_total_mag (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.min_mag (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.multiply (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.subtract (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context._ignore_flags (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.max_mag (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.shift (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.copy_decimal (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.logical_invert (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.ln (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.to_integral_exact (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.plus (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.exp (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context._set_rounding (Runtime class dictionary)
- decimal.Context - **DECLARES_METHOD** -> decimal.Context.create_decimal (Runtime class dictionary)
- decimal.Subnormal - **INHERITS** -> decimal.DecimalException (Runtime class __bases__)
- decimal.Rounded - **INHERITS** -> decimal.DecimalException (Runtime class __bases__)
- decimal - **EXPOSES_RUNTIME_INSTANCE** -> decimal.Context (Instance found in module global namespace)
- decimal.DivisionUndefined - **INHERITS** -> decimal.InvalidOperation (Runtime class __bases__)
- decimal.DivisionUndefined - **INHERITS** -> exceptions.ZeroDivisionError (Runtime class __bases__)
- decimal.DivisionUndefined - **DECLARES_METHOD** -> decimal.DivisionUndefined.handle (Runtime class dictionary)
- decimal.Clamped - **INHERITS** -> decimal.DecimalException (Runtime class __bases__)