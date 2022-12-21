# Changelog

Every noteable change is logged here.

## v0.7.1 (2022-12-21)

### Chore

* use quick install (1cce30faa446)
* upgrade requirements.txt (7811f74b4e3c)
* upgrade pipeline (40ac727abdb6)

## v0.7.0 (2022-10-01)

### Feature

* extend bad formula detector (037cedbc7eed)

### Fix

* do not fail on empty page with white space only (bceaf37b09fe)

### Chore

* add Jenkinsfile (bb7c7e5a636d)
* upgrade requirements.txt (1c0fcffc8c54)

## v0.6.1

### Fix

* disable more formulas (a832bdcc00b7)

## v0.6.0

### Feature

* skip too few formulas (547d7c3d99f0)

## v0.5.0

### Feature

* add very simple bad formula detector (fbf248358ff3)
* use holy value (2ede15d74f71)
* add quality step to avoid bad parsing result (1f7859c70811)
* skip quotation as possible quote (ad01536cff14)
* skip chapter number pattern (ff8cc5faf754)
* do not treat Arabic character as math chars (be57f8e1dd78)
* do not treat long text as formulas (7a828785bd1c)
* extend invalid formula detector (2d94238b8d5b)
* make parser more strict (71815459de28)
* skip line with too many years (64cc2de4af46)

### Documentation

* adjust modules path (caf0dab72575)
* Happy New Year! (0235d499ddb9)

## v0.4.0

### Feature

* connect vspace to judgement (8084233c0cf2)
* add vertical layout split formula detector (2b26797f84d5)
* add option to change layout resolver (62430c1bede5)
* separate label from formula if possible (130c3fe1fb86)
* add simple label detector (f5d788c948de)
* extend label extractor (3792aeb76751)

### Fix

* improve formulero check (f7dcb1f286e0)
* do not assign label twice (fbc59b50339f)

## v0.3.0

### Feature

* assign labels to math formula (cfd4049beed0)
* collect labels and add formula/label merge structure (e9a803897833)

## v0.2.2

### Feature

* introduce real holy values (3601c7ecf0e2)

### Fix

* remove magic parameter (77221336bc62)

## v0.2.1

### Feature

* skip table line as valid formula (bc6cb6cc445c)

## v0.2.0

### Feature

* add renaming to avoid breaking rawmaker interface (6c8fd2c788d1)
* add oneline to decider step (c883e3d40075)
* add oneline formula step (2ca4814495ff)
* add oneline config (fbc12e033092)
* add option to change layout config (b81b02a39348)
* add decide step to select best formulas (79b256b37c0a)

## v0.1.0

### Feature

* move code from rawmaker (283539331e81)
* add basic cli infrastructure (eccc8a30b4fe)

## v0.0.0 Initial release
