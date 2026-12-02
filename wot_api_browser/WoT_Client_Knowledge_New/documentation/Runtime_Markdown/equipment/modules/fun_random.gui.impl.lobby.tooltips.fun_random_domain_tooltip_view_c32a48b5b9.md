# fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view
- **Objects:** 17
- **Updated:** 2026-12-02 10:59:48

## Objects

### fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/impl/lobby/tooltips/fun_random_domain_tooltip_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "FunRandomDomainTooltipView", 
    "FunSubModeHolder", 
    "ModifiersDomainTooltipView", 
    "absolute_import", 
    "hasHoldingSubMode"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunRandomDomainTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "getModifiersDataProvider"
  ], 
  "bases": [
    "battle_modifiers.gui.impl.lobby.tooltips.modifiers_domain_tooltip_view.ModifiersDomainTooltipView", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModeHolder"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunRandomDomainTooltipView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunRandomDomainTooltipView"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunRandomDomainTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunRandomDomainTooltipView"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunRandomDomainTooltipView.getModifiersDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesHolder, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunRandomDomainTooltipView"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunSubModeHolder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "catchSubMode", 
    "getHoldingSubMode", 
    "releaseSubMode"
  ], 
  "bases": [
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunSubModeHolder.catchSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subModeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunSubModeHolder"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunSubModeHolder.getHoldingSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunSubModeHolder"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunSubModeHolder.releaseSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunSubModeHolder"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_ModifiersDomainTooltipView__invalidateModifiers", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_invalidateSubModes", 
    "_modifiersDomain", 
    "_onLoading", 
    "getModifiersDataProvider", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView._ModifiersDomainTooltipView__invalidateModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView"
}

**Additional Topics:** User Interface, Security and Validation

### fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView._invalidateSubModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Security and Validation

### fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView.getModifiersDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.hasHoldingSubMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

## Relationships

- fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunRandomDomainTooltipView - **INHERITS** -> battle_modifiers.gui.impl.lobby.tooltips.modifiers_domain_tooltip_view.ModifiersDomainTooltipView (Runtime class __bases__)
- fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunRandomDomainTooltipView - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModeHolder (Runtime class __bases__)
- fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunRandomDomainTooltipView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunRandomDomainTooltipView._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunRandomDomainTooltipView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunRandomDomainTooltipView.getModifiersDataProvider (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunRandomDomainTooltipView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunRandomDomainTooltipView._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView._invalidateSubModes (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView._ModifiersDomainTooltipView__invalidateModifiers (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView.getModifiersDataProvider (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunSubModeHolder - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunSubModeHolder - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunSubModeHolder.catchSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunSubModeHolder - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunSubModeHolder.releaseSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunSubModeHolder - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunSubModeHolder.getHoldingSubMode (Runtime class dictionary)