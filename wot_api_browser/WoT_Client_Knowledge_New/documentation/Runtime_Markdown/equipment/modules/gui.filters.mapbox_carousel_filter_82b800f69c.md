# gui.filters.mapbox_carousel_filter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.filters.mapbox_carousel_filter
- **Objects:** 11
- **Updated:** 2026-12-02 11:05:05

## Objects

### gui.filters.mapbox_carousel_filter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/filters/mapbox_carousel_filter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BATTLEPASS_CAROUSEL_FILTER_1", 
    "BATTLEPASS_CAROUSEL_FILTER_CLIENT_1", 
    "BattlePassCarouselFilter", 
    "MAPBOX_CAROUSEL_FILTER_1", 
    "MAPBOX_CAROUSEL_FILTER_2", 
    "MAPBOX_CAROUSEL_FILTER_3", 
    "MAPBOX_CAROUSEL_FILTER_CLIENT_1", 
    "MapboxCarouselFilter"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.mapbox_carousel_filter.BATTLEPASS_CAROUSEL_FILTER_1

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

BATTLEPASS_CAROUSEL_FILTER_1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### gui.filters.mapbox_carousel_filter.BATTLEPASS_CAROUSEL_FILTER_CLIENT_1

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

BATTLEPASS_CAROUSEL_FILTER_CLIENT_1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Hangar and Garage

### gui.filters.mapbox_carousel_filter.BattlePassCarouselFilter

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

### gui.filters.mapbox_carousel_filter.BattlePassCarouselFilter.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.mapbox_carousel_filter.BattlePassCarouselFilter"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### gui.filters.mapbox_carousel_filter.BattlePassCarouselFilter.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.mapbox_carousel_filter.BattlePassCarouselFilter"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### gui.filters.mapbox_carousel_filter.MAPBOX_CAROUSEL_FILTER_1

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

MAPBOX_CAROUSEL_FILTER_1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.mapbox_carousel_filter.MAPBOX_CAROUSEL_FILTER_2

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

MAPBOX_CAROUSEL_FILTER_2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.mapbox_carousel_filter.MAPBOX_CAROUSEL_FILTER_3

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

MAPBOX_CAROUSEL_FILTER_3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.mapbox_carousel_filter.MAPBOX_CAROUSEL_FILTER_CLIENT_1

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

MAPBOX_CAROUSEL_FILTER_CLIENT_1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.filters.mapbox_carousel_filter.MapboxCarouselFilter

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

- gui.filters.mapbox_carousel_filter.MapboxCarouselFilter - **INHERITS** -> gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter (Runtime class __bases__)
- gui.filters.mapbox_carousel_filter.BattlePassCarouselFilter - **INHERITS** -> gui.filters.carousel_filter.CarouselFilter (Runtime class __bases__)
- gui.filters.mapbox_carousel_filter.BattlePassCarouselFilter - **DECLARES_METHOD** -> gui.filters.mapbox_carousel_filter.BattlePassCarouselFilter.load (Runtime class dictionary)
- gui.filters.mapbox_carousel_filter.BattlePassCarouselFilter - **DECLARES_METHOD** -> gui.filters.mapbox_carousel_filter.BattlePassCarouselFilter.save (Runtime class dictionary)