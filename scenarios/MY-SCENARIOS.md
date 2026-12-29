# My scenarios

Ready to play on this computer, in the working copy `/path/to/CIVTOT-lab`. Your original at `/path/to/CIVTOT` was not changed, except that the scenarios from your own zips folder that open were also added under its Scenario folder, as you asked (existing folders untouched). Each command starts in the ToTEngine source folder and opens the browser client. For **Play**, choose **Open scenario (experimental)**, pick the file shown, and press **Begin**. For **Watch**, the game starts straight away with the computer playing every side. The original game's AI is used where it can play the scenario; where it cannot (several maps), ToTEngine's own AI is named.

Installed scenarios with a file: 187. Ages are grouped below.

## Ancient

### Alexander the Great

**Play as:** Macedonians, Persians  
**How it is won:** not said  
**File:** `Scenario/ALEXANDR/Alexandr.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/ALEXANDR/Alexandr.scn" --seed=1 --bots=original-units-1
```

### All Under Heaven

**Play as:** any of seven Chinese states (Chi, Wei, Chin, Chao, Han, Chu, Hsiung-Nu)  
**How it is won:** unify China for a marginal victory; recreate the Han Empire at its height for a decisive victory  
**File:** `Scenario/All Under Heaven/heaven.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/All Under Heaven/heaven.scn" --seed=1 --bots=original-units-1
```

### Ancient Empires 1200 BC

**Play as:** Egypt, Babylon, Assyria, Hittites, Sea Peoples  
**How it is won:** 30 or 45 of 52 objectives  
**File:** `Scenario/ToT_AE-1200BC/ae-1200b.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/ToT_AE-1200BC/ae-1200b.scn" --seed=1 --bots=original-units-1
```

### Ancient Empires 3500 BC

**Play as:** any of seven ancient Near Eastern civilisations (use its matching events file)  
**How it is won:** conquer the region (the 'Alexander Solution') by 0 AD  
**File:** `Scenario/Ancient Empires 3500 BC/AE-3500B.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Ancient Empires 3500 BC/AE-3500B.SCN" --seed=1 --bots=original-units-1
```

### Ancient Steel

**Play as:** any  
**How it is won:** none  
**File:** `Scenario/Ancient Steel/ANCIENT STEEL.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Ancient Steel/ANCIENT STEEL.SCN" --seed=1 --bots=original-units-1
```

### Britain 53 AD

**Play as:** any side (Romans or the British tribes)  
**How it is won:** not stated (objective points over 125 turns)  
**File:** `Scenario/Britain 53 AD/BRIT53.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Britain 53 AD/BRIT53.SCN" --seed=1 --bots=original-units-1
```

### Caesar's Gallic Wars

**Play as:** Romans  
**How it is won:** 70 of 76 objectives in 106 turns  
**File:** `Scenario/Caesar/Caesar.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Caesar/Caesar.scn" --seed=1 --bots=original-units-1
```

### Celts and Iberians

**Play as:** any side; Romans or Carthaginians are easiest, Celtic tribes harder  
**How it is won:** hold most objective cities: 1 point each, 2 with a wonder (objective scoring)  
**File:** `Scenario/Celts and Iberians/Silverco.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Celts and Iberians/Silverco.scn" --seed=1 --bots=original-units-1
```

### Classical World

**Play as:** any of seven (Romans, Macedonians, Teutons, Ptolemies, Seleucids, Carthaginians, Maurya)  
**How it is won:** conquer as much as possible and survive to the 21st century  
**File:** `Scenario/Classical World/BC300.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Classical World/BC300.scn" --seed=1 --bots=original-units-1
```

### Classical World (obj)

**Play as:** any of seven (Romans, Macedonians, Teutons, Ptolemies, Seleucids, Carthaginians, Maurya)  
**How it is won:** hold as many objective cities as possible (objective version)  
**File:** `Scenario/Classical World/BC300.obj.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Classical World/BC300.obj.scn" --seed=1 --bots=original-units-1
```

### Constantine

**Play as:** Constantine's Romans  
**How it is won:** regions named by its author, 189 turns  
**File:** `Scenario/ToT_Constantine/Const.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/ToT_Constantine/Const.scn" --seed=1 --bots=original-units-1
```

### Cradle of Blood (COMPLETE)

**Play as:** the six empires  
**How it is won:** not said  
**File:** `Scenario/Cradle of Blood/COMPLETE.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Cradle of Blood/COMPLETE.SCN" --seed=1 --bots=original-units-1
```

### Cradle of Blood (HEARTLAND)

**Play as:** the six empires  
**How it is won:** not said  
**File:** `Scenario/Cradle of Blood/HEARTLAND.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Cradle of Blood/HEARTLAND.SCN" --seed=1 --bots=original-units-1
```

### Germanicus on the Rhine

**Play as:** Rhine Legions  
**How it is won:** 24 cities, 3 eagles and Arminius in 53 turns, and no global warming  
**File:** `Scenario/Germanicus/Germanicus.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Germanicus/Germanicus.scn" --seed=1 --bots=original-units-1
```

### Hannibal

**Play as:** Carthaginians  
**How it is won:** Italy, with Hannibal alive  
**File:** `Scenario/Hannibal/Hannibal.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Hannibal/Hannibal.scn" --seed=1 --bots=original-units-1
```

### Hellas

**Play as:** any Greek city-state (Sparta easiest, Thebes hardest); Persians playable  
**How it is won:** objective-point victory (hold cities that give VPs)  
**File:** `Scenario/Hellas/Hellas.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Hellas/Hellas.scn" --seed=1 --bots=original-units-1
```

### Imperium Romanum

**Play as:** Romans (mainly designed for them), Macedonians or Phoenicians  
**How it is won:** capture all cities  
**File:** `Scenario/Imperium Romanum/Imperium.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Imperium Romanum/Imperium.scn" --seed=1 --bots=original-units-1
```

### Quest for Asia

**Play as:** Macedonians (designed for it; seven sides playable)  
**How it is won:** conquer the world; 45 of 88 objectives is marginal victory, 85 decisive  
**File:** `Scenario/Quest for Asia/Alex.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Quest for Asia/Alex.scn" --seed=1 --bots=original-units-1
```

### Roman Civil Wars

**Play as:** any; the Senate is the easiest  
**How it is won:** 24 or 36 of 67 points  
**File:** `Scenario/Roman Civil Wars/RomCivWars.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Roman Civil Wars/RomCivWars.SCN" --seed=1 --bots=original-units-1
```

### Spartacus

**Play as:** Gladiators under Spartacus  
**How it is won:** follow the quest chain (about 200 turns, then final unlimited part) to freedom; keep Spartacus alive or you lose  
**File:** `Scenario/Spartacus/spartac.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Spartacus/spartac.scn" --seed=1 --bots=original-units-1
```

### The Fall of Rome

