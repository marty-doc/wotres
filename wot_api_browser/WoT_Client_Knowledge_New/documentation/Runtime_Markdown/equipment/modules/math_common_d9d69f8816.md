# math_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/math_common
- **Objects:** 95
- **Updated:** 2026-12-02 11:21:43

## Objects

### math_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/math_common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "Decimal", 
    "PY3", 
    "ROUND_HALF_UP", 
    "Union", 
    "_CEIL_EPS", 
    "absolute_import", 
    "almostZero", 
    "ceil", 
    "ceilTo", 
    "decimal_round", 
    "division", 
    "floor", 
    "isAlmostEqual", 
    "round_py2_style", 
    "round_py2_style_int", 
    "trim"
  ]
}

### math_common.Decimal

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

### math_common.Decimal._check_nans

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._compare_check_nans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other, context)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._divide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other, context)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._fill_logical

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, context, opa, opb)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._fix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, context)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._fix_nan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, context)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._iseven

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._isinfinity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._isinteger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._islogical

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._isnan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._ln_exp_bound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._log10_exp_bound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._power_exact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other, p)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._power_modulo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._rescale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, exp, rounding)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._round

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, places, rounding)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._round_05up

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._round_ceiling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._round_down

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._round_floor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._round_half_down

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._round_half_even

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._round_half_up

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._round_up

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.adjusted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.as_tuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.canonical

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.compare

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.compare_signal

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.compare_total

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.compare_total_mag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.conjugate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.copy_abs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.copy_negate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.copy_sign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.exp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.fma

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.from_float

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, f)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.imag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.is_canonical

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.is_finite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.is_infinite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.is_nan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.is_normal

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.is_qnan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.is_signed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.is_snan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.is_subnormal

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.is_zero

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.ln

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.log10

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.logb

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.logical_and

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.logical_invert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.logical_or

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.logical_xor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.max

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.max_mag

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.min

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.min_mag

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.next_minus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.next_plus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.next_toward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.normalize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.number_class

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.quantize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.radix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.real

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.remainder_near

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.rotate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.same_quantum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.scaleb

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.shift

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.sqrt

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.to_eng_string

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.to_integral

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.to_integral_exact

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.to_integral_value

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_common.Decimal"
}

### math_common.PY3

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### math_common.ROUND_HALF_UP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ROUND_HALF_UP

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### math_common.Union

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_common._CEIL_EPS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### math_common.almostZero

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_common.ceil

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

ceil(x)

Return the ceiling of x as a float.
This is the smallest integral value >= x.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_common.ceilTo

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_common.decimal_round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_common.floor

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

floor(x)

Return the floor of x as a float.
This is the largest integral value <= x.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_common.isAlmostEqual

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_common.round_py2_style

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### math_common.round_py2_style_int

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### math_common.trim

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (v, min, max)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- math_common.Decimal - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.adjusted (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.radix (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal._iseven (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal._check_nans (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal._compare_check_nans (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal._divide (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.compare_signal (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.sqrt (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.scaleb (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.as_tuple (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.same_quantum (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal._cmp (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.ln (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.is_qnan (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.to_integral (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal._fix_nan (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.is_zero (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal._round_ceiling (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal._fix (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.log10 (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.is_subnormal (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.fma (Runtime class dictionary)
- math_common.Decimal - **DECLARES_PROPERTY** -> math_common.Decimal.real (Runtime property descriptor)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal._power_exact (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.compare_total (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.is_infinite (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal._round_half_up (Runtime class dictionary)
- math_common.Decimal - **DECLARES_PROPERTY** -> math_common.Decimal.imag (Runtime property descriptor)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.remainder_near (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal._log10_exp_bound (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal._isinteger (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.rotate (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.to_integral_value (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal._rescale (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal._round (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal._isnan (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.next_toward (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.is_snan (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.is_normal (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.compare (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.from_float (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.to_eng_string (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.logical_or (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.number_class (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.logb (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.conjugate (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.is_nan (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal._round_half_down (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.copy_negate (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.canonical (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.normalize (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal._round_05up (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.min (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal._power_modulo (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.is_signed (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.next_plus (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.next_minus (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.is_canonical (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.logical_xor (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal._round_half_even (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.max (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.is_finite (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.logical_and (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal._round_floor (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.to_integral_exact (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.min_mag (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal._round_down (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal._islogical (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.max_mag (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.shift (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal._ln_exp_bound (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.logical_invert (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.quantize (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.copy_sign (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.compare_total_mag (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.exp (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal._fill_logical (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal._round_up (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal._isinfinity (Runtime class dictionary)
- math_common.Decimal - **DECLARES_METHOD** -> math_common.Decimal.copy_abs (Runtime class dictionary)