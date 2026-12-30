# Baseline scenario preflight

ToTEngine commit `51f43cd9f56740dd69c67586e70bc5535b012653`. This inventory reconciles the 187-start coverage list, both tested ledgers, installed scenario starts and experiments 01–04.
The [machine-readable inventory](inventory.jsonl) records the version, original version where applicable, maps, turn, deadline, civilizations, objectives, protagonist and any refusal.

209 installed starts were inspected. 89 unique starts were registered for 6,900 games. Nine entries had no file.

| Status | Starts |
| --- | ---: |
| already covered | 20 |
| auxiliary file | 1 |
| duplicate | 9 |
| failed to open | 1 |
| missing file | 9 |
| multi-map refusal | 16 |
| no deadline | 20 |
| no verifiable verdict | 53 |
| registered | 89 |

An old-format scenario has its converted engine version and its original saved version in the inventory. Missing objective scores also include scenarios with author-defined victory conditions the arena does not return as a scored result.

## Starts with no baseline run

The active scenario compatibility tracker covers Escape from Sol and the multi-map limitations. [ToTEngine #937](https://github.com/diegoami/totengine/issues/937)

| Start | Path | Status | Reason |
| --- | --- | --- | --- |
| All Under Heaven | Scenario/All Under Heaven/heaven.scn | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Ancient Steel | Scenario/Ancient Steel/ANCIENT STEEL.SCN | no deadline | No future last turn is set (start 1, last turn 0). |
| Classical World | Scenario/Classical World/BC300.scn | no deadline | No future last turn is set (start 186, last turn 0). |
| Classical World (obj) | Scenario/Classical World/BC300.obj.scn | no deadline | No future last turn is set (start 186, last turn 0). |
| Cradle of Blood (COMPLETE) | Scenario/Cradle of Blood/COMPLETE.SCN | no deadline | No future last turn is set (start 1, last turn 0). |
| Cradle of Blood (HEARTLAND) | Scenario/Cradle of Blood/HEARTLAND.SCN | no deadline | No future last turn is set (start 1, last turn 0). |
| Hannibal (Part 1 copy) | Scenario/Hannibal/Part1/Hannibal.scn | duplicate | Part 1 setup copy of the same installed Hannibal start. The top-level file loads the active scenario rules and events. |
| Imperium Romanum | Scenario/Imperium Romanum/Imperium.scn | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Spartacus | Scenario/Spartacus/spartac.scn | no deadline | No future last turn is set (start 8, last turn 0). |
| The Fall of Rome (Anglo-Saxons) (second installation path) | Scenario/FallRome/SCN/ROMFALL_SAX.scn | duplicate | Same board and scenario resources as `FallRome/SCN/ROMFALL_SAX.scn`. |
| The Fall of Rome (Byzantines) (second installation path) | Scenario/FallRome/SCN/ROMFALL_ERE.scn | duplicate | Same board and scenario resources as `FallRome/SCN/ROMFALL_ERE.scn`. |
| The Fall of Rome (Francs) (second installation path) | Scenario/FallRome/SCN/ROMFALL_FRA.scn | duplicate | Same board and scenario resources as `FallRome/SCN/ROMFALL_FRA.scn`. |
| The Fall of Rome (Huns) (second installation path) | Scenario/FallRome/SCN/ROMFALL_HUN.scn | duplicate | Same board and scenario resources as `FallRome/SCN/ROMFALL_HUN.scn`. |
| The Fall of Rome (second installation path) | Scenario/FallRome/ROMFALL.scn | duplicate | Same board and scenario resources as `FallRome/ROMFALL.scn`. |
| The Fall of Rome (Vandals) (second installation path) | Scenario/FallRome/SCN/ROMFALL_VAN.scn | duplicate | Same board and scenario resources as `FallRome/SCN/ROMFALL_VAN.scn`. |
| The Fall of Rome (Visigoths) (second installation path) | Scenario/FallRome/SCN/ROMFALL_VIS.scn | duplicate | Same board and scenario resources as `FallRome/SCN/ROMFALL_VIS.scn`. |
| The Fall of Rome (West Romans) (second installation path) | Scenario/FallRome/SCN/ROMFALL_WRE.scn | duplicate | Same board and scenario resources as `FallRome/SCN/ROMFALL_WRE.scn`. |
| Warring States | Scenario/china/Warring States.scn | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Cross and Crescent | Scenario/CROSCRES/CROSCRES.SCN | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Fading Lights | Scenario/Fading Lights/Fading Lights.scn | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Hundred Years' War | Scenario/HundredYrs/HundredYrs.scn | no deadline | No future last turn is set (start 1, last turn 0). |
| Reconquista | Scenario/Reconquista/Reconq.scn | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Samurai | Scenario/SAMURAI/SAMURAI.SCN | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Seize the Crown | Scenario/Seize the Crown/stc.scn | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| The Age of Crusades | Scenario/AgeOfCrusades/MEDIEVAL.SCN | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| The Teutonic Knights (Die Ordensritter) | Scenario/Orden/orden.scn | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| The Viking Age | Scenario/Viking Age/Viking Age.scn | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| War of the Roses | Scenario/Rosewar/ROSEWAR.SCN | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Blood and Sieges | Scenario/Blood and Sieges/BaS.SCN | no deadline | No future last turn is set (start 1, last turn 0). |
| Sengoku Jidai | Scenario/Sengoku Jidai/Sengoku.scn | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Sengoku Jidai v2.0 | Scenario/sengoku/sengoku.scn | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Settle Cali. | Scenario/REBEL/REBEL.SCN | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| The Age of Discovery | Scenario/DISCOVER/DISCOVER.SCN | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| The English Civil War v2.3 | Scenario/EnglishCivilWar/1642-49.scn | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| The Italian Wars | Scenario/ItalianWars/Italy.scn | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| The Age of Napoleon v1.2 | Scenario/TAONv1.2/The Age of Napoleon.scn | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| African Colonies | — | missing file | only on the forum, behind its bot check |
| El Aurens v2 | Scenario/El Aurens/1915dec.scn | multi-map refusal | it has 4 maps, and the original's AI plays on all of them or not at all |
| Imperialism 1870 | Scenario/Imperialism 1870/imp1870.scn | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| The River War v4.0 | Scenario/River War/riverwar.scn | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| The World of Jules Verne | Scenario/VERNE/VERNE.SCN | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Age of World Wars | Scenario/Age of World Wars/1914july.scn | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Great War Highway to Hell | Scenario/Great War Highway to Hell/greatwar.scn | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Battle of Iwo Jima 1945 | Scenario/Iwo Jima/BOIJ45.scn | multi-map refusal | it has 3 maps, and the original's AI plays on all of them or not at all |
| Battle of Iwo Jima 1945 (T1) | Scenario/Iwo Jima/Events2/BOIJ45_T1.scn | multi-map refusal | it has 3 maps, and the original's AI plays on all of them or not at all |
| Battle of Iwo Jima 1945 (T2) | Scenario/Iwo Jima/Events2/BOIJ45_T2.scn | multi-map refusal | it has 3 maps, and the original's AI plays on all of them or not at all |
| Battle of Iwo Jima 1945 (T3) | Scenario/Iwo Jima/Events2/BOIJ45_T3.scn | multi-map refusal | it has 3 maps, and the original's AI plays on all of them or not at all |
| Burma Campaign | Scenario/Burma Campaign/Burma Campaign.SCN | no verifiable verdict | The author uses territorial conditions. The arena exposes no matching objective thresholds or winning seat for a terminal event. |
| Cruel Sea | Scenario/Cruel Sea/CruelSea.scn | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Epic Casual WWII Europe (Builders Camp test file) | Scenario/Epic Casual WWII Europe/BuildersCamp/TempTest.SCN | auxiliary file | Builder test file without scored victory objectives. The main scenario is tracked separately. |
| Kyokujitsu beta (kbrink) | Scenario/Kyokujitsu/kbrink.scn | multi-map refusal | it has 4 maps, and the original's AI plays on all of them or not at all |
| Kyokujitsu beta (kjitsu) | Scenario/Kyokujitsu/kjitsu.SCN | multi-map refusal | it has 4 maps, and the original's AI plays on all of them or not at all |
| Spanish Civil War GCE | Scenario/Spanish Civil War GCE/GCE.scn | no deadline | No future last turn is set (start 0, last turn 0). |
| The Eurasian Wars | Scenario/Eurasian Wars/EW.scn | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Zweiter Weltkrieg | Scenario/Zweiter Weltkrieg/ZWK.scn | no deadline | No future last turn is set (start 1, last turn 0). |
| Cold War Flashpoint | Scenario/Cold War Flashpoint/europe.scn | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Six Days and Six Hours | Scenario/SixDays/1967.scn | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Vietnam 1965- 1975 | Scenario/Vietnam/Nam65.scn | multi-map refusal | it has 3 maps, and the original's AI plays on all of them or not at all |
| Gulf War | Scenario/GULFWAR/GULFWAR.SCN | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Mafia | Scenario/Mafia/mafia.scn | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Mammoth | Scenario/MAMMOTH/MAMMOTH.SCN | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Paradise World | Scenario/PARADISE/PARADISE.SCN | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| USA 2010 | Scenario/USA2010/USA2010.SCN | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| X-COM | Scenario/X-COM/X-COM.SCN | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Atlantis | Scenario/ATLANTIS/ATLANTIS.SCN | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Battle of the Sexes | Scenario/BATTLE/BATTLE.SCN | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Bears at Play | Scenario/BEARS/BEARS.SCN | no deadline | No future last turn is set (start 6, last turn 0). |
| Santa is Coming | Scenario/SANTA/Santa.scn | no deadline | No future last turn is set (start 7, last turn 0). |
| The New World | Scenario/NEWWORLD/NEWWORLD.SCN | no deadline | No future last turn is set (start 1, last turn 0). |
| After the Apocalypse | Scenario/APOCALYP/apocalyp.scn | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| American Kingdoms | Scenario/American Kingdoms/Kingdom.SCN | no deadline | No future last turn is set (start 1, last turn 0). |
| Battle of Zarklaw | — | missing file | only fixes on the wiki, the scenario is on the forum |
| Battle of Zarklaw II | — | missing file | only on the forum, behind its bot check |
| Bitterfrost II | Scenario/Bitterfrost II/Bitter1.SCN | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Bitterfrost III - Darkest Aeon | Scenario/Bitterfrost III/DA.SCN | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Bitterfrost IV - Age Of The Warrior | Scenario/Bitterfrost IV/BF4.SCN | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Bitterfrost V - Thunder on the Tundra | Scenario/Bitterfrost V/BF5.SCN | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Civ-Life! | Scenario/BIO/BIO.SCN | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Cruzan Colony | Scenario/Cruzan Colony/TCC.SCN | no deadline | No future last turn is set (start 1, last turn 0). |
| Dalek Tyranny | Scenario/Dalek Tyranny/DALEK.SCN | multi-map refusal | it has 4 maps, and the original's AI plays on all of them or not at all |
| Escape from Sol v1.2 | Scenario/Escape from Sol/Escape-From-Sol.SCN | failed to open | No civilization has units or cities in this file |
| Extermination | Scenario/Extermination/Exterm1.SCN | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Ice Planet | Scenario/ICEPLNET/ICEPLNET.SCN | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Lost Legions v1.1 | Scenario/Lost Legions/Lost Legions.SCN | no deadline | No future last turn is set (start 0, last turn 0). |
| Mars Now! | Scenario/MARS/MARS.SCN | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Master of Magic | Scenario/MOMJR/MOM_JR.SCN | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Master of Orion | Scenario/MOOJR/MOO_JR.SCN | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Midgard (Fantastic Worlds) | Scenario/MIDGARD/MIDGARD.SCN | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Midgard (Test of Time) | Midgard/Midgard.SCN | multi-map refusal | it has 4 maps, and the original's AI plays on all of them or not at all |
| Mordor | Scenario/Mordor/Mordor.SCN | no deadline | No future last turn is set (start 1, last turn 0). |
| Mordor (Extended Version) | Scenario/Mordor/Extended Version.SCN | multi-map refusal | it has 2 maps, and the original's AI plays on all of them or not at all |
| Mordor (German Extended Version) | Scenario/Mordor/Mordor Deutsch/Erweiterte Version.SCN | multi-map refusal | it has 2 maps, and the original's AI plays on all of them or not at all |
| Mordor (German) | Scenario/Mordor/Mordor Deutsch/Mordor.SCN | no deadline | No future last turn is set (start 1, last turn 0). |
| Necrociv - The Rise of the Necromancer | Scenario/Necrociv/necrociv.SCN | multi-map refusal | it has 2 maps, and the original's AI plays on all of them or not at all |
| SubWar | Scenario/SubWar/SUBWAR.SCN | no deadline | No future last turn is set (start 1, last turn 0). |
| The Age of Reptiles | Scenario/DINOSAUR/DINOSAUR.SCN | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| The Horror of Dracula | Scenario/Dracula/Dracula.SCN | multi-map refusal | it has 4 maps, and the original's AI plays on all of them or not at all |
| The Lost Colony | Scenario/Lost Colony/Lost.SCN | no verifiable verdict | The author gives progression and conquest routes to victory. The arena exposes no objective thresholds and its terminal event does not identify a winner. |
| The Time Threat Paradox (Time) | Scenario/Time Threat Paradox Time/Time.SCN | multi-map refusal | it has 4 maps, and the original's AI plays on all of them or not at all |
| The Time Threat Paradox (Time2) | Scenario/Time Threat Paradox Time2/Time2.SCN | multi-map refusal | it has 4 maps, and the original's AI plays on all of them or not at all |
| War of the Ring v1.11 | — | missing file | only on the forum, behind its bot check |
| Xarthage | Scenario/Xarthage/XARTHAGE.SCN | no deadline | No future last turn is set (start 1, last turn 0). |
| A Divided Nation - US Civil War | — | missing file | the page has no file (its text is another scenario's) |
| The Age of Reformation | — | missing file | only on the forum, behind its bot check |
| Colonialism | Scenario/Colonialism/Colonialism.scn | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Conquista | Scenario/Conquista/Conquista.scn | no verifiable verdict | The arena exposes no objective victory thresholds and no verifiable winner for a scenario event. |
| Battle of Alesia 52 BC | — | missing file | only on the forum, behind its bot check |
| Congo! | — | missing file | no file on the wiki; the page of Great War of Africa has it |
| The Korean War ToTPP | — | missing file | the page has no file |