**Play as:** any  
**How it is won:** lands named for each side  
**File:** `FallRome/ROMFALL.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=FallRome/ROMFALL.scn" --seed=1 --bots=original-units-1
```

### The Fall of Rome (Anglo-Saxons)

**Play as:** any  
**How it is won:** lands named for each side  
**File:** `FallRome/SCN/ROMFALL_SAX.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=FallRome/SCN/ROMFALL_SAX.scn" --seed=1 --bots=original-units-1
```

### The Fall of Rome (Byzantines)

**Play as:** any  
**How it is won:** lands named for each side  
**File:** `FallRome/SCN/ROMFALL_ERE.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=FallRome/SCN/ROMFALL_ERE.scn" --seed=1 --bots=original-units-1
```

### The Fall of Rome (Franks)

**Play as:** any  
**How it is won:** lands named for each side  
**File:** `FallRome/SCN/ROMFALL_FRA.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=FallRome/SCN/ROMFALL_FRA.scn" --seed=1 --bots=original-units-1
```

### The Fall of Rome (Huns)

**Play as:** any  
**How it is won:** lands named for each side  
**File:** `FallRome/SCN/ROMFALL_HUN.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=FallRome/SCN/ROMFALL_HUN.scn" --seed=1 --bots=original-units-1
```

### The Fall of Rome (Vandals)

**Play as:** any  
**How it is won:** lands named for each side  
**File:** `FallRome/SCN/ROMFALL_VAN.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=FallRome/SCN/ROMFALL_VAN.scn" --seed=1 --bots=original-units-1
```

### The Fall of Rome (Visigoths)

**Play as:** any  
**How it is won:** lands named for each side  
**File:** `FallRome/SCN/ROMFALL_VIS.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=FallRome/SCN/ROMFALL_VIS.scn" --seed=1 --bots=original-units-1
```

### The Fall of Rome (West Romans)

**Play as:** any  
**How it is won:** lands named for each side  
**File:** `FallRome/SCN/ROMFALL_WRE.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=FallRome/SCN/ROMFALL_WRE.scn" --seed=1 --bots=original-units-1
```

### The Rise of Rome

**Play as:** any  
**How it is won:** not said  
**File:** `Scenario/ROME/ROME.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/ROME/ROME.SCN" --seed=1 --bots=original-units-1
```

### Warring States

**Play as:** any  
**How it is won:** the six others destroyed  
**File:** `Scenario/china/Warring States.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/china/Warring States.scn" --seed=1 --bots=original-units-1
```

## Age of Discovery

### Colonialism

**Play as:** any of five major powers (Portuguese, Dutch, French, Habsburgs, English)  
**How it is won:** 246 turns; several victory conditions, including world dominance (readme)  
**File:** `Scenario/Colonialism/Colonialism.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Colonialism/Colonialism.scn" --seed=1 --bots=original-units-1
```

### Conquista

**Play as:** any of seven factions; English, French and Spanish easier, Dutch and Portuguese medium, Incas and Aztecs hard  
**How it is won:** not stated in the readme (objective scoring, 250 turns)  
**File:** `Scenario/Conquista/Conquista.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Conquista/Conquista.scn" --seed=1 --bots=original-units-1
```

## Middle Ages

### Cross and Crescent

**Play as:** any  
**How it is won:** not said  
**File:** `Scenario/CROSCRES/CROSCRES.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/CROSCRES/CROSCRES.SCN" --seed=1 --bots=original-units-1
```

### Cross and Crescent ToT

**Play as:** Germans, Franks or English recommended  
**How it is won:** take the goal cities (mostly Muslim-held); research is key  
**File:** `Scenario/Cross and Crescent ToT/cross.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Cross and Crescent ToT/cross.scn" --seed=1 --bots=original-units-1
```

### Daroae

**Play as:** Byzantines are the protagonists; the other six are playable  
**How it is won:** Byzantines reconquer their lost cities; 95 of 108 objectives decisive, 75 marginal (below 55 marginal defeat)  
**File:** `Scenario/Daroae/Daroae.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Daroae/Daroae.scn" --seed=1 --bots=original-units-1
```

### Fading Lights

**Play as:** Byzantines are the intended side; Latins an alternative; Egyptians not for play  
**How it is won:** not stated in the readme (objective points; 201 turns)  
**File:** `Scenario/Fading Lights/Fading Lights.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Fading Lights/Fading Lights.scn" --seed=1 --bots=original-units-1
```

### Hammer of the North

**Play as:** any of seven (Norsemen, Danes, Germans, Anglo-Saxons, Franks, Frisians, Scots); Vikings easier, Anglo-Saxons and Scots harder  
**How it is won:** not stated (objective points; 102 turns)  
**File:** `Scenario/Hammer of the North/hammer.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Hammer of the North/hammer.scn" --seed=1 --bots=original-units-1
```

### Hundred Years War

**Play as:** French or English recommended; all seven kingdoms playable  
**How it is won:** conquer France; objective points, doubling your starting score counts as doing well  
**File:** `Scenario/Hundred Years War/100years.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Hundred Years War/100years.scn" --seed=1 --bots=original-units-1
```

### Hundred Years' War

**Play as:** England, France  
**How it is won:** not said  
**File:** `Scenario/HundredYrs/HundredYrs.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/HundredYrs/HundredYrs.scn" --seed=1 --bots=original-units-1
```

### Jihad, the Rise of Islam

**Play as:** Arabs, Byzantines  
**How it is won:** not said  
**File:** `Scenario/JIHAD/jihad.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/JIHAD/jihad.SCN" --seed=1 --bots=original-units-1
```

### Mongols ToT v3.1a

**Play as:** Mongols, Khwarizmians, Sung, Indians  
**How it is won:** not said  
**File:** `Scenario/Mongols/Mongols.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Mongols/Mongols.scn" --seed=1 --bots=original-units-1
```

### Reconquista

**Play as:** all but the French  
**How it is won:** cities held  
**File:** `Scenario/Reconquista/Reconq.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Reconquista/Reconq.scn" --seed=1 --bots=original-units-1
```

### Samurai

**Play as:** Hojo, Taira, Shimaru, Minamoto  
**How it is won:** not said  
**File:** `Scenario/SAMURAI/SAMURAI.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/SAMURAI/SAMURAI.SCN" --seed=1 --bots=original-units-1
```

### Seize the Crown

**Play as:** four baronial families recommended (Bigod, de Bohun, Neville, de Lacy); Stephen, Matilda or King David possible  
**How it is won:** hold the majority of English towns within 50 years (200 turns)  
**File:** `Scenario/Seize the Crown/stc.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Seize the Crown/stc.scn" --seed=1 --bots=original-units-1
```

### The Age of Crusades

