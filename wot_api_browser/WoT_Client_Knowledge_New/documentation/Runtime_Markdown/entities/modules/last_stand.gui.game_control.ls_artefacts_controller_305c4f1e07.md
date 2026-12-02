# last_stand.gui.game_control.ls_artefacts_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/last_stand.gui.game_control.ls_artefacts_controller
- **Objects:** 335
- **Updated:** 2026-12-02 11:20:33

## Objects

### last_stand.gui.game_control.ls_artefacts_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/game_control/ls_artefacts_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "ARTEFACT_ID_MASK", 
    "Artefact", 
    "ArtefactPrice", 
    "ArtefactType", 
    "ArtefactsSettings", 
    "BONUS_ORDER", 
    "BoostersSettings", 
    "Currency", 
    "CustomizationsBonus", 
    "Event", 
    "FUNCTIONAL_FLAG", 
    "GUI_ITEM_TYPE", 
    "GUI_NATIONS", 
    "ICustomizationService", 
    "IEventsCache", 
    "IGlobalListener", 
    "ILSArtefactsController", 
    "ILSController", 
    "ILSQuestsUICache", 
    "IntelligenceBlueprintBonus", 
    "ItemsBonus", 
    "LSArtefactsController", 
    "LootBoxTokensBonus", 
    "NationalBlueprintBonus", 
    "OpenArtefactProcessor", 
    "PHASE_COMPLETION_QUEST_BR_CONDITION", 
    "PREMIUM_ENTITLEMENTS", 
    "ProgressPointsSettings", 
    "QUEST_BONUS_CONDITIONS", 
    "QuestConditions", 
    "Rarity", 
    "SystemMessages", 
    "TOTAL_PHASE_COUNT", 
    "_VALUE_GETTER_MAP", 
    "_blueprints_national_order", 
    "absolute_import", 
    "adisp_async", 
    "backport", 
    "cmp", 
    "compareBonusesByPriority", 
    "decorators", 
    "dependency", 
    "first", 
    "g_clientUpdateManager", 
    "getArtefactsIndex", 
    "getBlueprintsValue", 
    "getBonusPriority", 
    "getFragmentNationID", 
    "getNonQuestBonuses", 
    "getTokenValue", 
    "isArtefactQuest", 
    "itertools", 
    "mergeBonuses", 
    "namedtuple", 
    "nation", 
    "nations", 
    "typing", 
    "viewitems", 
    "viewkeys", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ARTEFACT_ID_MASK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ls_artefact:{index}:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.Artefact

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getCtx"
  ], 
  "bases": [
    "last_stand.gui.game_control.ls_artefacts_controller.Artefact"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.Artefact.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.Artefact"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ArtefactPrice(currency, amount)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "amount", 
    "currency"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ArtefactPrice object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ArtefactPrice object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice.amount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice.currency

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### last_stand.gui.game_control.ls_artefacts_controller.ArtefactType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "FINAL", 
    "KING_REWARD", 
    "SOUND", 
    "TEXT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ArtefactsSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ARTEFACT", 
    "QUEST_PREFIX", 
    "TOKEN_PREFIX", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.game_control.ls_artefacts_controller.BoostersSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "BONUS_NAME", 
    "TOKEN_PREFIX", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.game_control.ls_artefacts_controller.Currency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### last_stand.gui.game_control.ls_artefacts_controller.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### last_stand.gui.game_control.ls_artefacts_controller.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### last_stand.gui.game_control.ls_artefacts_controller.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_CustomizationsBonus__getCommonAwardsVOs", 
    "_CustomizationsBonus__getItemTypeStr", 
    "_CustomizationsBonus__itemTooltip", 
    "_getWrappedBonusList", 
    "c11n", 
    "compensation", 
    "getC11nItem", 
    "getCustomizations", 
    "getList", 
    "getWrappedBonus", 
    "hasAnyCustomCompensations", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus._CustomizationsBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus._CustomizationsBonus__getItemTypeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus._CustomizationsBonus__itemTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus.compensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus.getC11nItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus.getCustomizations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus.getList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus.getWrappedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus.hasAnyCustomCompensations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Equipment and Consumables, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "artefactsSorted", 
    "geArtefactIDFromOpenToken", 
    "getArtefact", 
    "getArtefactIDByIndex", 
    "getArtefactProgressPointsCost", 
    "getArtefactsCount", 
    "getAvailableArtefactProgress", 
    "getCurrentArtefactProgress", 
    "getFinalArtefact", 
    "getIndex", 
    "getKingRewardArtefact", 
    "getLackOfPointsForArtefact", 
    "getLackOfPointsForArtefacts", 
    "getLastUnopenedArtefactId", 
    "getMainGift", 
    "getMaxArtefactsProgress", 
    "getProgressPointsQuantity", 
    "getRareAttachmentsFromArtefact", 
    "isAnyArtefactsHasLootBoxGift", 
    "isArtefactHasLootBoxGift", 
    "isArtefactOpened", 
    "isArtefactReceived", 
    "isEnabled", 
    "isFinalArtefact", 
    "isKingRewardArtefact", 
    "isProgressCompleted", 
    "onArtefactSettingsUpdated", 
    "onArtefactStatusUpdated", 
    "onProgressPointsUpdated", 
    "openArtefact", 
    "regularArtefacts", 
    "remainNotOpened", 
    "resetSelectedArtefactID", 
    "selectedArtefactID"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.artefactsSorted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.geArtefactIDFromOpenToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getArtefactIDByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getArtefactProgressPointsCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getArtefactsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getAvailableArtefactProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getCurrentArtefactProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getFinalArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getKingRewardArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getLackOfPointsForArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getLackOfPointsForArtefacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getLastUnopenedArtefactId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getMainGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getMaxArtefactsProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getProgressPointsQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getRareAttachmentsFromArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.isAnyArtefactsHasLootBoxGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.isArtefactHasLootBoxGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.isArtefactOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.isArtefactReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.isFinalArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.isKingRewardArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.isProgressCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.openArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID, isSkipQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.regularArtefacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.remainNotOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.resetSelectedArtefactID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.selectedArtefactID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ILSQuestsUICache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getQuests", 
    "onCacheUpdated", 
    "onSyncCompleted"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.ILSQuestsUICache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSQuestsUICache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_HTML_TEMPLATE", 
    "_getDescription", 
    "_getFormattedMessage", 
    "_getWrapperType", 
    "_isFinalFragment", 
    "canPacked", 
    "formatBlueprintValue", 
    "formatUserNameValue", 
    "getBlueprintName", 
    "getBlueprintSpecialAlias", 
    "getBlueprintSpecialArgs", 
    "getBlueprintTooltipName", 
    "getImageCategory"
  ], 
  "bases": [
    "gui.server_events.bonuses.VehicleBlueprintBonus"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus._getFormattedMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleSubset, formattedValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus._getWrapperType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus._isFinalFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus.canPacked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus.formatBlueprintValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus.formatUserNameValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus.getBlueprintName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus.getBlueprintSpecialAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus.getBlueprintSpecialArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus.getBlueprintTooltipName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus.getImageCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_ItemsBonus__getCommonAwardsVOs", 
    "_getWrappedBonusList", 
    "format", 
    "getItems", 
    "getLightViewModelData", 
    "getList", 
    "hasIconFormat", 
    "makeItemTooltip", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus._ItemsBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus.getLightViewModelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus.getList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus.hasIconFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus.makeItemTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 60, 
  "attribute_names": [
    "_LSArtefactsController__getFirstQuestProgress", 
    "_LSArtefactsController__handleTokensUpdate", 
    "_LSArtefactsController__onQuestsUpdated", 
    "_LSArtefactsController__updateSettings", 
    "_formatter", 
    "_getArtefactBonuses", 
    "_getArtefactLimit", 
    "_getArtefactPrice", 
    "_getArtefactQuestConditions", 
    "_getArtefactQuestSkipPrice", 
    "_getArtefactTypes", 
    "_getArtefacts", 
    "_getConfig", 
    "_initArtefacts", 
    "artefactsSorted", 
    "c11n", 
    "eventsCache", 
    "fini", 
    "geArtefactIDFromOpenToken", 
    "getArtefact", 
    "getArtefactIDByIndex", 
    "getArtefactProgressPointsCost", 
    "getArtefactsCount", 
    "getAvailableArtefactProgress", 
    "getCountArtefactReceived", 
    "getCurrentArtefactProgress", 
    "getFinalArtefact", 
    "getIndex", 
    "getKingRewardArtefact", 
    "getLackOfPointsForArtefact", 
    "getLackOfPointsForArtefacts", 
    "getLastUnopenedArtefactId", 
    "getMainGift", 
    "getMaxArtefactsProgress", 
    "getProgressPointsQuantity", 
    "getRareAttachmentsFromArtefact", 
    "init", 
    "isAnyArtefactsHasLootBoxGift", 
    "isArtefactHasLootBoxGift", 
    "isArtefactOpened", 
    "isArtefactReceived", 
    "isEnabled", 
    "isFinalArtefact", 
    "isKingRewardArtefact", 
    "isProgressCompleted", 
    "lsCtrl", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onPrbEntitySwitched", 
    "openArtefact", 
    "questsCache", 
    "regularArtefacts", 
    "remainNotOpened", 
    "resetSelectedArtefactID", 
    "selectedArtefactID"
  ], 
  "bases": [
    "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._LSArtefactsController__getFirstQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._LSArtefactsController__handleTokensUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._LSArtefactsController__onQuestsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._LSArtefactsController__updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._formatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._getArtefactBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._getArtefactLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._getArtefactPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._getArtefactQuestConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._getArtefactQuestSkipPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._getArtefactTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._getArtefacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._initArtefacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.artefactsSorted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.geArtefactIDFromOpenToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getArtefactIDByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getArtefactProgressPointsCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getArtefactsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getAvailableArtefactProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getCountArtefactReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getCurrentArtefactProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getFinalArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getKingRewardArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getLackOfPointsForArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getLackOfPointsForArtefacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getLastUnopenedArtefactId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getMainGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getMaxArtefactsProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getProgressPointsQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getRareAttachmentsFromArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.isAnyArtefactsHasLootBoxGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.isArtefactHasLootBoxGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.isArtefactOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.isArtefactReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.isFinalArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.isKingRewardArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.isProgressCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.openArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.regularArtefacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.remainNotOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.resetSelectedArtefactID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.selectedArtefactID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "format", 
    "formattedList", 
    "getBox", 
    "getIconBySize", 
    "getTooltip", 
    "isShowInGUI", 
    "itemsCache", 
    "lootBoxID", 
    "lootBoxSystem", 
    "tokenID"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus.getBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus.getIconBySize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus.getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus.lootBoxID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus.tokenID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_HTML_TEMPLATE", 
    "_NationalBlueprintBonus__getNationID", 
    "_getDescription", 
    "_getFormattedMessage", 
    "_getWrapperType", 
    "_isFinalFragment", 
    "_localizedNationName", 
    "canPacked", 
    "formatBlueprintValue", 
    "formatUserNameValue", 
    "getBlueprintName", 
    "getBlueprintSpecialAlias", 
    "getBlueprintSpecialArgs", 
    "getBlueprintTooltipName", 
    "getImageCategory", 
    "getLabel", 
    "getLightViewModelData"
  ], 
  "bases": [
    "gui.server_events.bonuses.VehicleBlueprintBonus"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus._NationalBlueprintBonus__getNationID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus._getFormattedMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleSubset, formattedValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus._getWrapperType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus._isFinalFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus._localizedNationName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.canPacked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.formatBlueprintValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.formatUserNameValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.getBlueprintName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.getBlueprintSpecialAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.getBlueprintSpecialArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.getBlueprintTooltipName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.getImageCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.getLightViewModelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.game_control.ls_artefacts_controller.OpenArtefactProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "MSG_KEY", 
    "MSG_TYPE", 
    "_errorHandler", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### last_stand.gui.game_control.ls_artefacts_controller.OpenArtefactProcessor.MSG_KEY

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.OpenArtefactProcessor"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Platform and System Integration

### last_stand.gui.game_control.ls_artefacts_controller.OpenArtefactProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.OpenArtefactProcessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### last_stand.gui.game_control.ls_artefacts_controller.OpenArtefactProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.OpenArtefactProcessor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.PREMIUM_ENTITLEMENTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL_TYPES", 
    "BASIC", 
    "PLUS", 
    "VIP"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_artefacts_controller.ProgressPointsSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BONUS_NAME", 
    "NOTIFY_TOKEN", 
    "TOKEN", 
    "TOKEN_LIMIT", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.game_control.ls_artefacts_controller.QuestConditions

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

QuestConditions(name, description, totalValue, progress)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "description", 
    "name", 
    "progress", 
    "totalValue"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.QuestConditions._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.QuestConditions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.QuestConditions._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new QuestConditions object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.QuestConditions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.QuestConditions._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new QuestConditions object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.QuestConditions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.QuestConditions.description

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.QuestConditions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.QuestConditions.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.QuestConditions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.QuestConditions.progress

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.QuestConditions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.QuestConditions.totalValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.QuestConditions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.Rarity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "EPIC", 
    "FILTERABLE", 
    "LEGENDARY", 
    "RARE", 
    "UI_EFFECT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.TOTAL_PHASE_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.cmp

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.compareBonusesByPriority

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus1, bonus2)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.getArtefactsIndex

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (artefactID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.getBlueprintsValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.getBonusPriority

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.getFragmentNationID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fragmentCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.getNonQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.getTokenValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.isArtefactQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (qID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_artefacts_controller.mergeBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_artefacts_controller.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### last_stand.gui.game_control.ls_artefacts_controller.viewkeys

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### last_stand.gui.game_control.ls_artefacts_controller.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus._CustomizationsBonus__getItemTypeStr (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus._CustomizationsBonus__itemTooltip (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus.hasAnyCustomCompensations (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus.wrapToItemsPack (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus.getList (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus._getWrappedBonusList (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus.compensation (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus.getC11nItem (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus._CustomizationsBonus__getCommonAwardsVOs (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus.getWrappedBonus (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus.getCustomizations (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **INHERITS** -> last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._initArtefacts (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getCurrentArtefactProgress (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getAvailableArtefactProgress (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.remainNotOpened (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getLackOfPointsForArtefact (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.isArtefactOpened (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._LSArtefactsController__handleTokensUpdate (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.fini (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.onAvatarBecomePlayer (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._getArtefactQuestConditions (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.geArtefactIDFromOpenToken (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.isArtefactReceived (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getIndex (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.isArtefactHasLootBoxGift (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.artefactsSorted (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.isEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._getArtefactPrice (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.init (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.onLobbyInited (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.selectedArtefactID (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getRareAttachmentsFromArtefact (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._getArtefactLimit (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getLastUnopenedArtefactId (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.isFinalArtefact (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getArtefact (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._getArtefactTypes (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getProgressPointsQuantity (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getCountArtefactReceived (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._getArtefactBonuses (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._LSArtefactsController__getFirstQuestProgress (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.isKingRewardArtefact (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.isProgressCompleted (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getArtefactProgressPointsCost (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._LSArtefactsController__updateSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._getArtefacts (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.onDisconnected (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getLackOfPointsForArtefacts (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.regularArtefacts (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._getConfig (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._LSArtefactsController__onQuestsUpdated (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._formatter (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getFinalArtefact (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._getArtefactQuestSkipPrice (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.isAnyArtefactsHasLootBoxGift (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.openArtefact (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getMaxArtefactsProgress (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getMainGift (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getArtefactIDByIndex (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.resetSelectedArtefactID (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getKingRewardArtefact (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.onLobbyStarted (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getArtefactsCount (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ArtefactType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.OpenArtefactProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.OpenArtefactProcessor - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.OpenArtefactProcessor._request (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.OpenArtefactProcessor - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.OpenArtefactProcessor._errorHandler (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.OpenArtefactProcessor - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.OpenArtefactProcessor.MSG_KEY (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.game_control.ls_artefacts_controller.FUNCTIONAL_FLAG - **INHERITS** -> gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.FUNCTIONAL_FLAG - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller - **IMPORTS** -> nations (Runtime module namespace reference)
- last_stand.gui.game_control.ls_artefacts_controller.BoostersSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus - **INHERITS** -> gui.server_events.bonuses.VehicleBlueprintBonus (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus.formatUserNameValue (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus.canPacked (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus._getFormattedMessage (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus.getImageCategory (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus._getWrapperType (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus._getDescription (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus.getBlueprintTooltipName (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus.formatBlueprintValue (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus.getBlueprintSpecialArgs (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus._isFinalFragment (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus.getBlueprintName (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus.getBlueprintSpecialAlias (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus - **INHERITS** -> gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus.tokenID (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus.formattedList (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus.getTooltip (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus.format (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus.lootBoxID (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus.isShowInGUI (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus.getBox (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus.getIconBySize (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getGroups (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.prefetcher (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.fini (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.questsProgress (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getCompensation (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.isStarted (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.start (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.waitForSync (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.stop (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.init (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.clear (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getRentAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getEvents (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getActions (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.update (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getItemAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice._replace (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice._make (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice.currency (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice.amount (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice._asdict (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- last_stand.gui.game_control.ls_artefacts_controller - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- last_stand.gui.game_control.ls_artefacts_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.game_control.ls_artefacts_controller - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.buyItems (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.setDOFenabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.fini (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.createCtx (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.destroyCtx (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getCamouflages (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.resetHighlighting (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.closeCustomization (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getStyles (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.init (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.showCustomization (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getPaints (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.selectRegions (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getItems (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.stopHighlighter (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.isOver3dScene (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getHightlighter (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getAnchorParams (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.startHighlighter (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getSelectionMode (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.setDOFparams (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getItemByID (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.isRegionSelected (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getCtx (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.highlightRegions (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getItemByCD (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.sellItem (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.QuestConditions - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.QuestConditions - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_artefacts_controller.QuestConditions.description (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.QuestConditions - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.QuestConditions._make (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.QuestConditions - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.QuestConditions._replace (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.QuestConditions - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.QuestConditions._asdict (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.QuestConditions - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_artefacts_controller.QuestConditions.totalValue (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.QuestConditions - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_artefacts_controller.QuestConditions.name (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.QuestConditions - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_artefacts_controller.QuestConditions.progress (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getAvailableArtefactProgress (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.remainNotOpened (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getLackOfPointsForArtefact (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.isArtefactOpened (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getCurrentArtefactProgress (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.regularArtefacts (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getArtefact (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getIndex (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.isArtefactHasLootBoxGift (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.artefactsSorted (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.isEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.selectedArtefactID (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getRareAttachmentsFromArtefact (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getLastUnopenedArtefactId (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getMaxArtefactsProgress (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.isArtefactReceived (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getFinalArtefact (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getProgressPointsQuantity (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.isKingRewardArtefact (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.isProgressCompleted (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getArtefactProgressPointsCost (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.isFinalArtefact (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getLackOfPointsForArtefacts (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.geArtefactIDFromOpenToken (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.isAnyArtefactsHasLootBoxGift (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.openArtefact (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getMainGift (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getArtefactIDByIndex (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.resetSelectedArtefactID (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getKingRewardArtefact (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getArtefactsCount (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_artefacts_controller.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.Rarity - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.ILSQuestsUICache - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.ILSQuestsUICache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ILSQuestsUICache.getQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ProgressPointsSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.Artefact - **INHERITS** -> last_stand.gui.game_control.ls_artefacts_controller.Artefact (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.Artefact - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.Artefact.getCtx (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus.format (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus._ItemsBonus__getCommonAwardsVOs (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus.wrapToItemsPack (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus.getList (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus._getWrappedBonusList (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus.hasIconFormat (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus.getItems (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus.getLightViewModelData (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus.makeItemTooltip (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus - **INHERITS** -> gui.server_events.bonuses.VehicleBlueprintBonus (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.formatUserNameValue (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.canPacked (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus._NationalBlueprintBonus__getNationID (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.getImageCategory (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus._isFinalFragment (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.getLabel (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.getLightViewModelData (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.getBlueprintName (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus._getFormattedMessage (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus._getWrapperType (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus._getDescription (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.getBlueprintTooltipName (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.formatBlueprintValue (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.getBlueprintSpecialArgs (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus._localizedNationName (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.getBlueprintSpecialAlias (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ArtefactsSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.Currency - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.Currency.currencyExternalName (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.Currency - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.Currency.currencyInternalName (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.Currency - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_artefacts_controller.Currency.convertExternal (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller - **IMPORTS** -> itertools (Runtime module namespace reference)
- last_stand.gui.game_control.ls_artefacts_controller - **IMPORTS** -> Event (Runtime module namespace reference)