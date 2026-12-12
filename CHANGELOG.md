# Changelog

## [1.1.1](https://github.com/OpenEPaperLink/py-atc-ble-oepl/compare/v1.1.0...v1.1.1) (2026-12-12)


### Bug Fixes

* point the project links at the OpenEPaperLink org ([d5a1d5c](https://github.com/OpenEPaperLink/py-atc-ble-oepl/commit/d5a1d5cdc1aa5ad66380f45171f691e437bde65a))

## [1.1.0](https://github.com/OpenDisplay/py-atc-ble-oepl/compare/v1.0.0...v1.1.0) (2026-12-09)


### Features

* read the image CRC and wake reason from extended advertisements ([b87126d](https://github.com/OpenDisplay/py-atc-ble-oepl/commit/b87126d376f09698ac96c5f0c946ffadabbc3fce))


### Bug Fixes

* find tags whose last advertisement lacks the ATC data ([6893d45](https://github.com/OpenDisplay/py-atc-ble-oepl/commit/6893d45240549d0c14bf2db95c5922721b20d7f5))

## [1.0.0](https://github.com/OpenDisplay/py-atc-ble-oepl/compare/v0.9.0...v1.0.0) (2026-11-11)


### ⚠ BREAKING CHANGES

* requires epaper-dithering 7. py_atc_ble_oepl.ColorScheme is now this package's own enum with values 0-3 only, not epaper_dithering.ColorScheme; DitherMode is epaper-dithering 7's string enum.

### Features

* move to epaper-dithering 7 ([b3ab600](https://github.com/OpenDisplay/py-atc-ble-oepl/commit/b3ab6006804816aae69c924253ba8800b72e9fcd))

## [0.9.0](https://github.com/OpenDisplay/py-atc-ble-oepl/compare/v0.8.0...v0.9.0) (2026-10-27)


### Features

* guess who made a tag from its screen type ([109bfa5](https://github.com/OpenDisplay/py-atc-ble-oepl/commit/109bfa5d76f27ba2c8e53e608d4559cafd4a801f))

## [0.8.0](https://github.com/OpenDisplay/py-atc-ble-oepl/compare/v0.7.0...v0.8.0) (2026-10-27)


### Features

* update a tag's ATC firmware over Bluetooth ([6d3f324](https://github.com/OpenDisplay/py-atc-ble-oepl/commit/6d3f324ac841eb27291f4e4aed49555e039b0095))

## [0.7.0](https://github.com/OpenDisplay/py-atc-ble-oepl/compare/v0.6.0...v0.7.0) (2026-10-27)


### Features

* derive a tag's name from its address and check names against it ([2462cce](https://github.com/OpenDisplay/py-atc-ble-oepl/commit/2462ccecbc60b8095dbcbd918f185cc37bbd7434))

## [0.6.0](https://github.com/OpenDisplay/py-atc-ble-oepl/compare/v0.5.2...v0.6.0) (2026-10-26)


### Features

* ship type information with the package ([9bcc095](https://github.com/OpenDisplay/py-atc-ble-oepl/commit/9bcc0956bdb82616499ad309251c28e9bad63e86))


### Bug Fixes

* drop the NUL that tags send at the end of their name ([d437b98](https://github.com/OpenDisplay/py-atc-ble-oepl/commit/d437b98688b8403b7d56b0f4daabc7d37ca3924b))

## [0.5.2](https://github.com/OpenDisplay/py-atc-ble-oepl/compare/v0.5.1...v0.5.2) (2026-08-28)


### Bug Fixes

* rotate images into the orientation ATC panels actually display ([#12](https://github.com/OpenDisplay/py-atc-ble-oepl/issues/12)) ([7185121](https://github.com/OpenDisplay/py-atc-ble-oepl/commit/718512169173d193d61ebce3fdbd1fdae3d449af))

## [0.5.1](https://github.com/OpenDisplay/py-atc-ble-oepl/compare/v0.5.0...v0.5.1) (2026-08-12)


### Bug Fixes

* align epaper-dithering with HA core, expose advertisement parsing ([#10](https://github.com/OpenDisplay/py-atc-ble-oepl/issues/10)) ([98e3635](https://github.com/OpenDisplay/py-atc-ble-oepl/commit/98e3635a39ed13a437c72d8767f913139ebde61b))

## [0.5.0](https://github.com/OpenDisplay/py-atc-ble-oepl/compare/v0.4.0...v0.5.0) (2026-05-05)


### Features

* bump epaper-dithering ([c2e3da6](https://github.com/OpenDisplay/py-atc-ble-oepl/commit/c2e3da6794085413d41155e13d10c391e7841e0d))

## [0.4.0](https://github.com/OpenDisplay/py-atc-ble-oepl/compare/v0.3.0...v0.4.0) (2026-05-04)


### Features

* bump epaper-dithering ([41c1172](https://github.com/OpenDisplay/py-atc-ble-oepl/commit/41c1172a52554f834ca334d8a193b63bbe4e0d97))

## [0.3.0](https://github.com/OpenDisplay/py-atc-ble-oepl/compare/v0.2.1...v0.3.0) (2026-04-14)


### Features

* add led command ([28399eb](https://github.com/OpenDisplay/py-atc-ble-oepl/commit/28399eb80e4be9600920555fbeccca3be1ed2b91))
* **cli:** add more fields to scan command ([06e4dfb](https://github.com/OpenDisplay/py-atc-ble-oepl/commit/06e4dfb924a2e37e8a90806ee85c906781904a6c))
* **cli:** add name to info command ([fda5fcc](https://github.com/OpenDisplay/py-atc-ble-oepl/commit/fda5fccb414b31e5788636786d2dad5ab0d58ea8))
* **cli:** add upload progress ([2fbf372](https://github.com/OpenDisplay/py-atc-ble-oepl/commit/2fbf372c7985664f145f36e6c3317b51076795ae))

## [0.2.1](https://github.com/OpenDisplay/py-atc-ble-oepl/compare/v0.2.0...v0.2.1) (2026-04-13)


### Bug Fixes

* update pyproject.toml ([61e456b](https://github.com/OpenDisplay/py-atc-ble-oepl/commit/61e456bd75a67bfa3c1e18c9b34919b09b707c91))


### Documentation

* add attribution ([fed8346](https://github.com/OpenDisplay/py-atc-ble-oepl/commit/fed83462e446e2a0aaa9bfc290c7329381989bd4))

## [0.2.0](https://github.com/OpenDisplay/py-atc-ble-oepl/compare/v0.1.0...v0.2.0) (2026-04-13)


### Features

* initial cli implementation ([9da6e3e](https://github.com/OpenDisplay/py-atc-ble-oepl/commit/9da6e3ef7b7352ec771def987340539406456448))
* initial working port ([f8980f3](https://github.com/OpenDisplay/py-atc-ble-oepl/commit/f8980f3085fc1c4d70b7594ef4f572491d5fcb18))


### Bug Fixes

* add ACK command response ([28e53fd](https://github.com/OpenDisplay/py-atc-ble-oepl/commit/28e53fd51fc48d050a102405e29097d4825d9d67))
* correct upload rotation ([78cb7ca](https://github.com/OpenDisplay/py-atc-ble-oepl/commit/78cb7ca23f6aa79f713141ad0b4f74f91276bcf1))
* display correct color scheme ([54275b5](https://github.com/OpenDisplay/py-atc-ble-oepl/commit/54275b5adf8243efcc52fa163a4c2663fdc7dd3b))
* remove CMD_INIT ([f739557](https://github.com/OpenDisplay/py-atc-ble-oepl/commit/f739557c588241a168580226549f1b9467cd6d4d))


### Documentation

* update readme ([70e5e5a](https://github.com/OpenDisplay/py-atc-ble-oepl/commit/70e5e5a69f85750d4f220d426999434944b0e90e))
* update readme ([a60c67a](https://github.com/OpenDisplay/py-atc-ble-oepl/commit/a60c67aad30ca994f9d876d7c6a8f3dd72e08ab3))
* update README.md ([c9985c2](https://github.com/OpenDisplay/py-atc-ble-oepl/commit/c9985c2bd2dfb444a6c9dc053dbbd1d09836e800))

## 0.1.0 (2026-04-13)


### Features

* initial cli implementation ([9da6e3e](https://github.com/OpenDisplay/py-atc-ble-oepl/commit/9da6e3ef7b7352ec771def987340539406456448))
* initial working port ([f8980f3](https://github.com/OpenDisplay/py-atc-ble-oepl/commit/f8980f3085fc1c4d70b7594ef4f572491d5fcb18))


### Bug Fixes

* add ACK command response ([28e53fd](https://github.com/OpenDisplay/py-atc-ble-oepl/commit/28e53fd51fc48d050a102405e29097d4825d9d67))
* correct upload rotation ([78cb7ca](https://github.com/OpenDisplay/py-atc-ble-oepl/commit/78cb7ca23f6aa79f713141ad0b4f74f91276bcf1))
* display correct color scheme ([54275b5](https://github.com/OpenDisplay/py-atc-ble-oepl/commit/54275b5adf8243efcc52fa163a4c2663fdc7dd3b))
* remove CMD_INIT ([f739557](https://github.com/OpenDisplay/py-atc-ble-oepl/commit/f739557c588241a168580226549f1b9467cd6d4d))


### Documentation

* update README.md ([c9985c2](https://github.com/OpenDisplay/py-atc-ble-oepl/commit/c9985c2bd2dfb444a6c9dc053dbbd1d09836e800))
