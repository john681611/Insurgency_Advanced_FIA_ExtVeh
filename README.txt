Insurgency Advanced FIA Ext Veh

Overrides Insurgency Advanced's game mode prefab, like Insurgency Advanced FIA does, and defines only the
vehicles:
  Prefabs/MP/Modes/InsurgencyAdvanced/GameMode_InsurgencyAdvanced.et  (same resource GUID and path)
Everything else (FIA crews and passengers, infantry groups, officer, camp, defences, settings) comes from
Advanced FIA's prefab, so nothing is repeated here. Only the light and heavy vehicle lists are set on
Advanced's prefab manager (INF_PrefabManagerComponent, same component ID so the override applies to it).

No mission change is needed: load this addon after Advanced FIA and it replaces the vehicle lists. This
relies on a same-GUID prefab inheriting the layer below it; confirm in Workbench that the Advanced FIA
values still come through. Vehicle prefabs come from Insurgency FIA Ext Veh, so the addon must depend on it.

Heavy vehicles (armoured crew): BRDM2_FIA, BTR70_FIA, Ural4320_APC and BTR40WZNParmednewheavy.
Everything else in the Ext Veh fleet is light. Edit m_aLightVehicles and m_aHeavyVehicles to change this.

Offline check: python -B -m unittest discover -s .\Tests -p "validate_*.py"
In-engine checks remain necessary: the prefab loads, the extended vehicles spawn, and crew and passengers
are FIA characters.