**Play as:** any  
**How it is won:** most cities in 1250  
**File:** `Scenario/AgeOfCrusades/MEDIEVAL.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/AgeOfCrusades/MEDIEVAL.SCN" --seed=1 --bots=original-units-1
```

### The Conquest of Britain

**Play as:** any  
**How it is won:** not said  
**File:** `Scenario/BRIT1011/BRITAIN.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/BRIT1011/BRITAIN.SCN" --seed=1 --bots=original-units-1
```

### The Crusades

**Play as:** Normans, French, Germans, English  
**How it is won:** not said  
**File:** `Scenario/CRUSADES/crusades.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/CRUSADES/crusades.scn" --seed=1 --bots=original-units-1
```

### The Fall of Great Kesh

**Play as:** any  
**How it is won:** not said  
**File:** `Scenario/KESH/KESH.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/KESH/KESH.SCN" --seed=1 --bots=original-units-1
```

### The Mongol Horde

**Play as:** Mongols, Turks, Franks  
**How it is won:** not said  
**File:** `Scenario/MONGOL/mongol.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/MONGOL/mongol.SCN" --seed=1 --bots=original-units-1
```

### The Teutonic Knights (Die Ordensritter)

**Play as:** any  
**How it is won:** most cities  
**File:** `Scenario/Orden/orden.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Orden/orden.scn" --seed=1 --bots=original-units-1
```

### The Viking Age

**Play as:** any  
**How it is won:** not said  
**File:** `Scenario/Viking Age/Viking Age.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Viking Age/Viking Age.scn" --seed=1 --bots=original-units-1
```

### War of the Roses

**Play as:** Lancaster, York  
**How it is won:** all cities of the other rose  
**File:** `Scenario/Rosewar/ROSEWAR.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Rosewar/ROSEWAR.SCN" --seed=1 --bots=original-units-1
```

## Renaissance to 18th century

### American War of Independence

**Play as:** British  
**How it is won:** not said  
**File:** `Scenario/AWI/AWI.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/AWI/AWI.scn" --seed=1 --bots=original-units-1
```

### Blood and Sieges

**Play as:** any of seven empires (Muscovites, Poles-Lithuanians, Prussians, Imperials, French, British, Ottomans)  
**How it is won:** no victory condition (sandbox)  
**File:** `Scenario/Blood and Sieges/BaS.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Blood and Sieges/BaS.SCN" --seed=1 --bots=original-units-1
```

### Carolus

**Play as:** Habsburgs/Charles V (featured); other powers playable  
**How it is won:** as Habsburgs, defeat France, the Protestants and the Ottomans (taking Istanbul wins); other powers have their own goals  
**File:** `Scenario/Carolus/carolus.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Carolus/carolus.scn" --seed=1 --bots=original-units-1
```

### Casus Belli

**Play as:** Russia, Prussia, Denmark-Norway, Sweden or Poland-Saxony (not Holstein-Gottorp)  
**How it is won:** no single win rule in the readme; war to December 1721 (objective points)  
**File:** `Scenario/Casus Belli/cb.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Casus Belli/cb.scn" --seed=1 --bots=original-units-1
```

### Frederick the Great

**Play as:** Prussians  
**How it is won:** not said  
**File:** `Scenario/Frederick/Frederick.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Frederick/Frederick.scn" --seed=1 --bots=original-units-1
```

### Sengoku Jidai

**Play as:** any of seven clans (Shimazu, Hojo, Mori, Oda, Imagawa, Takeda, Uesugi)  
**How it is won:** not stated (objective points; 120 turns; each clan has its own strengths)  
**File:** `Scenario/Sengoku Jidai/Sengoku.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Sengoku Jidai/Sengoku.scn" --seed=1 --bots=original-units-1
```

### Sengoku Jidai v2.0

**Play as:** any  
**How it is won:** not said  
**File:** `Scenario/sengoku/sengoku.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/sengoku/sengoku.scn" --seed=1 --bots=original-units-1
```

### Settle Cali.

**Play as:** any  
**How it is won:** not said  
**File:** `Scenario/REBEL/REBEL.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/REBEL/REBEL.SCN" --seed=1 --bots=original-units-1
```

### Sobieski

**Play as:** Poles and Lithuanians only  
**How it is won:** achieve the author's objectives (recover the eastern lands, relieve Vienna etc.) by Sobieski's death in 1696  
**Note:** does not open here: resource exceeds 16 MiB  
**File:** `Scenario/Sobieski/sobieski.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Sobieski/sobieski.SCN" --seed=1 --bots=original-units-1
```

### Struggle for Empire

**Play as:** English or French recommended; Spanish possible; the Indian tribes are not for play  
**How it is won:** objective scoring (Seven Years War in North America)  
**Note:** does not open here: the unit/city counts (@698/@700) do not frame valid city records  
**File:** `Scenario/Struggle for Empire/frenchy.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Struggle for Empire/frenchy.scn" --seed=1 --bots=original-units-1
```

### The Age of Discovery

**Play as:** the five sea powers  
**How it is won:** not said  
**File:** `Scenario/DISCOVER/DISCOVER.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/DISCOVER/DISCOVER.SCN" --seed=1 --bots=original-units-1
```

### The American Revolution

**Play as:** British, Americans  
**How it is won:** not said  
**File:** `Scenario/INDEPEND/independ.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/INDEPEND/independ.scn" --seed=1 --bots=original-units-1
```

### The English Civil War v2.3

**Play as:** Royalists, Parliament  
**How it is won:** not said  
**File:** `Scenario/EnglishCivilWar/1642-49.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/EnglishCivilWar/1642-49.scn" --seed=1 --bots=original-units-1
```

### The Habsburg Bid for Mastery v2.0

**Play as:** Habsburgs, five more  
**How it is won:** Europe united  
**File:** `Scenario/Habsburg/habsburg.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Habsburg/habsburg.scn" --seed=1 --bots=original-units-1
```

### The Italian Wars

**Play as:** all but the Hungarians  
**How it is won:** most Italian cities in 1544  
**File:** `Scenario/ItalianWars/Italy.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/ItalianWars/Italy.scn" --seed=1 --bots=original-units-1
```

### The Spanish Armada v1.4

**Play as:** Spain, England  
**How it is won:** England taken in 60 turns  
**File:** `Scenario/Armada/armada.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Armada/armada.scn" --seed=1 --bots=original-units-1
```

### The Thirty Years' War v2.3

**Play as:** any  
**How it is won:** aims by nation  
**File:** `Scenario/30YearsWar/30years.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/30YearsWar/30years.SCN" --seed=1 --bots=original-units-1
```

### Thirty Years War

**Play as:** any of seven powers (Imperials, Danish, French, Spanish, Swedish, Polish, Protestants)  
**How it is won:** each power has its own objectives (e.g. Habsburgs recover the Netherlands and Alsace; France break the Habsburgs)  
**File:** `Scenario/Thirty Years War/30yw.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Thirty Years War/30yw.scn" --seed=1 --bots=original-units-1
```

