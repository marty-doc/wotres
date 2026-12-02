# fun_random.gui.filters.fun_random_carousel_filter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.filters.fun_random_carousel_filter
- **Objects:** 11
- **Updated:** 2026-12-02 10:59:27

## Objects

### fun_random.gui.filters.fun_random_carousel_filter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/filters/fun_random_carousel_filter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BATTLEPASS_CAROUSEL_FILTER_1", 
    "BATTLEPASS_CAROUSEL_FILTER_CLIENT_1", 
    "BattlePassCarouselFilter", 
    "FUN_RANDOM_CAROUSEL_FILTER_1", 
    "FUN_RANDOM_CAROUSEL_FILTER_2", 
    "FUN_RANDOM_CAROUSEL_FILTER_3", 
    "FUN_RANDOM_CAROUSEL_FILTER_CLIENT_1", 
    "FunRandomCarouselFilter", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.filters.fun_random_carousel_filter.BATTLEPASS_CAROUSEL_FILTER_1

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

BATTLEPASS_CAROUSEL_FILTER_1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### fun_random.gui.filters.fun_random_carousel_filter.BATTLEPASS_CAROUSEL_FILTER_CLIENT_1

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

BATTLEPASS_CAROUSEL_FILTER_CLIENT_1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Hangar and Garage

### fun_random.gui.filters.fun_random_carousel_filter.BattlePassCarouselFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BattlePassCarouselFilter__battlePassController", 
    "load", 
    "save"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CarouselFilter"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### fun_random.gui.filters.fun_random_carousel_filter.BattlePassCarouselFilter.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.filters.fun_random_carousel_filter.BattlePassCarouselFilter"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### fun_random.gui.filters.fun_random_carousel_filter.BattlePassCarouselFilter.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.filters.fun_random_carousel_filter.BattlePassCarouselFilter"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### fun_random.gui.filters.fun_random_carousel_filter.FUN_RANDOM_CAROUSEL_FILTER_1

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FUN_RANDOM_CAROUSEL_FILTER_1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.filters.fun_random_carousel_filter.FUN_RANDOM_CAROUSEL_FILTER_2

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FUN_RANDOM_CAROUSEL_FILTER_2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.filters.fun_random_carousel_filter.FUN_RANDOM_CAROUSEL_FILTER_3

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FUN_RANDOM_CAROUSEL_FILTER_3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.filters.fun_random_carousel_filter.FUN_RANDOM_CAROUSEL_FILTER_CLIENT_1

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FUN_RANDOM_CAROUSEL_FILTER_CLIENT_1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### fun_random.gui.filters.fun_random_carousel_filter.FunRandomCarouselFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

## Relationships

- fun_random.gui.filters.fun_random_carousel_filter.FunRandomCarouselFilter - **INHERITS** -> gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter (Runtime class __bases__)
- fun_random.gui.filters.fun_random_carousel_filter.BattlePassCarouselFilter - **INHERITS** -> gui.filters.carousel_filter.CarouselFilter (Runtime class __bases__)
- fun_random.gui.filters.fun_random_carousel_filter.BattlePassCarouselFilter - **DECLARES_METHOD** -> fun_random.gui.filters.fun_random_carousel_filter.BattlePassCarouselFilter.load (Runtime class dictionary)
- fun_random.gui.filters.fun_random_carousel_filter.BattlePassCarouselFilter - **DECLARES_METHOD** -> fun_random.gui.filters.fun_random_carousel_filter.BattlePassCarouselFilter.save (Runtime class dictionary)