## Napoleonic

### Bonaparte II

**Play as:** any of seven powers (French or English natural choices)  
**How it is won:** victory points: 150% marginal win, 200% decisive win (ends July 1815)  
**File:** `Scenario/Bonaparte II/bonapart.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Bonaparte II/bonapart.scn" --seed=1 --bots=original-units-1
```

### Bonaparte II (older edition)

**Play as:** any  
**How it is won:** points in brackets after the cities' names, up to June 1815; the game's own page is to be passed over  
**File:** `Scenario/Bonaparte2/bonapart.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Bonaparte2/bonapart.scn" --seed=1 --bots=original-units-1
```

### The Age of Napoleon

**Play as:** French, British, Russians, Austrians  
**How it is won:** not said  
**File:** `Scenario/NAPOLEON/napoleon.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/NAPOLEON/napoleon.SCN" --seed=1 --bots=original-units-1
```

### The Age of Napoleon

**Play as:** French, British, Russians, Austrians  
**How it is won:** not said  
**File:** `Scenario/Napoleon_I/Napoleon.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Napoleon_I/Napoleon.scn" --seed=1 --bots=original-units-1
```

### The Age of Napoleon v1.2

**Play as:** all but the European Coalition  
**How it is won:** not said  
**File:** `Scenario/TAONv1.2/The Age of Napoleon.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/TAONv1.2/The Age of Napoleon.scn" --seed=1 --bots=original-units-1
```

### War of 1812 v1.2

**Play as:** British  
**How it is won:** Canada held to about turn 27  
**File:** `Scenario/War1812/1812.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/War1812/1812.scn" --seed=1 --bots=original-units-1
```

## Industrial

### A House Divided 1861 -1865

**Play as:** Union  
**How it is won:** most of the Confederate objectives by June 1865  
**File:** `Scenario/A House Divided/AHD1861.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/A House Divided/AHD1861.scn" --seed=1 --bots=original-units-1
```

### American Civil War

**Play as:** Union, Confederates  
**How it is won:** 12 and 16 of the objective cities; the South wins at once on turn 48 if it holds a listed Northern city  
**File:** `Scenario/American Civil War/American Civil War.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/American Civil War/American Civil War.scn" --seed=1 --bots=original-units-1
```

### Blood and Iron v2.01

**Play as:** all but the Neutro-Germans  
**How it is won:** not said  
**File:** `Scenario/BloodAndIron/blood&iron201.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/BloodAndIron/blood&iron201.scn" --seed=1 --bots=original-units-1
```

### Brown Man's Burden

**Play as:** any of seven tribes (Italy, Germany, Britain, France, Portugal, Ottomans, Abyssinia)  
**How it is won:** objective scoring, 1889-1914  
**File:** `Scenario/Brown Man's Burden/1889.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Brown Man's Burden/1889.scn" --seed=1 --bots=original-units-1
```

### El Aurens v2

**Play as:** Entente Allies  
**How it is won:** **by the game's points**: 5 a citizen, 100 a wonder, −100 for each unit lost, 1,000 for the transfers to France (a spaceship)  
**File:** `Scenario/El Aurens/1915dec.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/El Aurens/1915dec.scn" --seed=1 --bots=builtin-1
```

### Imperialism 1870

**Play as:** any of the imperial powers (Britain easiest, the others a challenge)  
**How it is won:** take over the world by 1900, or win the World War (readme's victory conditions)  
**File:** `Scenario/Imperialism 1870/imp1870.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Imperialism 1870/imp1870.scn" --seed=1 --bots=original-units-1
```

### The American Civil War

**Play as:** Federals, Confederates  
**How it is won:** not said  
**File:** `Scenario/CIVILWAR/civilwar.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/CIVILWAR/civilwar.SCN" --seed=1 --bots=original-units-1
```

### The Boer War v1.4

**Play as:** Boers, British; Portuguese, Germans  
**How it is won:** not said  
**File:** `Scenario/BoerWar/BoerWar.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/BoerWar/BoerWar.scn" --seed=1 --bots=original-units-1
```

### The Great Game - Russia and England in Central Asia v2

**Play as:** Russians, British  
**How it is won:** not said  
**File:** `Scenario/GreatGame/grtgame.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/GreatGame/grtgame.scn" --seed=1 --bots=original-units-1
```

### The River War v4.0

**Play as:** British  
**How it is won:** not said  
**File:** `Scenario/River War/riverwar.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/River War/riverwar.scn" --seed=1 --bots=original-units-1
```

### The World of Jules Verne

**Play as:** Anglo and Continental Alliance; three more  
**How it is won:** not said  
**File:** `Scenario/VERNE/VERNE.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/VERNE/VERNE.SCN" --seed=1 --bots=original-units-1
```

### Warlords of China

**Play as:** not said  
**How it is won:** not said  
**File:** `Scenario/Warlords of China/Warlords.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Warlords of China/Warlords.scn" --seed=1 --bots=original-units-1
```

## First World War

### Age of World Wars

**Play as:** not said (seven powers: Russia, Japan, France, Germany, America, England, China)  
**How it is won:** not stated (no readme; objective points)  
**File:** `Scenario/Age of World Wars/1914july.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Age of World Wars/1914july.scn" --seed=1 --bots=original-units-1
```

### Great War Highway to Hell

**Play as:** Central Powers or Entente Cordiale (alternative WWI)  
**How it is won:** not stated in the readme (alternative WWI; objective points, 52 turns)  
**File:** `Scenario/Great War Highway to Hell/greatwar.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Great War Highway to Hell/greatwar.scn" --seed=1 --bots=original-units-1
```

### Kaiser

**Play as:** any of seven powers (German Reich/Central Powers, Russia, Entente, Japan, Ottoman Empire, Italy, Free Nations)  
**How it is won:** not stated ('survive the Great War'; objective points, 240 turns)  
**File:** `Scenario/Kaiser/KAISER.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Kaiser/KAISER.scn" --seed=1 --bots=original-units-1
```

### Red October - The Russian Civil War

**Play as:** Bolsheviks  
**How it is won:** 26 or 38 of 43 objectives, 48 turns  
**File:** `Scenario/Red October/RedOct.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Red October/RedOct.SCN" --seed=1 --bots=original-units-1
```

### The First World War v2.0

**Play as:** any  
**How it is won:** not said  
**File:** `Scenario/WW1v2/WW1V2.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/WW1v2/WW1V2.SCN" --seed=1 --bots=original-units-1
```

### The Great War

**Play as:** Central Powers, British, French, Russians  
**How it is won:** not said  
**File:** `Scenario/WW1/WW1.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/WW1/WW1.SCN" --seed=1 --bots=original-units-1
```

### World War One v2.0

**Play as:** all but Italy  
**How it is won:** not said  
**File:** `Scenario/WorldWarOne/worldwarone.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/WorldWarOne/worldwarone.scn" --seed=1 --bots=original-units-1
```

## Second World War

### 2194 Days

**Play as:** any of the five main sides (Germany, Britain, USA, Japan, USSR)  
**How it is won:** Germans capture and hold target cities in Europe, Africa and the USSR; Japan wins with them; Allies win by liberating Europe  
**File:** `Scenario/2194 Days/2194days.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/2194 Days/2194days.scn" --seed=1 --bots=original-units-1
```

### Battle of France 1944

**Play as:** Allies  
**How it is won:** objectives held on turn 46  
**File:** `Scenario/Battle of France/BoF1944.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Battle of France/BoF1944.scn" --seed=1 --bots=original-units-1
```

### Battle of Italy 1943 - 1945

**Play as:** Allies (Allied Commander)  
**How it is won:** 28 objective points decisive, 24 marginal; defeat if under 14 by turn 49 or under 19 by turn 62  
**File:** `Scenario/Battle of Italy/BoI_1943.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Battle of Italy/BoI_1943.scn" --seed=1 --bots=original-units-1
```

### Battle of Iwo Jima 1945

**Play as:** Americans  
**How it is won:** all 5 objectives  
**File:** `Scenario/Iwo Jima/BOIJ45.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Iwo Jima/BOIJ45.scn" --seed=1 --bots=builtin-1
```

### Battle World War II

**Play as:** any  
**How it is won:** none  
**File:** `Scenario/Battle WWII/battle1.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Battle WWII/battle1.SCN" --seed=1 --bots=original-units-1
```

### Burma Campaign

**Play as:** British  
**How it is won:** all of India and five towns of Burma on turn 68, and a free way to Kunming  
**File:** `Scenario/Burma Campaign/Burma Campaign.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Burma Campaign/Burma Campaign.SCN" --seed=1 --bots=original-units-1
```

### Cruel Sea

**Play as:** Germany designed for it; English/Americans playable but easy; Italians maybe; Soviets, Neutrals, Vichy not playable  
**How it is won:** German navy sinks as many Allied ships as possible; positive net ship score wins (spreadsheet)  
**File:** `Scenario/Cruel Sea/CruelSea.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Cruel Sea/CruelSea.scn" --seed=1 --bots=original-units-1
```

### Dainichi Sekai Taisen

**Play as:** Japanese only  
**How it is won:** capture 32 objective cities by August 1945  
**File:** `Scenario/Dainichi Sekai Taisen/DST.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Dainichi Sekai Taisen/DST.scn" --seed=1 --bots=original-units-1
```

### Dainichi Sekai Taisen (Indochina)

**Play as:** Japanese only  
**How it is won:** capture 32 objective cities by August 1945 (starts February 1940)  
**File:** `Scenario/Dainichi Sekai Taisen/Indochina.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Dainichi Sekai Taisen/Indochina.scn" --seed=1 --bots=original-units-1
```

### Dainichi Sekai Taisen (Pearl Harbor)

**Play as:** Japanese only  
**How it is won:** capture 32 objective cities by August 1945 (starts November 1941)  
**File:** `Scenario/Dainichi Sekai Taisen/Pearlharbor.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Dainichi Sekai Taisen/Pearlharbor.scn" --seed=1 --bots=original-units-1
```

### Dictator II - Final Battle v2.1

**Play as:** any of the five great powers  
**How it is won:** towns named for each  
**File:** `Scenario/Dictator II/dict-final1.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Dictator II/dict-final1.SCN" --seed=1 --bots=original-units-1
```

### Dictator V

**Play as:** any  
**How it is won:** conquest  
**File:** `Scenario/Dictator V/D5.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Dictator V/D5.SCN" --seed=1 --bots=original-units-1
```

### Dictator VI - Nations of Steel

**Play as:** any  
**How it is won:** conquest  
**File:** `Scenario/Dictator VI/DictatorVI.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Dictator VI/DictatorVI.SCN" --seed=1 --bots=original-units-1
```

### Dictator VII v2

**Play as:** any  
**How it is won:** conquest  
**File:** `Scenario/Dictator VII/Dictator7.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Dictator VII/Dictator7.scn" --seed=1 --bots=original-units-1
```

### East Wind, Rain

**Play as:** any  
**How it is won:** not said  
**File:** `Scenario/EASTWIND/EASTWIND.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/EASTWIND/EASTWIND.SCN" --seed=1 --bots=original-units-1
```

### Epic Casual WWII Europe (Italian)

**Play as:** the Italian file  
**How it is won:** objectives of the file (not described in the README; Lua scripts are not run here)  
**File:** `Scenario/Epic Casual WWII Europe/EpicCasualWWiiEuropeItalian.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Epic Casual WWII Europe/EpicCasualWWiiEuropeItalian.SCN" --seed=1 --bots=original-units-1
```

### Epic Casual WWII Europe (Nazi)

**Play as:** the Nazi file (also used for other sides such as France, England, Spain or the USSR)  
**How it is won:** objectives of the file (not described in the README; Lua scripts are not run here)  
**File:** `Scenario/Epic Casual WWII Europe/EpicCasualWWiiEuropeNazi.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Epic Casual WWII Europe/EpicCasualWWiiEuropeNazi.SCN" --seed=1 --bots=original-units-1
```

### Epic Casual WWII Europe (Turc)

**Play as:** the Turc file  
**How it is won:** objectives of the file (not described in the README; Lua scripts are not run here)  
**File:** `Scenario/Epic Casual WWII Europe/EpicCasualWWiiEuropeTurc.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Epic Casual WWII Europe/EpicCasualWWiiEuropeTurc.SCN" --seed=1 --bots=original-units-1
```

### Fortress Europe

**Play as:** Allies  
**How it is won:** 142 or 156 objectives; Suez lost is all lost  
**File:** `Scenario/Fortress Europe/FORTRESSv1-3BETA.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Fortress Europe/FORTRESSv1-3BETA.scn" --seed=1 --bots=original-units-1
```

### Fortress Sevastopol

**Play as:** Axis (German 11. Armee attacking)  
**How it is won:** take the fortress and destroy the Soviet forces in the area (32 turns)  
**File:** `Scenario/Fortress Sevastopol/fortress.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Fortress Sevastopol/fortress.scn" --seed=1 --bots=original-units-1
```

### Kyokujitsu beta (kbrink)

**Play as:** IJA, IJN  
**How it is won:** an aim in each of the first five parts  
**File:** `Scenario/Kyokujitsu/kbrink.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Kyokujitsu/kbrink.scn" --seed=1 --bots=builtin-1
```

### Kyokujitsu beta (kjitsu)

**Play as:** IJA, IJN  
**How it is won:** an aim in each of the first five parts  
**File:** `Scenario/Kyokujitsu/kjitsu.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Kyokujitsu/kjitsu.SCN" --seed=1 --bots=builtin-1
```

### Operation Market Garden

**Play as:** Allies  
**How it is won:** 20 units near Deelen and a supply line; **the game's own verdict is to be passed over**  
**File:** `Scenario/Market Garden/Market-Garden.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Market Garden/Market-Garden.scn" --seed=1 --bots=original-units-1
```

### Operation Sea Lion

**Play as:** Germans  
**How it is won:** 7 or 9 of 9 cities on turn 68  
**File:** `Scenario/Sea Lion/SeaLion v2.0.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Sea Lion/SeaLion v2.0.SCN" --seed=1 --bots=original-units-1
```

### Red Front

**Play as:** Soviets only  
**How it is won:** defeat the German invasion by November 1945  
**File:** `Scenario/Red Front/Redfront.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Red Front/Redfront.scn" --seed=1 --bots=original-units-1
```

### Spanish Civil War GCE

**Play as:** Nationalists or Republicans (designed for two human players)  
**How it is won:** Nationalists take all Republican cities; Republicans stop them and regain all Spain  
**File:** `Scenario/Spanish Civil War GCE/GCE.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Spanish Civil War GCE/GCE.scn" --seed=1 --bots=original-units-1
```

### The Eurasian Wars

**Play as:** all but the Neutrals  
**How it is won:** conquest  
**File:** `Scenario/Eurasian Wars/EW.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Eurasian Wars/EW.scn" --seed=1 --bots=original-units-1
```

### The Spanish Civil War ToTPP

**Play as:** Republicans  
**How it is won:** more than 56 or 82 points  
**File:** `Scenario/Spanish Civil War/SPANISH CIVIL WAR v2 ToTPP.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Spanish Civil War/SPANISH CIVIL WAR v2 ToTPP.scn" --seed=1 --bots=original-units-1
```

### Total War 1941 - 1945 (TotalWar)

**Play as:** Americans or British, by the start  
**How it is won:** objectives and wonders in September 1945  
**File:** `Scenario/Total War/TotalWar.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Total War/TotalWar.scn" --seed=1 --bots=original-units-1
```

### Total War 1941 - 1945 (TotalWar_BR)

**Play as:** Americans or British, by the start  
**How it is won:** objectives and wonders in September 1945  
**File:** `Scenario/Total War/Events/TotalWar_BR.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Total War/Events/TotalWar_BR.scn" --seed=1 --bots=original-units-1
```

### Total War 1941 - 1945 (TotalWar_US)

**Play as:** Americans or British, by the start  
**How it is won:** objectives and wonders in September 1945  
**File:** `Scenario/Total War/Events/TotalWar_US.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Total War/Events/TotalWar_US.scn" --seed=1 --bots=original-units-1
```

### World War II, Europe

**Play as:** Central Powers, British, French, Russians  
**How it is won:** not said  
**File:** `Scenario/WWII/WWII.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/WWII/WWII.SCN" --seed=1 --bots=original-units-1
```

### Zweiter Weltkrieg

**Play as:** Axis in single player (Axis and Allies in two-player)  
**How it is won:** Axis take London and Moscow; Allies take Berlin  
**File:** `Scenario/Zweiter Weltkrieg/ZWK.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Zweiter Weltkrieg/ZWK.scn" --seed=1 --bots=original-units-1
```

## Cold War and after

### [The Korean War (Alpha)](https://sleague.civfanatics.com/index.php/The_Korean_War_(Alpha))

**Play as:** United Nations  
**How it is won:** 16 or 34 objectives  
**File:** `Scenario/Korea/Korea.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Korea/Korea.scn" --seed=1 --bots=original-units-1
```

### Cold War Flashpoint

**Play as:** Soviets or any European country; do not play the Neutrals  
**How it is won:** not stated (Soviets invade or not, Europeans defend; objective points, 241 turns)  
**File:** `Scenario/Cold War Flashpoint/europe.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Cold War Flashpoint/europe.scn" --seed=1 --bots=original-units-1
```

### Great War of Africa (congo[C])

**Play as:** Congo, Angola, Zimbabwe in one start, Rwanda, Uganda in the other  
**How it is won:** the whole of Congo  
**File:** `Scenario/Great War of Africa/congo[C].scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Great War of Africa/congo[C].scn" --seed=1 --bots=original-units-1
```

### Great War of Africa (congo[R])

**Play as:** Congo, Angola, Zimbabwe in one start, Rwanda, Uganda in the other  
**How it is won:** the whole of Congo  
**File:** `Scenario/Great War of Africa/congo[R].SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Great War of Africa/congo[R].SCN" --seed=1 --bots=original-units-1
```

### Iron Curtain v1.2

**Play as:** any  
**How it is won:** not said  
**File:** `Scenario/IronCurtain/Iron Curtain.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/IronCurtain/Iron Curtain.scn" --seed=1 --bots=original-units-1
```

### Six Days and Six Hours

**Play as:** Israelis  
**How it is won:** every city within reach in 4 turns, then three more wars  
**File:** `Scenario/SixDays/1967.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/SixDays/1967.scn" --seed=1 --bots=original-units-1
```

### Soviet Steel

**Play as:** four major powers (USSR, USA, Europe, China); the minor states are not for play  
**How it is won:** NATO and Warsaw Pact fight for victory (no explicit condition; 240 turns)  
**File:** `Scenario/Soviet Steel/Sov-Steel1.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Soviet Steel/Sov-Steel1.scn" --seed=1 --bots=original-units-1
```

### The Falklands War v2.1

**Play as:** any  
**How it is won:** the three towns, 12 turns  
**File:** `Scenario/Falklands/falkland.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Falklands/falkland.scn" --seed=1 --bots=original-units-1
```

### The Korean War Redux

**Play as:** not said  
**How it is won:** not said  
**File:** `Scenario/Korean War Redux/KOREAN WAR ToTPP v1.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Korean War Redux/KOREAN WAR ToTPP v1.scn" --seed=1 --bots=original-units-1
```

### The Yugoslav Wars v2.0

**Play as:** Serbs; Bosnians, Kosovars, NATO  
**How it is won:** all Serb cities  
**File:** `Scenario/Yugoslav Wars/yugoslav.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Yugoslav Wars/yugoslav.scn" --seed=1 --bots=original-units-1
```

### Vietnam 1965- 1975

**Play as:** South Vietnam  
**How it is won:** several ways  
**File:** `Scenario/Vietnam/Nam65.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Vietnam/Nam65.scn" --seed=1 --bots=builtin-1
```

### Yom Kipur -Day of Treason v2.0 + Mod

**Play as:** the side of the start file  
**How it is won:** not said  
**File:** `Scenario/YomKipur/Yom Kipur War.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/YomKipur/Yom Kipur War.scn" --seed=1 --bots=original-units-1
```

## Modern and near future

### Gulf War

**Play as:** any  
**How it is won:** not said  
**File:** `Scenario/GULFWAR/GULFWAR.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/GULFWAR/GULFWAR.SCN" --seed=1 --bots=original-units-1
```

### Mafia

**Play as:** any of the five Mafia families (New York City and NYPD are AI)  
**How it is won:** not stated (objective points; 175 turns)  
**File:** `Scenario/Mafia/mafia.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Mafia/mafia.scn" --seed=1 --bots=original-units-1
```

### Mammoth

**Play as:** any  
**How it is won:** not said  
**File:** `Scenario/MAMMOTH/MAMMOTH.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/MAMMOTH/MAMMOTH.SCN" --seed=1 --bots=original-units-1
```

### Paradise World

**Play as:** any  
**How it is won:** not said  
**File:** `Scenario/PARADISE/PARADISE.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/PARADISE/PARADISE.SCN" --seed=1 --bots=original-units-1
```

### Raging Dragon

**Play as:** China recommended; CIS, India, NATO and maybe Arab League or APEC playable  
**How it is won:** not stated (five-year war; objective points, 60 turns)  
**File:** `Scenario/Raging Dragon/dragon.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Raging Dragon/dragon.scn" --seed=1 --bots=original-units-1
```

### The Alien Invasion

**Play as:** any of the human nations  
**How it is won:** not said  
**File:** `Scenario/ALIEN/ALIEN.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/ALIEN/ALIEN.SCN" --seed=1 --bots=original-units-1
```

### Total War

**Play as:** all but the Neutrals  
**How it is won:** not said  
**File:** `Scenario/WW79/WW79.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/WW79/WW79.SCN" --seed=1 --bots=original-units-1
```

### USA 2010

**Play as:** Normans, French, Germans, English  
**How it is won:** not said  
**File:** `Scenario/USA2010/USA2010.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/USA2010/USA2010.SCN" --seed=1 --bots=original-units-1
```

### X-COM

**Play as:** X-COM  
**How it is won:** not said  
**File:** `Scenario/X-COM/X-COM.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/X-COM/X-COM.SCN" --seed=1 --bots=original-units-1
```

## Long spans of history

### Atlantis

**Play as:** Atlantis, Egypt, Sumeria, Greece  
**How it is won:** not said  
**File:** `Scenario/ATLANTIS/ATLANTIS.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/ATLANTIS/ATLANTIS.SCN" --seed=1 --bots=original-units-1
```

### Atolon

**Play as:** any  
**How it is won:** not said  
**File:** `Scenario/ATOLON/ATOLON.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/ATOLON/ATOLON.SCN" --seed=1 --bots=original-units-1
```

### Battle of the Sexes

**Play as:** any  
**How it is won:** not said  
**File:** `Scenario/BATTLE/BATTLE.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/BATTLE/BATTLE.SCN" --seed=1 --bots=original-units-1
```

### Bears at Play

**Play as:** any  
**How it is won:** not said  
**File:** `Scenario/BEARS/BEARS.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/BEARS/BEARS.SCN" --seed=1 --bots=original-units-1
```

### Hidden

**Play as:** any  
**How it is won:** not said  
**File:** `Scenario/HIDDEN/HIDDEN.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/HIDDEN/HIDDEN.SCN" --seed=1 --bots=original-units-1
```

### Santa is Coming

**Play as:** any  
**How it is won:** not said  
**File:** `Scenario/SANTA/Santa.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/SANTA/Santa.scn" --seed=1 --bots=original-units-1
```

### The New World

**Play as:** all but the Africans  
**How it is won:** not said  
**File:** `Scenario/NEWWORLD/NEWWORLD.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/NEWWORLD/NEWWORLD.SCN" --seed=1 --bots=original-units-1
```

### Zeus

**Play as:** any  
**How it is won:** not said  
**File:** `Scenario/ZEUS/ZEUS.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/ZEUS/ZEUS.SCN" --seed=1 --bots=original-units-1
```

## Fictional

### After the Apocalypse

**Play as:** New Beetles, Kamikazes, Serene Lights  
**How it is won:** not said  
**File:** `Scenario/APOCALYP/apocalyp.scn`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/APOCALYP/apocalyp.scn" --seed=1 --bots=original-units-1
```

### American Kingdoms

**Play as:** any of the seven American kingdoms  
**How it is won:** conquest victory  
**File:** `Scenario/American Kingdoms/Kingdom.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/American Kingdoms/Kingdom.SCN" --seed=1 --bots=original-units-1
```

### Bitterfrost II

**Play as:** any  
**How it is won:** conquest  
**File:** `Scenario/Bitterfrost II/Bitter1.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Bitterfrost II/Bitter1.SCN" --seed=1 --bots=original-units-1
```

### Bitterfrost III - Darkest Aeon

**Play as:** Skeer, Daargan, Stavark, Khaarov  
**How it is won:** conquest  
**File:** `Scenario/Bitterfrost III/DA.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Bitterfrost III/DA.SCN" --seed=1 --bots=original-units-1
```

### Bitterfrost IV - Age Of The Warrior

**Play as:** any  
**How it is won:** conquest  
**File:** `Scenario/Bitterfrost IV/BF4.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Bitterfrost IV/BF4.SCN" --seed=1 --bots=original-units-1
```

### Bitterfrost V - Thunder on the Tundra

**Play as:** any  
**How it is won:** conquest  
**File:** `Scenario/Bitterfrost V/BF5.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Bitterfrost V/BF5.SCN" --seed=1 --bots=original-units-1
```

### Civ-Life!

**Play as:** any  
**How it is won:** not said  
**File:** `Scenario/BIO/BIO.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/BIO/BIO.SCN" --seed=1 --bots=original-units-1
```

### Cruzan Colony

**Play as:** Cruzan Empire or Native Tribes of Archezep (Zerollor)  
**How it is won:** not stated (rescue Archut / lead it to a golden future; objective points, no turn limit)  
**File:** `Scenario/Cruzan Colony/TCC.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Cruzan Colony/TCC.SCN" --seed=1 --bots=original-units-1
```

### Dalek Tyranny

**Play as:** any of the six sides (Daleks, Timelords, Earth Resistance, UNIT, etc.)  
**How it is won:** not stated (objective points over 200 turns)  
**File:** `Scenario/Dalek Tyranny/DALEK.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Dalek Tyranny/DALEK.SCN" --seed=1 --bots=builtin-1
```

### Escape from Sol v1.2

**Play as:** all but the Neanderthals  
**How it is won:** a ship to Alpha Centauri before the nova  
**Note:** does not open here: No civilization has units or cities in this file  
**File:** `Scenario/Escape from Sol/Escape-From-Sol.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Escape from Sol/Escape-From-Sol.SCN" --seed=1 --bots=original-units-1
```

### Extermination

**Play as:** UNIT  
**How it is won:** none; unfinished  
**File:** `Scenario/Extermination/Exterm1.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Extermination/Exterm1.SCN" --seed=1 --bots=original-units-1
```

### Ice Planet

**Play as:** any  
**How it is won:** not said  
**File:** `Scenario/ICEPLNET/ICEPLNET.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/ICEPLNET/ICEPLNET.SCN" --seed=1 --bots=original-units-1
```

### Lost Legions v1.1

**Play as:** Gauls  
**How it is won:** bring the 29 units home; one counts them oneself  
**File:** `Scenario/Lost Legions/Lost Legions.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Lost Legions/Lost Legions.SCN" --seed=1 --bots=original-units-1
```

### Mars Now!

**Play as:** any  
**How it is won:** not said  
**File:** `Scenario/MARS/MARS.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/MARS/MARS.SCN" --seed=1 --bots=original-units-1
```

### Master of Magic

**Play as:** any  
**How it is won:** not said  
**File:** `Scenario/MOMJR/MOM_JR.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/MOMJR/MOM_JR.SCN" --seed=1 --bots=original-units-1
```

### Master of Orion

**Play as:** any  
**How it is won:** not said  
**File:** `Scenario/MOOJR/MOO_JR.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/MOOJR/MOO_JR.SCN" --seed=1 --bots=original-units-1
```

### Midgard (Fantastic Worlds)

**Play as:** any  
**How it is won:** not said  
**File:** `Scenario/MIDGARD/MIDGARD.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/MIDGARD/MIDGARD.SCN" --seed=1 --bots=original-units-1
```

### Midgard (Test of Time)

**Play as:** any  
**How it is won:** the world, the Siege Engine or Bifrost  
**File:** `Midgard/Midgard.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Midgard/Midgard.SCN" --seed=1 --bots=builtin-1
```

### Mordor

**Play as:** any of seven peoples (Gondor, Rohan, Elves, Dwarves, Harad, Orthanc, Mordor)  
**How it is won:** good peoples: take Barad-dur, destroy the Ring at Mount Doom and reach Harmony tech; Mordor: kill Frodo and Sam and reach Harmony tech  
**File:** `Scenario/Mordor/Mordor.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Mordor/Mordor.SCN" --seed=1 --bots=original-units-1
```

### Mordor (Extended Version)

**Play as:** any of seven peoples (Gondor, Rohan, Elves, Dwarves, Harad, Orthanc, Mordor)  
**How it is won:** good peoples: take Barad-dur, destroy the Ring at Mount Doom and reach Harmony tech; Mordor: kill Frodo and Sam and reach Harmony tech  
**File:** `Scenario/Mordor/Extended Version.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Mordor/Extended Version.SCN" --seed=1 --bots=builtin-1
```

### Mordor (German Extended Version)

**Play as:** any of seven peoples (German text)  
**How it is won:** good peoples: take Barad-dur, destroy the Ring and reach Harmony tech; Mordor: kill Frodo and Sam and reach Harmony tech  
**File:** `Scenario/Mordor/Mordor Deutsch/Erweiterte Version.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Mordor/Mordor Deutsch/Erweiterte Version.SCN" --seed=1 --bots=builtin-1
```

### Mordor (German)

**Play as:** any of seven peoples (German text)  
**How it is won:** good peoples: take Barad-dur, destroy the Ring and reach Harmony tech; Mordor: kill Frodo and Sam and reach Harmony tech  
**File:** `Scenario/Mordor/Mordor Deutsch/Mordor.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Mordor/Mordor Deutsch/Mordor.SCN" --seed=1 --bots=original-units-1
```

### Necrociv - The Rise of the Necromancer

**Play as:** Muetar, Immer, Rombune  
**How it is won:** the Vampyres' city in the Abyss, 300 turns  
**File:** `Scenario/Necrociv/necrociv.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Necrociv/necrociv.SCN" --seed=1 --bots=builtin-1
```

### SubWar

**Play as:** any  
**How it is won:** none  
**File:** `Scenario/SubWar/SUBWAR.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/SubWar/SUBWAR.SCN" --seed=1 --bots=original-units-1
```

### The Age of Reptiles

**Play as:** any  
**How it is won:** not said  
**File:** `Scenario/DINOSAUR/DINOSAUR.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/DINOSAUR/DINOSAUR.SCN" --seed=1 --bots=original-units-1
```

### The Horror of Dracula

**Play as:** the English, the Undead  
**How it is won:** the coffins, the castle and the Count  
**File:** `Scenario/Dracula/Dracula.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Dracula/Dracula.SCN" --seed=1 --bots=builtin-1
```

### The Lost Colony

**Play as:** any  
**How it is won:** transcendence and Future Tech 10, or alone in the world  
**File:** `Scenario/Lost Colony/Lost.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Lost Colony/Lost.SCN" --seed=1 --bots=original-units-1
```

### The Time Threat Paradox (Time)

**Play as:** five of seven  
**How it is won:** the Fabians beaten  
**File:** `Scenario/Time Threat Paradox Time/Time.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Time Threat Paradox Time/Time.SCN" --seed=1 --bots=builtin-1
```

### The Time Threat Paradox (Time2)

**Play as:** five of seven  
**How it is won:** the Fabians beaten  
**File:** `Scenario/Time Threat Paradox Time2/Time2.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Time Threat Paradox Time2/Time2.SCN" --seed=1 --bots=builtin-1
```

### Xarthage

**Play as:** all but the Xreex  
**How it is won:** none  
**File:** `Scenario/Xarthage/XARTHAGE.SCN`  

Play (then choose **Open scenario (experimental)** → that file):
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay
```
Watch:
```sh
cd /path/to/totengine && CIVTOT_HOME=/path/to/CIVTOT-lab cargo run --release -p totui --bin totplay -- "--watch=Scenario/Xarthage/XARTHAGE.SCN" --seed=1 --bots=original-units-1
```

## Not here

Listed for the collection but not installed: no file could be had, or the page has only a fix, or it is only an installer that was not run.

- **Battle of Alesia 52 BC** (Ancient Ages): only on the forum, behind its bot check
- **Congo!** (Atomic): no file on the wiki; the page of Great War of Africa has it
- **The Korean War ToTPP** (Atomic): the page has no file
- **Battle of Zarklaw** (Fictional): only fixes on the wiki, the scenario is on the forum
- **Battle of Zarklaw II** (Fictional): only on the forum, behind its bot check
- **War of the Ring v1.11** (Fictional): only on the forum, behind its bot check
- **African Colonies** (Industrial): only on the forum, behind its bot check
- **A Divided Nation - US Civil War** (-): the page has no file (its text is another scenario's)
- **The Age of Reformation** (-): only on the forum, behind its bot check

