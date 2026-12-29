# 🔄 Changelog



## v2.0.2 (2026-12-29)

### Bug fixes

* fix: the stack_limit and the retry_limit of a servo default to 1

They defaulted to 0, so a servo without a stack_limit moved nothing to custom containers. ([`fa00453`](https://github.com/edayot/ItemIO/commit/fa004533c5a66bccb8f8ec038375c28cc12f36ad))

### Documentation

* docs: migrate to Zensical, with a preview for each pull request (#36)

The documentation is built with Zensical on each pull request, with a temporary preview, and its pages are rewritten. ([`fa00453`](https://github.com/edayot/ItemIO/commit/fa004533c5a66bccb8f8ec038375c28cc12f36ad))


## v2.0.1 (2026-12-28)

### Documentation

* docs: new icon and restore the known limitations page

Use the new icon for pack.png and the documentation favicon (pack.svg replaces pack.ico). Document again that the hoppers around a custom container don't pick up the items on top of them. ([`53cd6a1`](https://github.com/edayot/ItemIO/commit/53cd6a13a9482578eb9eb7b47addff75e5998266))


## v2.0.0 (2026-12-27)

### Features

* feat!: v2 (#35)

Most operations are 2 to 50 times faster than in 1.8.1. Supports Minecraft 26.3, 26.4 and 26.4.1.

BREAKING CHANGE: see the migration guide, https://edayot.github.io/ItemIO/migration/v2.html. The config is read from data.itemio (with a fallback on the previous locations), ioconfig_from_storage is removed, the auto handled containers use the new offer API, and the yellow shulker box loot table is no longer overridden. ([`fd0282b`](https://github.com/edayot/ItemIO/commit/fd0282bdf123cc99b856796a56fdc46a7fa5f6ac))

### Unknown

* pin 3.14 for now ([`eaa3520`](https://github.com/edayot/ItemIO/commit/eaa3520445258e310e44d2b3b55d6d515c848d32))

* remove useless things ([`5b0210a`](https://github.com/edayot/ItemIO/commit/5b0210afbf61aa50b574729c2630ac4eb2115e33))


## v1.8.1 (2026-10-02)

### Bug fixes

* fix: disable printing ([`d161371`](https://github.com/edayot/ItemIO/commit/d161371a9fe7b21891b1cb32ccf62eeb44503b98))

* fix: jukebox inputing ([`5398c5f`](https://github.com/edayot/ItemIO/commit/5398c5fef682424f476d9326640d43bc41c22783))

### Unknown

* update release thingy ([`53cb4d5`](https://github.com/edayot/ItemIO/commit/53cb4d5b2b6ee404c2d4a4174d9d5e7fdcd897be))


## v1.8.0 (2026-10-02)

### Chores

* chore: managing deps ([`a2c0e4c`](https://github.com/edayot/ItemIO/commit/a2c0e4ca5f15a177cd972449010e6899e72c2194))

### Documentation

* docs: coverage ([`a9e23ea`](https://github.com/edayot/ItemIO/commit/a9e23ea6856feb2c4a346c8aa47dbf12831575a4))

### Features

* feat: update to 26.3 ([`1dbb18c`](https://github.com/edayot/ItemIO/commit/1dbb18c6530d13a3d0b81518ef38d29096fa411f))

* feat: more coverage ([`3f6dbfa`](https://github.com/edayot/ItemIO/commit/3f6dbfaf3451c4855cdacafcfce383fb3ec89b27))

### Refactoring

* refactor: test suite ([`efcea00`](https://github.com/edayot/ItemIO/commit/efcea00b374585fc188cd2523ee1350c34af92fb))

### Unknown

* brewing test ([`4304a4a`](https://github.com/edayot/ItemIO/commit/4304a4a179742ee1e5b31416ba4a1eca1f30ce03))

* reverse chest ([`de82441`](https://github.com/edayot/ItemIO/commit/de82441387bbf0eca67ab7c22f49aae17cfedc3a))

* Update artifact.yml ([`7900b7c`](https://github.com/edayot/ItemIO/commit/7900b7c41fa4eb0365cb16af5ed8327a01a2a610))

* Update artifact.yml ([`34190fc`](https://github.com/edayot/ItemIO/commit/34190fcb0e17a11baed1ceed9e0f4a5b4c037dca))

* Update artifact.yml to run on prs ([`9ab352d`](https://github.com/edayot/ItemIO/commit/9ab352d47ffab9d86197c1f3ed3d48243e75c6d9))

* add test coverage upload ([`e09520b`](https://github.com/edayot/ItemIO/commit/e09520ba7df646d9b9a67bfeb9dadd1b73761ef2))

* coverage ([`8833c7f`](https://github.com/edayot/ItemIO/commit/8833c7f0dfe62af471d60715b75fc2884977ef18))

* delete useless file ([`59efb9b`](https://github.com/edayot/ItemIO/commit/59efb9bdf005408870e5089b67d789c81685314e))

* woosh ([`351ea95`](https://github.com/edayot/ItemIO/commit/351ea954af3457ed36ffc7b6e4fdfc53ed9f0b39))

* fix structure ([`849ea5f`](https://github.com/edayot/ItemIO/commit/849ea5fad399014980144397980b2bbb278d06df))

* wwooos ([`e2e80da`](https://github.com/edayot/ItemIO/commit/e2e80dac39563e85b42505fb385ac84163921292))

* woosh ([`27f5ea9`](https://github.com/edayot/ItemIO/commit/27f5ea9b8ab4463b06fcb7712823451ba2aeffb5))

* woosh run tests ([`92d645f`](https://github.com/edayot/ItemIO/commit/92d645f53dd5b0a52f8287a90e9644b2de2b9aaf))

* migration to uv ([`ad04cb2`](https://github.com/edayot/ItemIO/commit/ad04cb218cbcee34e26d5434ea82b7016ab0ac38))


## v1.7.1 (2026-06-06)

### Bug fixes

* fix: Fixed extract top hopper shenanigan and optimized cooldown checks (#33) ([`0db0c87`](https://github.com/edayot/ItemIO/commit/0db0c877cd8c0901c8c5aece46e50e79a9df5dbe))

* fix: Fixed extract top checking static TransferCooldown ([`0db0c87`](https://github.com/edayot/ItemIO/commit/0db0c877cd8c0901c8c5aece46e50e79a9df5dbe))

### Performance improvements

* perf: Optimized cooldown checks ([`0db0c87`](https://github.com/edayot/ItemIO/commit/0db0c877cd8c0901c8c5aece46e50e79a9df5dbe))


## v1.7.0 (2026-03-28)

### Unknown

* update to 26.1 ([`88e75d5`](https://github.com/edayot/ItemIO/commit/88e75d5fb7419e875508fc8d582478590bac3550))

* remove knwon limitation (fixed) ([`f21c9d4`](https://github.com/edayot/ItemIO/commit/f21c9d440347b89500054e7e356f8e9c38cf433a))


## v1.6.1 (2026-01-17)

### Bug fixes

* fix: only disable extraction ([`b257377`](https://github.com/edayot/ItemIO/commit/b2573772a5033f03f0ea530cbf408f3e83977e37))


## v1.6.0 (2026-01-17)


## v1.5.4 (2026-01-17)

### Bug fixes

* fix: check transfer cooldown when the hopper function ([`448023c`](https://github.com/edayot/ItemIO/commit/448023c5ef4cef3e4890cd67dcd25367b54c4b27))

* fix: TransferCooldown is increase only if the transfer was succesfull ([`1d3b064`](https://github.com/edayot/ItemIO/commit/1d3b06495df5ba495118c7416a9e946549d051fd))

### Chores

* chore: using pushed sha ([`b26e6b6`](https://github.com/edayot/ItemIO/commit/b26e6b681e160162748d61ce5b8ece2db282dbc7))

### Features

* feat: implement shelves input/output function #32 ([`2075ab0`](https://github.com/edayot/ItemIO/commit/2075ab0d6e32e2961f476a9f1527c0ead84c0912))


## v1.5.3 (2026-01-01)

### Chores

* chore: update version ([`bbea037`](https://github.com/edayot/ItemIO/commit/bbea037c03c7ba3024b67d233c620cdf9f5855e1))


## v1.5.2 (2026-01-01)

### Bug fixes

* fix: dumb issue with item display ([`c671b42`](https://github.com/edayot/ItemIO/commit/c671b42ab18f4edc13d95fbeff381738963483d4))

### Chores

* chore: release splitted in different jobs ([`a2a21f0`](https://github.com/edayot/ItemIO/commit/a2a21f0856e6831bdb7b4770dbf8bc85139391a9))

* chore: split ([`f2ca1a7`](https://github.com/edayot/ItemIO/commit/f2ca1a79ca40ef6e86d1d4cfd6aca1925f149df6))

* chore: run tests ? ([`fd77af3`](https://github.com/edayot/ItemIO/commit/fd77af3fed2deb0117e3980a2e598d503d008164))

### Features

* feat: copper chest support #31 ([`7d412f9`](https://github.com/edayot/ItemIO/commit/7d412f94dc6fe5c7e01a555c3111412eb4319e29))

### Unknown

* delete useless component ([`db6aba8`](https://github.com/edayot/ItemIO/commit/db6aba89f0126c21b2e79723f61c845737d650dd))

* forcing itemio project_id (since it don't want to resolver properly ([`1aa2da0`](https://github.com/edayot/ItemIO/commit/1aa2da00d05ecc1a1d9cd09c486fd8d28d1e7281))


## v1.5.1 (2025-12-28)

### Bug fixes

* fix: using project_version ([`3b99d76`](https://github.com/edayot/ItemIO/commit/3b99d76d34ecebda139e717cc4b2bcdca97a9111))


## v1.5.0 (2025-12-14)

### Bug fixes

* fix: rollback yellow shulker box thing ([`a81a78d`](https://github.com/edayot/ItemIO/commit/a81a78d6211d882eaecc539fb77f43efe702def4))

* fix: disable servo works at all steps ([`df4a940`](https://github.com/edayot/ItemIO/commit/df4a94026a1f63f8ac7c55065015b432c9e30237))

### Chores

* chore: update to 1.21.11 ([`88217ac`](https://github.com/edayot/ItemIO/commit/88217ac87dd1d83bc13bc12213091b985f1aeca1))

### Documentation

* docs: add SimplEnergy featured datapack ([`dbb388a`](https://github.com/edayot/ItemIO/commit/dbb388add9bf1edfd54b3c354dad0bc68b671aa3))

### Features

* feat: add configuration ([`a938483`](https://github.com/edayot/ItemIO/commit/a938483aef4b333d25bc9352aa3ecbc771880c69))

* feat: opti ([`5c6d3e4`](https://github.com/edayot/ItemIO/commit/5c6d3e4e448b10dce0bf8734549bbb307f672475))

* feat: maximum allowed networks in a tick (default: 2) ([`0df0377`](https://github.com/edayot/ItemIO/commit/0df03777a6e1981987d859df6661c6fe8fd0e881))

* feat: update to latest snapshot ([`c66fb2d`](https://github.com/edayot/ItemIO/commit/c66fb2d2046ba1f62c3ed9496c552ef1d65b65f2))

### Performance improvements

* perf: armor_stand -> item_display ([`d8ee525`](https://github.com/edayot/ItemIO/commit/d8ee525a6c4a624836e1fa91bbb9a03fc793a4c6))

### Unknown

* 3.11 -> 3.14 ([`3ce4fe1`](https://github.com/edayot/ItemIO/commit/3ce4fe195e4ccd309a87f182a48000056a577e57))

* beta beet ([`ede819e`](https://github.com/edayot/ItemIO/commit/ede819e8df03d8aabd4ef405b1ae339820298309))

* update to latest version ([`9091e21`](https://github.com/edayot/ItemIO/commit/9091e210f30d2509e3ebf6f457affc16134c6d6a))

* avoid brute deleting of items in armor_stand ([`216afba`](https://github.com/edayot/ItemIO/commit/216afbac5f1e17894205b98699bddb1fccbb52df))

* disable tests ([`72ce38f`](https://github.com/edayot/ItemIO/commit/72ce38fa872a11d3b8b8db26726f9869ddcd60a4))

* rollback ([`c89813e`](https://github.com/edayot/ItemIO/commit/c89813e75652a4e2378afe8916d5c68186177618))


## v1.4.1 (2025-06-17)

### Bug fixes

* fix: update deps and minecraft version ([`e5e0bc7`](https://github.com/edayot/ItemIO/commit/e5e0bc7620e8d8241add2acf8e90a4fc5979b241))


## v1.4.0 (2025-04-12)

### Chores

* chore: update test suite ([`2bbe89d`](https://github.com/edayot/ItemIO/commit/2bbe89d0f5f461a3fb7f80849f03c6371c27ea41))

* chore: update to 1.21.5 ([`a42e5a2`](https://github.com/edayot/ItemIO/commit/a42e5a287ee085d667bac5ec09869642c9e93a36))

### Features

* feat: start update to 1.21.5 ([`c7808fe`](https://github.com/edayot/ItemIO/commit/c7808feec4ec730113b5218cf44ce127d8ed3e69))


## v1.3.3 (2024-12-07)

### Chores

* chore: bump version ([`98db7a1`](https://github.com/edayot/ItemIO/commit/98db7a1589d3cf0a5d0cebd9961b7f141fdb3528))

### Features

* feat: #28 Add versionning to all entities ([`9a04681`](https://github.com/edayot/ItemIO/commit/9a046814d650647502a70242cfddfaeb501ffd67))


## v1.3.2 (2024-11-27)

### Bug fixes

* fix: multiple pack_format support + change minify function ([`60f3131`](https://github.com/edayot/ItemIO/commit/60f313156a3366bdf1877bf0080db616be41e9f4))

* fix: hopper protection not working at every reload ([`d897016`](https://github.com/edayot/ItemIO/commit/d897016ac3ecc8ca9a31e6e800455bbaf60d13f2))


## v1.3.1 (2024-11-01)

### Bug fixes

* fix: some test issue (normally less random) ([`f532fd6`](https://github.com/edayot/ItemIO/commit/f532fd6533c14bcc69ed6f45ec06ed4fd5181bfe))

### Chores

* chore: update version list ([`94c79e0`](https://github.com/edayot/ItemIO/commit/94c79e0a462573ce38b2c8968f4d4a2ba71ea2a5))

* chore: update ([`4af6b6e`](https://github.com/edayot/ItemIO/commit/4af6b6e46a7085a13d5add9cfeaf205cb1733ad5))

* chore: fabric loader ([`3001261`](https://github.com/edayot/ItemIO/commit/3001261eba5d6c903b2d7fda82b8b8262dd116ef))

* chore: update test deps ([`a4923ed`](https://github.com/edayot/ItemIO/commit/a4923ed8849ae0b6c387ef81fd6ae303da92012b))

### Documentation

* docs: more readable ([`3f3fd59`](https://github.com/edayot/ItemIO/commit/3f3fd5998599eec77c9a5eae973d188f6281ce84))


## v1.3.0 (2024-08-11)

### Bug fixes

* fix: storage path ([`c290f9f`](https://github.com/edayot/ItemIO/commit/c290f9f9988be2665ae9a05ed43305f6ca959b6b))

* fix: only override if needed ([`4c234fd`](https://github.com/edayot/ItemIO/commit/4c234fdbc459beca053151a232d2b7c88815c608))

* fix: storage storage ([`719d78b`](https://github.com/edayot/ItemIO/commit/719d78b71cdc71f4a7af5629cba219c13c3f12b4))

* fix: random fail in CI ([`dd227f4`](https://github.com/edayot/ItemIO/commit/dd227f4f14d09af8a3664a7d9858f4c0e1987734))

* fix: restricting to music disc ([`0c185f2`](https://github.com/edayot/ItemIO/commit/0c185f2d3aa2564551f2cbb6e42c330444727523))

### Chores

* chore: doc update trigger ([`eb50a60`](https://github.com/edayot/ItemIO/commit/eb50a608ce53b2764404e465c6aca6b06fa3b9e9))

* chore: update beet version ([`3257c20`](https://github.com/edayot/ItemIO/commit/3257c203f5d4a8d2788c6d063cd81c08480cbc9c))

### Features

* feat: optional config to limit the stack ([`d31e6e1`](https://github.com/edayot/ItemIO/commit/d31e6e16dc7ee395f8d72bc58846b59cc70ab3e8))

* feat: unique item outputing ([`4f4ee87`](https://github.com/edayot/ItemIO/commit/4f4ee87aa8fa8b87b504733ee0615de9eb0f3961))

* feat: single item input + jukebox song ([`2c2efac`](https://github.com/edayot/ItemIO/commit/2c2efac851da6862c0022967a9204486a171aa1d))


## v1.2.6 (2024-07-23)

### Bug fixes

* fix: shulker boxes shoudn't go in shulker boxes #27 ([`ccfbc3b`](https://github.com/edayot/ItemIO/commit/ccfbc3bf5f354963eee49affb59fe43537786cb9))


## v1.2.5 (2024-07-15)

### Bug fixes

* fix: double speed crafter ([`de87d19`](https://github.com/edayot/ItemIO/commit/de87d19235a6fedf91f5a4ab03baddfa04b209bb))


## v1.2.4 (2024-07-15)

### Bug fixes

* fix: wrong handeling of items for crafter input ([`33d3881`](https://github.com/edayot/ItemIO/commit/33d38810eb2077e3e0c2e0fbf650edab43647f3c))

### Features

* feat: add a test for crafter ([`3db02cd`](https://github.com/edayot/ItemIO/commit/3db02cda751736f4812df27b886a8207efbeb44e))

* feat: network test ([`9c03160`](https://github.com/edayot/ItemIO/commit/9c031608f7d1af1ac9b1384cbc08a9552baa3512))

* feat: add new test ([`f9a0e03`](https://github.com/edayot/ItemIO/commit/f9a0e03245ae4f821e438f3c74179e5e0d694b17))


## v1.2.3 (2024-07-14)

### Bug fixes

* fix: chiseled_bookshelf does not stack items ([`990c94e`](https://github.com/edayot/ItemIO/commit/990c94e996449d174397952a93226a6365216d22))

* fix: useless say ([`cc7947a`](https://github.com/edayot/ItemIO/commit/cc7947afcfab16b3e17f46afa3a8b33911cf7ee7))

* fix: wrong score usage ([`d4c6d11`](https://github.com/edayot/ItemIO/commit/d4c6d114d1a6a41a3fd23e1221a736850165e15d))


## v1.2.2 (2024-07-14)

### Bug fixes

* fix: check the number of entities if there is to check it ([`b8b2687`](https://github.com/edayot/ItemIO/commit/b8b26874beec16e47c0e63ac602c27c93d74f445))

* fix: using cached thing in servo working ([`4741010`](https://github.com/edayot/ItemIO/commit/47410107287e86769b6a91c32a31206707ff3ae6))

* fix: useless @s ([`c2b3479`](https://github.com/edayot/ItemIO/commit/c2b3479e6a2fd343b368597ea64cdd37a45120de))


## v1.2.1 (2024-07-14)

### Bug fixes

* fix: logging message ([`ea9c06c`](https://github.com/edayot/ItemIO/commit/ea9c06c9b9fd2b9f81ddc6e968b620c452d052d3))

* fix: tag predicate on minecraft tags filter ([`5ec5a47`](https://github.com/edayot/ItemIO/commit/5ec5a473fb48f5f119a5c5cfa9a8a5dfaead4e40))

* fix: not restricting servo to item frame ([`d5d9d3e`](https://github.com/edayot/ItemIO/commit/d5d9d3e6814fcf9ca1944069cffbe7e65496f5a9))

* fix: release name ([`b078a28`](https://github.com/edayot/ItemIO/commit/b078a28e6a5eee52ec652d0718676912fe4c4b1e))

### Unknown

* feat:: wip typing system ([`fa5b2f9`](https://github.com/edayot/ItemIO/commit/fa5b2f97ba100ff718b357f467c1839ab7a4f1f4))


## v1.2.0 (2024-07-11)

### Bug fixes

* fix: more at @s ([`43f604d`](https://github.com/edayot/ItemIO/commit/43f604d7df59780ed5f6a74dee43b55f15c19623))

* fix: centralized cable model calculation ([`ff6a9de`](https://github.com/edayot/ItemIO/commit/ff6a9de7dafb55e31b902ed8bc2ec6ac5649b722))

### Features

* feat: cables now connect to servos #26 ([`559fe31`](https://github.com/edayot/ItemIO/commit/559fe31552a04123ff1afcd805e8ad27a21f19bd))


## v1.1.1 (2024-07-04)

### Bug fixes

* fix: performance ([`84437a8`](https://github.com/edayot/ItemIO/commit/84437a8a42512f17230428876c32657d63f60a6a))

### Chores

* chore: delete find replace ([`9daf57f`](https://github.com/edayot/ItemIO/commit/9daf57f2af448670f505e6407e9d280fd7f809ac))

* chore: github actions releases ([`66eb7e5`](https://github.com/edayot/ItemIO/commit/66eb7e505c9aa658b7ceff8245652fb2675546dd))


## v1.1.0 (2024-06-20)

### Chores

* chore: update deps, monkey patch 1.21 ([`2574600`](https://github.com/edayot/ItemIO/commit/2574600c1a36e5d4be17fd6e4871f6bbe04c3dee))

### Continuous integration

* ci: update minecraft version ([`56f1155`](https://github.com/edayot/ItemIO/commit/56f1155040cd74ad77542052789d552794c334fe))


## v1.0.1 (2024-06-12)

### Bug fixes

* fix: itemio.minecart_disable goes to -infinity ([`38d7738`](https://github.com/edayot/ItemIO/commit/38d77380e01683afebc02adaef13e03c409f6e68))


## v1.0.0 (2024-05-08)


## v0.14.2 (2024-05-08)

### Bug fixes

* fix: delete useless raw ([`75ac7da`](https://github.com/edayot/ItemIO/commit/75ac7daa4fed2227ba929e194401181cb89b525f))

### Chores

* chore: update deps ([`476c8a2`](https://github.com/edayot/ItemIO/commit/476c8a2c2bf3f17de3d08824e2656c5bf5500a03))

* chore: update deps ([`5ef3631`](https://github.com/edayot/ItemIO/commit/5ef3631f6d27605ef1e02239814e552a4639db36))


## v0.14.1 (2024-04-24)


## v0.14.0 (2024-04-24)

### Bug fixes

* fix: 1.20.5 item tags have / in them ([`321acb9`](https://github.com/edayot/ItemIO/commit/321acb90ecb6a58d5cdfae23644eea31858f5178))

* fix: compute the stck_size before ([`2094a96`](https://github.com/edayot/ItemIO/commit/2094a96fa0c35a94e2143eab902f34c38f459cab))

* fix: last Count in repo ([`40f13dd`](https://github.com/edayot/ItemIO/commit/40f13dd77012dc5c0c7015bdb227159de81c3635))

* fix: getting the last item_tags list ([`9dfbf5f`](https://github.com/edayot/ItemIO/commit/9dfbf5f068aedc0e700cf9340cead9adc5830b8c))

* fix: default value & "true" -> true ([`a337bb7`](https://github.com/edayot/ItemIO/commit/a337bb7bdca61f10cd199a9acea7f9889b0d1186))

* fix: using components ([`9071980`](https://github.com/edayot/ItemIO/commit/9071980e043ccf237b935479a53e2da00146a18d))

* fix: getting the stack size by hardcoded one ([`bae46d3`](https://github.com/edayot/ItemIO/commit/bae46d3f1d315610fea6ce52062affe6ad151db6))

### Chores

* chore: update 1.20.5 & v1.0.0 incomming ([`89afcaf`](https://github.com/edayot/ItemIO/commit/89afcafff5817dc3c9d9d3841c16819db8d9cf76))

* chore: deployement create a tag ([`e731f4a`](https://github.com/edayot/ItemIO/commit/e731f4abd8a3183cd6e711545641391c8f74819b))

* chore: fix java version ([`7883c12`](https://github.com/edayot/ItemIO/commit/7883c12c1ddfccbed8e665f6a3aa0ae4c60e4268))

* chore: try ([`d9c27b0`](https://github.com/edayot/ItemIO/commit/d9c27b03e518f12bdda4a244a39db0753c992f8c))

* chore: update test server version ([`b700754`](https://github.com/edayot/ItemIO/commit/b70075493371ec4c330035cacc31e6b283eb51a1))

* chore: update yellow_shulker_box to a better spec ([`e12b7fa`](https://github.com/edayot/ItemIO/commit/e12b7fad71393da77f2c244342a08b7c34f8fad9))

* chore: try ([`3ef8ed5`](https://github.com/edayot/ItemIO/commit/3ef8ed53d350042ab93f4857535db5a974096688))

* chore: fixing url generation ([`d8a4da6`](https://github.com/edayot/ItemIO/commit/d8a4da6a6422ae05c46190dbb40ac221b51ca222))

* chore: reqest module needed ([`2f9f337`](https://github.com/edayot/ItemIO/commit/2f9f3371a13744c13553093192190e111b61558f))

* chore: python script to download server ([`7a8c3c2`](https://github.com/edayot/ItemIO/commit/7a8c3c221ed95d02b2f2b347a21b61f3604d6163))

* chore: fix test ([`0ab7c77`](https://github.com/edayot/ItemIO/commit/0ab7c7716fc94f58c2973cb9d86f1c7c74107a58))

### Code style

* style: minecraft tags generation are now in a separated function ([`3d94d14`](https://github.com/edayot/ItemIO/commit/3d94d14a51025aacca6737974eba76955f59a6f4))

### Documentation

* docs: top/bottom instead of up/down ([`99fb776`](https://github.com/edayot/ItemIO/commit/99fb77660362707370f88970f67438f2c6908f43))

* docs: change to inline item modifier ([`1d1124c`](https://github.com/edayot/ItemIO/commit/1d1124ca7cc2ba8b48a9cad74406455559a0e9ac))

* docs: updating ioconfig_from_storage & rewriting / formatting ([`2bbf84b`](https://github.com/edayot/ItemIO/commit/2bbf84bf10e37a5ccc702bdcd526413347bb4562))

### Features

* feat: breaking change ioconfig_from_storage is now in it's own custom_data tag ([`ca77a0d`](https://github.com/edayot/ItemIO/commit/ca77a0d316fb07048963a299dcc7287ba6b4885b))

* feat: Full crafter support #20 ([`c1f9cee`](https://github.com/edayot/ItemIO/commit/c1f9cee7716a59940101974052bb99fe188873d3))

* feat: wip crafter input rework ([`cecfb92`](https://github.com/edayot/ItemIO/commit/cecfb92d3f6a1d6cf69dae74d4ad8aa99ff9746a))

* feat: add item_predicate filter ([`a0dbc5c`](https://github.com/edayot/ItemIO/commit/a0dbc5cbbc894c4f9495b140c6677846de85d404))

* feat: delete useless things ([`3a2388d`](https://github.com/edayot/ItemIO/commit/3a2388db1fce57ada4b358e80234f9c06151e868))

* feat: I/O protection on the number of entities #17 ([`188dd6c`](https://github.com/edayot/ItemIO/commit/188dd6c63dcea9696ed5119fbb3138ad593ffb1c))

### Unknown

* run artifact on 1.20.5 ([`4e1f837`](https://github.com/edayot/ItemIO/commit/4e1f8379f410c0b42c5188de10a01743e50285da))

* chore update deps ([`af5ac44`](https://github.com/edayot/ItemIO/commit/af5ac446a8d16f4c8ecf405cce82204ea3a55524))

* cfdojsfgi ([`91129ac`](https://github.com/edayot/ItemIO/commit/91129ac5c94f3bc952e02d4f039b8e5ca2fb5dd1))


## v0.13.2 (2024-03-22)

### Bug fixes

* fix: Dup glitch when inputing more than 64 items in a container ([`97505d9`](https://github.com/edayot/ItemIO/commit/97505d9b431ca91ad4fb0d04822d5618d4d472c3))

* fix: some duplication glitch, moving to the new yellow_shulker_box ([`899a012`](https://github.com/edayot/ItemIO/commit/899a01246055364f83b4ef5a704fa042ccaa1de2))

* fix: changing count ([`7445048`](https://github.com/edayot/ItemIO/commit/744504870d472bf8d297f938106983b7553b7430))

* fix: change custom_data path #22 ([`e7914e3`](https://github.com/edayot/ItemIO/commit/e7914e3199b7a1f0fe60fa57720ed73be828b816))

### Chores

* chore(deps): bump cryptography from 41.0.7 to 42.0.4

Bumps [cryptography](https://github.com/pyca/cryptography) from 41.0.7 to 42.0.4.
- [Changelog](https://github.com/pyca/cryptography/blob/main/CHANGELOG.rst)
- [Commits](https://github.com/pyca/cryptography/compare/41.0.7...42.0.4)

---
updated-dependencies:
- dependency-name: cryptography
  dependency-type: direct:production
...

Signed-off-by: dependabot[bot] <support@github.com> ([`19ff00b`](https://github.com/edayot/ItemIO/commit/19ff00b5e902aa7996f61151eb5167b4f9c6aa2a))

* chore: fix b is required ([`916b5fe`](https://github.com/edayot/ItemIO/commit/916b5fed1d2f6811382ae7dc652ba51c3b4781a4))

* chore: no more env variables hardcoded ([`43bb7e3`](https://github.com/edayot/ItemIO/commit/43bb7e38247577dc50cf8c90c783e0a62faef1cf))

### Documentation

* docs: moving files ([`f0675e2`](https://github.com/edayot/ItemIO/commit/f0675e2195a2bb23b7c374564a125a7d2edb1fe1))

* docs: videos to readme ([`f5531da`](https://github.com/edayot/ItemIO/commit/f5531dafc78df8e441104e8ee598815efc30ab6d))

* docs: add 3_2 banner ([`3ed2a77`](https://github.com/edayot/ItemIO/commit/3ed2a77cedeb7172f6e1ca66ab8ac94b68612511))

* docs: add 4_3 banner ([`a319f22`](https://github.com/edayot/ItemIO/commit/a319f22740489fb58bc348307a1c3cc68ece3e07))

* docs: add known limitation page #19 ([`b58d3a1`](https://github.com/edayot/ItemIO/commit/b58d3a15a566faf0c6910121767c995fee8c7f3f))

* docs: Update README.md ([`8ff9414`](https://github.com/edayot/ItemIO/commit/8ff9414f2c90a64ac79236df40edbcb3c574d31d))

### Features

* feat: update merge filter ([`2e0f592`](https://github.com/edayot/ItemIO/commit/2e0f592ef33144420b04931e39267b4bfa2e342f))

* feat: get rid of itemio:impl/stackXX ([`c3bdec7`](https://github.com/edayot/ItemIO/commit/c3bdec7bf0e9acc167244702e492b08da6ad2fa8))

* feat: adding vids to the doc ([`7717036`](https://github.com/edayot/ItemIO/commit/77170362bf3d2c177ffc8d7d7436fbc8800d5597))

### Unknown

* delete ([`5bfa493`](https://github.com/edayot/ItemIO/commit/5bfa49320369979f341a4e0d8674f32ef6711a52))

* Update readme ([`6260972`](https://github.com/edayot/ItemIO/commit/62609726b219b3017b016de305f34464a71dfd7e))


## v0.13.1 (2024-02-13)

### Bug fixes

* fix: offset wasn't working fine ([`e5d8f47`](https://github.com/edayot/ItemIO/commit/e5d8f4763f9a8005218b8dbfe414cd90393b2efb))


## v0.13.0 (2024-02-13)

### Bug fixes

* fix: default value for nbt_items ([`e157d60`](https://github.com/edayot/ItemIO/commit/e157d606e75343c80fb0db089bf003aba83b268f))

* fix: set #nbt_items to 0 before vanilla input ([`34c5e4f`](https://github.com/edayot/ItemIO/commit/34c5e4ff4167e1c88f3aba4c040363de66d097c1))

* fix: add nbt_items_path to all config ([`77829e2`](https://github.com/edayot/ItemIO/commit/77829e276c5a79997d82465596bd13e8ba09ff55))

* fix: it's 2024 ([`7c34325`](https://github.com/edayot/ItemIO/commit/7c34325acbce392f27039f0051758c6579ef75ad))

### Chores

* chore: make a pack.mcmeta ([`3550a2a`](https://github.com/edayot/ItemIO/commit/3550a2a9769bce3648329fe6124cb9484ca9b272))

* chore: update test server ([`45310d3`](https://github.com/edayot/ItemIO/commit/45310d32fc26f990e8c26fdd51b48dd7863fea97))

### Documentation

* docs: update on passenger clarification ([`1e59ec2`](https://github.com/edayot/ItemIO/commit/1e59ec24c50b23a4e88bc47f577cc64ff4629dc7))

* docs: chest_minecart example ([`bd302ee`](https://github.com/edayot/ItemIO/commit/bd302ee55c831ab84a44b3fb8b91969c1e22c9a7))

### Features

* feat: adding a tag to control the hopper protection ([`e940807`](https://github.com/edayot/ItemIO/commit/e94080767e082e49d870ba9ba894c7556ff2b4b8))

* feat: passengerS & input working ([`bc49b8d`](https://github.com/edayot/ItemIO/commit/bc49b8d9db6d533c4d48abbafdd843b5456a4c7e))

* feat: output working for containers entities #16 ([`a498e1c`](https://github.com/edayot/ItemIO/commit/a498e1c30afbc7d71d39df14d292eaf1b2934ae8))

### Unknown

* cc ([`7538e50`](https://github.com/edayot/ItemIO/commit/7538e509fee1ffdbcd8c16b56c28a568b4023c51))

* reverse order ([`72c2ca7`](https://github.com/edayot/ItemIO/commit/72c2ca7cb0ba5c051e31e29c1672dae1022e8ffc))

* ubyfgvfd ([`82e9426`](https://github.com/edayot/ItemIO/commit/82e9426e7f9c3e2d51b70a116e2030db2f7d0e9a))

* true ([`09e5f12`](https://github.com/edayot/ItemIO/commit/09e5f1280cbbbb084fe409a18c8d65e8e23b7f81))

* exit 0 ([`eb604d5`](https://github.com/edayot/ItemIO/commit/eb604d59bcdd3c86a002f4593ba95b6fb0100ef5))

* preserve status ([`4e0f4ee`](https://github.com/edayot/ItemIO/commit/4e0f4ee8703ac21ed88a3cb84d289f08d3a406f4))

* try try ([`e421ced`](https://github.com/edayot/ItemIO/commit/e421cedcb8a960c0de5e29cb41e8e617a24fcedb))

* fake datapack ([`6870a93`](https://github.com/edayot/ItemIO/commit/6870a937ec644a926782fc1ca5e2cf4d80366457))

* more time ([`014bca4`](https://github.com/edayot/ItemIO/commit/014bca43f5f872c835c4b1636fac81761ce4bfde))

* eula ([`89f1b0c`](https://github.com/edayot/ItemIO/commit/89f1b0cc59119143dbbce7823e1b97fdf6c74567))

* try direct stop ([`3335646`](https://github.com/edayot/ItemIO/commit/3335646db06d9a90bd3a057f36c36f74be720577))

* retry ([`7aa68d6`](https://github.com/edayot/ItemIO/commit/7aa68d6ecc7a7342bfc471bbb37e0003b8e8cf4a))

* retry ([`8699683`](https://github.com/edayot/ItemIO/commit/8699683f930e0f019106f632f7702aef18949eb8))

* try ([`4fdc374`](https://github.com/edayot/ItemIO/commit/4fdc3743cb2f63d9f4021c988e7e866e7bfd932b))


## v0.12.1 (2024-01-14)

### Bug fixes

* fix: more protection against hopper minecart #15 ([`a683dec`](https://github.com/edayot/ItemIO/commit/a683decbab11221c3d4b1fde375af8e47b13340e))


## v0.12.0 (2024-01-14)

### Bug fixes

* fix: visual chiseled bookshelf ([`a6122db`](https://github.com/edayot/ItemIO/commit/a6122db4b973969b447b6225309aa2e91d330f48))

### Chores

* chore: all on master ([`70d67ec`](https://github.com/edayot/ItemIO/commit/70d67ec67e4931d5d96bdf24d9468397d474c207))

* chore: add auto building after release ([`d8495aa`](https://github.com/edayot/ItemIO/commit/d8495aa0cce9f6acbf382bc9b06b9b8132188d68))

* chore: update release template ([`ad6f973`](https://github.com/edayot/ItemIO/commit/ad6f97349e054b5938cf0172f3290e4d9a11a999))

* chore: udate internal script ([`620b25a`](https://github.com/edayot/ItemIO/commit/620b25a6e6f02462bff17d487d56db726d138f96))

### Documentation

* docs: d ([`d787a5a`](https://github.com/edayot/ItemIO/commit/d787a5aab02015dc535c70ff97d36501f57d13e3))

* docs: changelog changes ([`2998e00`](https://github.com/edayot/ItemIO/commit/2998e003b47aa00b3adbc0249f87c300f3478886))

* docs: wip ([`450f071`](https://github.com/edayot/ItemIO/commit/450f071375d40b101efeaee679cbe0c1271f83ae))

* docs: update integrated filters list ([`3e97824`](https://github.com/edayot/ItemIO/commit/3e978248eafc910bba37a1f70bf2371828300183))

### Features

* feat: implementing all vanilla tags filter ([`37c97dc`](https://github.com/edayot/ItemIO/commit/37c97dc595e702ad9000b4de1830845b513493f2))


## v0.11.0 (2024-01-13)

### Chores

* chore: update common ([`c4b525b`](https://github.com/edayot/ItemIO/commit/c4b525b57ce5b7d4e165863f8fc42b10e7c76dfe))

* chore: update common ([`203578f`](https://github.com/edayot/ItemIO/commit/203578fdb3fe056fb5e60239bca273c4fc9a3db9))

* chore: poetry lock ([`f5faa9e`](https://github.com/edayot/ItemIO/commit/f5faa9ec1a7737089a615d3e7758063a8e364d83))

### Features

* feat: protecting over hopper minecart #13 ([`a73dcc3`](https://github.com/edayot/ItemIO/commit/a73dcc3acfdb439736b50127c74b47058ac3135a))


## v0.10.0 (2024-01-09)

### Bug fixes

* fix: useless tag remove ([`be7dac8`](https://github.com/edayot/ItemIO/commit/be7dac8adc774b99058f0edb74d59cb86d373993))

* fix: renameing chiseled_bookshelf ([`d3c55d8`](https://github.com/edayot/ItemIO/commit/d3c55d87d64bd9f62c5cbe7680388bf5022ef97b))

* fix: bad renaming ([`c0712b7`](https://github.com/edayot/ItemIO/commit/c0712b7f45d143e6910ead5e8da797d9dda25d60))

* fix: debug glowing minecarts ([`d4e8a06`](https://github.com/edayot/ItemIO/commit/d4e8a061295df5dda1ebd9a9bc75b4744a7e4961))

* fix: tring to overwrite the vanilla datapack ([`82f1d27`](https://github.com/edayot/ItemIO/commit/82f1d2760e9bda7519841118009da66499ef77b0))

* fix: unit tests ([`9444fd5`](https://github.com/edayot/ItemIO/commit/9444fd5467f6bbe1795a1e495c22451886df77b7))

* fix: add structure & test fail ([`6617d76`](https://github.com/edayot/ItemIO/commit/6617d7673ecb594ca3935a8e687ac74926b44669))

* fix: more unit tests ([`ae47f9a`](https://github.com/edayot/ItemIO/commit/ae47f9a776bdbdb95faf840292224cdb7cd42c32))

* fix: position is now center even for vanilla containers ([`52227d9`](https://github.com/edayot/ItemIO/commit/52227d9f12518112c62b2507adace5f9e1861d77))

### Chores

* chore: fix building action ([`c8383b5`](https://github.com/edayot/ItemIO/commit/c8383b573b4ecf6383fd89a7d9c4c3fe2ac030d7))

* chore: fix docs build ([`5ca22f2`](https://github.com/edayot/ItemIO/commit/5ca22f2bbfa293a2961dc434c675ea31fb9ca0ed))

* chore: update common ([`0ab63df`](https://github.com/edayot/ItemIO/commit/0ab63dfaf7a52d01f3c7b14b38ae674c755e9685))

* chore: changing packtest_runner version ([`e4a33e9`](https://github.com/edayot/ItemIO/commit/e4a33e966614b248f69471a81a59fcb6e24ef12f))

* chore: try units ([`b300864`](https://github.com/edayot/ItemIO/commit/b3008642fd75efb400b712475029776405f9e09b))

* chore: implementing actions tests ([`74063cf`](https://github.com/edayot/ItemIO/commit/74063cf5350cb8014a72d46b3da1c86c3599ddf2))

* chore(deps): bump cryptography from 41.0.5 to 41.0.6

Bumps [cryptography](https://github.com/pyca/cryptography) from 41.0.5 to 41.0.6.
- [Changelog](https://github.com/pyca/cryptography/blob/main/CHANGELOG.rst)
- [Commits](https://github.com/pyca/cryptography/compare/41.0.5...41.0.6)

---
updated-dependencies:
- dependency-name: cryptography
  dependency-type: direct:production
...

Signed-off-by: dependabot[bot] <support@github.com> ([`12f3d87`](https://github.com/edayot/ItemIO/commit/12f3d87a8774564c7d2684254405923e9fcc5aa2))

* chore(deps): bump pyarrow from 13.0.0 to 14.0.1

Bumps [pyarrow](https://github.com/apache/arrow) from 13.0.0 to 14.0.1.
- [Commits](https://github.com/apache/arrow/compare/go/v13.0.0...go/v14.0.1)

---
updated-dependencies:
- dependency-name: pyarrow
  dependency-type: indirect
...

Signed-off-by: dependabot[bot] <support@github.com> ([`1d2c6f7`](https://github.com/edayot/ItemIO/commit/1d2c6f7a21175f89df508d63c2624767c7bda8c2))

### Features

* feat: implementation of crafter ([`2f6bba9`](https://github.com/edayot/ItemIO/commit/2f6bba9023734f294d074697d7ddc9f5942a07ce))

* feat: writing unit tests ([`0024c78`](https://github.com/edayot/ItemIO/commit/0024c7848bcbee311b96dacb7a1defa473a2ace1))

* feat: add unit tests ([`e59ebc8`](https://github.com/edayot/ItemIO/commit/e59ebc8881209b82592a703cc883ffc5d374bcd4))

### Unknown

* crapy code ([`99e7909`](https://github.com/edayot/ItemIO/commit/99e79093931c5cde26b2aa24a8d4e441cf3a3a6b))

* await loaded ([`4cd4ffe`](https://github.com/edayot/ItemIO/commit/4cd4ffe63dd99a22a952396a41dce25ab2cd7695))

* not looping vanilla ([`6c0d3e1`](https://github.com/edayot/ItemIO/commit/6c0d3e119b71d81f4ef7a53987ceef8f49dad69c))

* testing stuff ([`6de34a0`](https://github.com/edayot/ItemIO/commit/6de34a037596fe790e25afb5899f6645313e9749))

* more logs ([`66633c6`](https://github.com/edayot/ItemIO/commit/66633c6861691ca5c78a7b0c17fd393b666feb83))

* forceloading ([`2aa15b9`](https://github.com/edayot/ItemIO/commit/2aa15b9ef4c3808d3d59f9843fabf387cb33d045))

* forceloading ([`a34ed62`](https://github.com/edayot/ItemIO/commit/a34ed62debb7e01eb874e1c4f4c103e57815c857))

* delay ([`33e48af`](https://github.com/edayot/ItemIO/commit/33e48af9513d3c6ead7a1cc7d8fe894bc6276418))

* merging tests ([`63e955c`](https://github.com/edayot/ItemIO/commit/63e955c6cc355a036893fffd8cb9a661c73fcb56))

* rollback fail test ([`3b61e74`](https://github.com/edayot/ItemIO/commit/3b61e740f776e8df8c208e361cd92d1c5558f43a))

* new minecraft path ([`d2b8d0e`](https://github.com/edayot/ItemIO/commit/d2b8d0e0437f4fe31e8803a6890f5cb88a25ccb1))

* artefact only occur on dev ([`8f4c3a1`](https://github.com/edayot/ItemIO/commit/8f4c3a1171b5323d103c807cf0aa22c7c95cdcaf))

* add dev branch to auto artefact ([`265ee3c`](https://github.com/edayot/ItemIO/commit/265ee3c8a65347a1bf98cecd86d2d2094052731f))


## v0.9.1 (2023-11-02)

### Bug fixes

* fix: armor_stand wasn't loaded properly ([`ad3cd23`](https://github.com/edayot/ItemIO/commit/ad3cd2366c6e542a76031fefef9ec801b6b65f33))

### Documentation

* docs: add warning ([`13099c2`](https://github.com/edayot/ItemIO/commit/13099c26efe7ed98bb7aeb87eb2835d1b893289c))

### Unknown

* push to modrinth exception for itemio ([`fb025a0`](https://github.com/edayot/ItemIO/commit/fb025a09043cc2fe2e7f0d1dbd333aca2f7936a8))


## v0.9.0 (2023-10-30)

### Chores

* chore: reverse order of workflow ([`2b79b77`](https://github.com/edayot/ItemIO/commit/2b79b77162837501e90c8e9f2fed481db0eaa723))

### Documentation

* docs: contributing page update ([`ab21058`](https://github.com/edayot/ItemIO/commit/ab210586a41331c06dde5740a34f1538c3b557fd))

### Features

* feat: storage based ioconfig ([`790c74e`](https://github.com/edayot/ItemIO/commit/790c74e381bd595c89bb4a899f48f6a91962edfc))

### Unknown

* update python version ([`ccaa5c0`](https://github.com/edayot/ItemIO/commit/ccaa5c0d6572c1da407a939e3cf7e881d4bb49f3))

* protected input ([`e58dc4b`](https://github.com/edayot/ItemIO/commit/e58dc4b21096f70f12f57a9d76e455e9e5ae0791))

* chiseled ([`df5bbf3`](https://github.com/edayot/ItemIO/commit/df5bbf3f67b95b838913b55d06bad429cf7cc018))

* using 3.11 & update common ([`ad30640`](https://github.com/edayot/ItemIO/commit/ad3064081df1e636892681e1e0923c2f3b14cd45))

* watch ([`8016505`](https://github.com/edayot/ItemIO/commit/8016505678cb937d193d176d6030e8947d5f800e))

* final ([`17d75c6`](https://github.com/edayot/ItemIO/commit/17d75c6da3057e5f9a8579f3287fa12e5b784652))

* dfsf ([`73c80dc`](https://github.com/edayot/ItemIO/commit/73c80dc461b3c1d0d0a0433718661050c6d10f9c))

* grr ([`c8bbdfe`](https://github.com/edayot/ItemIO/commit/c8bbdfee595dab652ab265e2e1a5ccd281056aab))

* sfdgfsfgv ([`4ceca0a`](https://github.com/edayot/ItemIO/commit/4ceca0a16bf1fd0db26958bdcc52558b996a0eed))

* aha ([`962f660`](https://github.com/edayot/ItemIO/commit/962f660a18f51f7a0a752083b2673beb9d5852ed))

* bipoblop ([`4b70b0f`](https://github.com/edayot/ItemIO/commit/4b70b0f1eb87c14ba15398fe4666f5bf0e61c08d))

* treqgtf ([`c583e5b`](https://github.com/edayot/ItemIO/commit/c583e5b6491eab72511bff28457fa2bb4249c7a7))

* arrow ([`08d8a7f`](https://github.com/edayot/ItemIO/commit/08d8a7ffd56a7a2e137f12777b50f62df5733508))

* blip blop ([`6d6a560`](https://github.com/edayot/ItemIO/commit/6d6a56055ec84eddb8396fd9860a0a4649cfbc48))

* try ([`7b35806`](https://github.com/edayot/ItemIO/commit/7b35806f31d553c88fa2b9925288c261e75db90c))

* ioconfig from storage ([`e8c0d9e`](https://github.com/edayot/ItemIO/commit/e8c0d9e95b4ff8f3b862e9390196b94717adfe3f))

* fixing mardown ([`3832b9e`](https://github.com/edayot/ItemIO/commit/3832b9ec46b94d8ff34d16390c960be4f8a02e8c))

* rollback ([`9f9bb10`](https://github.com/edayot/ItemIO/commit/9f9bb10d82fbb11b856c5baca77735766e47016a))

* lightmode ([`24c4ee2`](https://github.com/edayot/ItemIO/commit/24c4ee24ccba918d10ced1c149f07cd1edfec9f6))

* rename ([`0d2c172`](https://github.com/edayot/ItemIO/commit/0d2c172671a8a898bcd559a86821e4af67796c1f))

* real white / dark ([`b1d7664`](https://github.com/edayot/ItemIO/commit/b1d76646a9984d7dee488d09d0071c287eb0fe45))

* change order ([`070fc0f`](https://github.com/edayot/ItemIO/commit/070fc0f6b376ec46d89bdb3965be0f91c7746509))

* small download button ([`30f2d4c`](https://github.com/edayot/ItemIO/commit/30f2d4cef3089045d851eeb3a6b419ad214fd0a5))

* svg ([`1ba4a39`](https://github.com/edayot/ItemIO/commit/1ba4a39b1b7ab5587b3521f0040a898ed10be5fc))

* separate ([`f3a9cfe`](https://github.com/edayot/ItemIO/commit/f3a9cfe200dbe3d41d37f3fa182090b9a01fa136))

* dinguerie download count ([`7533061`](https://github.com/edayot/ItemIO/commit/75330619c97de3154e187c52a592892528453518))

* amazing readme ([`8bcce79`](https://github.com/edayot/ItemIO/commit/8bcce7982dde89bee5d0c1592530b9a244ff454f))


## v0.8.0 (2023-10-21)

### Bug fixes

* fix: opti regen in cables ([`bc2379b`](https://github.com/edayot/ItemIO/commit/bc2379b67f0fc88defce109f25e9cf415f25fac8))

* fix: opti gen network ([`a46a3e5`](https://github.com/edayot/ItemIO/commit/a46a3e5ddbb356db5b79b462ca92cbe6bf29f3a9))

* fix: very high network bug (useless but it's here) ([`ecaf54d`](https://github.com/edayot/ItemIO/commit/ecaf54dc073a4c4c2098fbd53efb6312f55af364))

* fix: global.ignore ([`523f282`](https://github.com/edayot/ItemIO/commit/523f2822bc91bf7fbb86800d70fdaa77969bdb06))

* fix: loop in loop not in subfolders ([`4cd36e8`](https://github.com/edayot/ItemIO/commit/4cd36e87ba095c139639930c42fd98aec3abb246))

### Chores

* chore(deps): bump pillow from 9.5.0 to 10.0.1

Bumps [pillow](https://github.com/python-pillow/Pillow) from 9.5.0 to 10.0.1.
- [Release notes](https://github.com/python-pillow/Pillow/releases)
- [Changelog](https://github.com/python-pillow/Pillow/blob/main/CHANGES.rst)
- [Commits](https://github.com/python-pillow/Pillow/compare/9.5.0...10.0.1)

---
updated-dependencies:
- dependency-name: pillow
  dependency-type: indirect
...

Signed-off-by: dependabot[bot] <support@github.com> ([`6bf81c7`](https://github.com/edayot/ItemIO/commit/6bf81c76bb5b531f15bff8900c540b4dade49ebf))

* chore(deps): bump urllib3 from 2.0.5 to 2.0.6

Bumps [urllib3](https://github.com/urllib3/urllib3) from 2.0.5 to 2.0.6.
- [Release notes](https://github.com/urllib3/urllib3/releases)
- [Changelog](https://github.com/urllib3/urllib3/blob/main/CHANGES.rst)
- [Commits](https://github.com/urllib3/urllib3/compare/v2.0.5...2.0.6)

---
updated-dependencies:
- dependency-name: urllib3
  dependency-type: indirect
...

Signed-off-by: dependabot[bot] <support@github.com> ([`617c248`](https://github.com/edayot/ItemIO/commit/617c248a6ce6c9ac914fba9d80c2d6410cb8607f))

* chore: update workflows ([`1aabe94`](https://github.com/edayot/ItemIO/commit/1aabe94530b6b6079a0e1e75e97b83f4bb7dd5f7))

* chore: update makefile ([`59f8e89`](https://github.com/edayot/ItemIO/commit/59f8e8970cba1f30663b4e9e74d72bca0a54b26a))

### Documentation

* docs: update smithed links ([`7b882db`](https://github.com/edayot/ItemIO/commit/7b882db268283628d4343029ff429e645b358413))

* docs: add a template to feature datapacks ([`79af2c9`](https://github.com/edayot/ItemIO/commit/79af2c9d85c9bd5d4a716c916bb0915c44337290))

* docs: adding featured datapacks list ([`1b661a7`](https://github.com/edayot/ItemIO/commit/1b661a79bc3a94efb214c05f7a75b58210a4eb4b))

* docs: retrive version from beet.yaml ([`a14b745`](https://github.com/edayot/ItemIO/commit/a14b7450a5072eddba3ac29dea1da0f038093041))

* docs: correct syntax ([`933faf4`](https://github.com/edayot/ItemIO/commit/933faf49161bc3bd84b0d0331cd12a32604a9ca8))

* docs: spelling ([`86ca583`](https://github.com/edayot/ItemIO/commit/86ca58319674107cc8cf1012016f9729805a9487))

### Features

* feat: upgrade to 1.20.2 ([`cdb26e1`](https://github.com/edayot/ItemIO/commit/cdb26e1ef0ae0632dfe14f264e1f6a7555aa28d4))

* feat: brewing_stand implementation ([`09c277a`](https://github.com/edayot/ItemIO/commit/09c277ade868f61f1ed6cad49b0fc80006db38de))

* feat: chiseled bookshelf support ([`d96548d`](https://github.com/edayot/ItemIO/commit/d96548da3ec284dc9bc6aacfa34ba595bb0b6876))

### Unknown

* anoying message in chat ([`fa4584f`](https://github.com/edayot/ItemIO/commit/fa4584fc3faa213b90b18ddd419386efecf9f90f))

* chore:moving away from to action release ([`3f8a50b`](https://github.com/edayot/ItemIO/commit/3f8a50be44d108c37f016be7192d2ea1e1276b9a))

* Update Minecraft Wiki links to new domain after fork ([`a22a3ce`](https://github.com/edayot/ItemIO/commit/a22a3ce33c2bc04f69f6fb38e9da3085cde945c9))

* update common ([`86f81ce`](https://github.com/edayot/ItemIO/commit/86f81ce4eec5f0e11be43faf902a4b0b4b4f049e))

* update poetry.lock ([`bd3877f`](https://github.com/edayot/ItemIO/commit/bd3877f5366cf4279f9ce141dfe81ef8ee86e3dd))

* update common & adding id to pack.mcmeta ([`26c782d`](https://github.com/edayot/ItemIO/commit/26c782dd8ef970af6eb156e4e435101b4837df6c))

* using success variable ([`bb92894`](https://github.com/edayot/ItemIO/commit/bb92894bb81ff8d624f546b14cc35ebb3a39a802))

* fix:remove execute if function ([`179dba5`](https://github.com/edayot/ItemIO/commit/179dba5fba35a4639ef246308f9ca1923e07000a))

* security ([`28e702b`](https://github.com/edayot/ItemIO/commit/28e702b652315fccb688be1d3611a35f75aa8f28))

* s ([`f24c8ac`](https://github.com/edayot/ItemIO/commit/f24c8ac7065b72162d6a11bd2f4359ca63961990))

* update common ([`0eccad7`](https://github.com/edayot/ItemIO/commit/0eccad719415f7d163e7d22a9e4ca2055eeded70))

* :eyes: ([`9e77ba7`](https://github.com/edayot/ItemIO/commit/9e77ba7a5084aedb24f7cd449f30a49ecc295037))

* update common ([`a8209a3`](https://github.com/edayot/ItemIO/commit/a8209a33661ea1e6865c67da2b78d4380494e988))

* update docs for bookshelf_books filters ([`bd38439`](https://github.com/edayot/ItemIO/commit/bd3843978356178a7a37cb72d2a9e5d3c51ece2e))

* booooolt optimisation ([`1eaf3e9`](https://github.com/edayot/ItemIO/commit/1eaf3e96df2f16fb1101db6c581bcd142e39c3c0))

* boltifiction ([`671f986`](https://github.com/edayot/ItemIO/commit/671f986f0585a5e14e98dc4b045460b84ad356ce))

* redo mecha ([`28bbbd9`](https://github.com/edayot/ItemIO/commit/28bbbd987b2e2c0701fd66458790204d7c5692aa))

* spell check ([`b428f77`](https://github.com/edayot/ItemIO/commit/b428f7763849ce342b209700c1e63f8e1e3996ec))

* some spell fixes ([`19e2ebe`](https://github.com/edayot/ItemIO/commit/19e2ebee36a94dbf1c64b70d9a322ebf211f1ed7))

* fix brewing stand ([`254c7a7`](https://github.com/edayot/ItemIO/commit/254c7a7007b04690ba896bf475914edd12a1186c))

* vanilla output in the new norm ([`97f0e63`](https://github.com/edayot/ItemIO/commit/97f0e63ddadfae2f745834bc2b2a07ab9443491b))

* loop if no items remove ([`67ef29e`](https://github.com/edayot/ItemIO/commit/67ef29ed2a2dd9fb4d75a65cfe4f0f89f0faa8ee))

* refactor & furnace are using custom inputs ([`935ddeb`](https://github.com/edayot/ItemIO/commit/935ddebc4247265bbb2b2159892f7b2538f6c25d))

* big generator for combustible ([`0b09ce9`](https://github.com/edayot/ItemIO/commit/0b09ce94bf38012da59c0e3fc65b6ae00a836d15))

* auto generated item stack using new macros ([`13fbd6d`](https://github.com/edayot/ItemIO/commit/13fbd6d7eec212d21962103fd72927058989ac81))

* furnace in custom input ([`91ff6f8`](https://github.com/edayot/ItemIO/commit/91ff6f82c8c21d03f986c4c27ca5f112612e3751))

* input for 3 container ([`0133e35`](https://github.com/edayot/ItemIO/commit/0133e3559707496bc4c49d45286e69500c04d992))

* $ ([`cf11bca`](https://github.com/edayot/ItemIO/commit/cf11bca855c472b652a381777db6532a89268441))

* check input & item_input ([`6e19272`](https://github.com/edayot/ItemIO/commit/6e1927266915e7f260bf2a27375d2b2d66baf892))

* $ ([`942b9dc`](https://github.com/edayot/ItemIO/commit/942b9dca0c7993b3e0df696aa2fbcf1e65b0ec3a))

* new custom output ([`db6d43f`](https://github.com/edayot/ItemIO/commit/db6d43fa7fefb8bd15326933943976f462ab984b))

* fix ioconfig persitence ([`767b246`](https://github.com/edayot/ItemIO/commit/767b24663158a4aa1b269d8916d9090aadbe5492))

* delete old ouput method ([`930d17f`](https://github.com/edayot/ItemIO/commit/930d17f23adba594866b30dd3025afd86758ca44))

* opti ([`1a517b0`](https://github.com/edayot/ItemIO/commit/1a517b0a5506e48d27ed839784ee85a30e3f8377))

* tellraw ([`3790363`](https://github.com/edayot/ItemIO/commit/3790363ecf38989394d55000a65095ab3f51eaaf))

* big input continue if there is items ([`b7e13c3`](https://github.com/edayot/ItemIO/commit/b7e13c33441af19b1744771604fa10181c256274))

* wooosh double chest & big fill ([`a608de7`](https://github.com/edayot/ItemIO/commit/a608de7b5605067170f33e5ecb635e31637c7489))

* disable servos ([`b99bb78`](https://github.com/edayot/ItemIO/commit/b99bb78b9246022ea2c7cb6e53b417d3295944d9))

* sup insert ([`1b9681a`](https://github.com/edayot/ItemIO/commit/1b9681ab8f0c91d0e1a9eadb5b3dfc39b16bde0a))

* vanilla inf insert ([`f87fbcd`](https://github.com/edayot/ItemIO/commit/f87fbcde928183852e462a9009c99ec9b7888a1b))

* disable servos use random command ([`8f1098e`](https://github.com/edayot/ItemIO/commit/8f1098ecf4321fcd009c0167cd494457450811f9))

* no full stack & dup glitch patch ([`8bc77a3`](https://github.com/edayot/ItemIO/commit/8bc77a3b96ae602d65b4f3842775df36bc5988c7))

* macros on slots ([`cad5f00`](https://github.com/edayot/ItemIO/commit/cad5f007cb646e247c7a482d45e77af69534c5ba))

* custom input macros ([`f50cc27`](https://github.com/edayot/ItemIO/commit/f50cc27c338d5e6fa746cc9053657fdb694f4bfb))

* update common ([`5504f1b`](https://github.com/edayot/ItemIO/commit/5504f1b0759c6a37c6f76446881261f495c1c449))


## v0.7.2 (2023-08-19)

### Bug fixes

* fix: deleting a say command ([`e1ccaa5`](https://github.com/edayot/ItemIO/commit/e1ccaa54b0eb34e05785854a3e803ce99e88d0ac))

### Chores

* chore(deps): bump cryptography from 41.0.2 to 41.0.3

Bumps [cryptography](https://github.com/pyca/cryptography) from 41.0.2 to 41.0.3.
- [Changelog](https://github.com/pyca/cryptography/blob/main/CHANGELOG.rst)
- [Commits](https://github.com/pyca/cryptography/compare/41.0.2...41.0.3)

---
updated-dependencies:
- dependency-name: cryptography
  dependency-type: direct:production
...

Signed-off-by: dependabot[bot] <support@github.com> ([`2b7185b`](https://github.com/edayot/ItemIO/commit/2b7185b66d54e00d88f1b36b77326012e1ca843b))

* chore: don't remove build/ on release ([`8156473`](https://github.com/edayot/ItemIO/commit/8156473db6721f7489021fd16b6de6ea06cf591e))


## v0.7.1 (2023-08-05)

### Bug fixes

* fix: item invert dup glitch & example container ([`a7bf05c`](https://github.com/edayot/ItemIO/commit/a7bf05ca6987e36706c062e715a280d763b747b7))

* fix: dupe glitch in big transfer at the 1st item ([`b07d8fc`](https://github.com/edayot/ItemIO/commit/b07d8fc73d04ca6bd74659d765f2e554657b329b))

### Documentation

* docs: ignored items ([`fc93b6f`](https://github.com/edayot/ItemIO/commit/fc93b6fde1ae5ea48e1ba117c7fb9eecf39e4ecf))

* docs: language inline ([`f0297c6`](https://github.com/edayot/ItemIO/commit/f0297c6a9af240435c905010ab76867ba6e087ba))

* docs: clean up ([`3534b26`](https://github.com/edayot/ItemIO/commit/3534b26bcab36b88a6d76c802bdca1e1f56f6766))

* docs: change html top level folder ([`1ae2b16`](https://github.com/edayot/ItemIO/commit/1ae2b16ea2e498f934ed04c23db0cbef46d52b88))

* docs: addign footbar link ([`dccbeec`](https://github.com/edayot/ItemIO/commit/dccbeec0d2d183f965a4f14f2e75c92857c675fd))

* docs: update title ([`f91b86b`](https://github.com/edayot/ItemIO/commit/f91b86bc9b75b393d53d128eb8396f946c3dc6d6))

* docs: contrbuting page ([`c6c8f53`](https://github.com/edayot/ItemIO/commit/c6c8f533b2d1dbb3bf67e769dc46a84f174ed980))

### Unknown

* modrinth fix ([`f1d1b9b`](https://github.com/edayot/ItemIO/commit/f1d1b9bbf572887ff78b927feaedd3ba1e9813d0))

* dndfjn ([`c4c7ea5`](https://github.com/edayot/ItemIO/commit/c4c7ea5689d251ff56391d042bf95c89a7ea3169))

* ,kds, ([`761b9eb`](https://github.com/edayot/ItemIO/commit/761b9eb758638120c1b976f5b784d6e590827ae5))

* edit button & size ([`d8c2acf`](https://github.com/edayot/ItemIO/commit/d8c2acf34c1d5e9a42f3288ed92ea002a87f3826))

* front image center ([`5bb09f9`](https://github.com/edayot/ItemIO/commit/5bb09f945111b697e124e2c361769b02c73f3bc8))

* Update README.md ([`b86b247`](https://github.com/edayot/ItemIO/commit/b86b24743029bf8f7c9a1e81615e70ac8c23aeb9))


## v0.7.0 (2023-07-30)

### Chores

* chore: update modrinth id ([`5161cdc`](https://github.com/edayot/ItemIO/commit/5161cdcd30a8a2128f050434e6072c7298bc2b5a))

### Documentation

* docs: merge filter documentation ([`51613ab`](https://github.com/edayot/ItemIO/commit/51613ab7d513659ec60cbd13f6475f3a13430995))

* docs: html_title ([`1496730`](https://github.com/edayot/ItemIO/commit/1496730bc3383416d9cbcfad8aa4e77b6a1f0c8c))

### Features

* feat: merge check filter ([`ee65603`](https://github.com/edayot/ItemIO/commit/ee6560318c9133b3eb333ceba92882b4726351de))

### Unknown

* dfjnfdjn ([`0ebca6a`](https://github.com/edayot/ItemIO/commit/0ebca6a56548ae7dbd07d0c136c6f63107ea4122))

* ahah ([`1b387d4`](https://github.com/edayot/ItemIO/commit/1b387d46312c6cdf41b79cf838e6584332eab047))


## v0.6.0 (2023-07-29)

### Chores

* chore(docs): no if ([`78e77f6`](https://github.com/edayot/ItemIO/commit/78e77f6cdfd4f8404f0a80281e048b0f1004f96a))

* chore: furo ([`fce42c2`](https://github.com/edayot/ItemIO/commit/fce42c26e8ee932d617cd1dbec26b38596045a85))

* chore: auto docs update ([`1a46df7`](https://github.com/edayot/ItemIO/commit/1a46df73e0d4c28a4fd7964bc774ff92e9ae4d91))

* chore: optimize actions ([`973f596`](https://github.com/edayot/ItemIO/commit/973f596abeecbdb2f9af291288a3b588bd66d55d))

* chore: update repo ([`629ebbb`](https://github.com/edayot/ItemIO/commit/629ebbba43ca84ebc6f4d0f8b879aa8f2498eb60))

* chore: common update ([`a0d6868`](https://github.com/edayot/ItemIO/commit/a0d686807c54f63db79eade899421cd923fefdb5))

* chore: update script to raise error ([`548369c`](https://github.com/edayot/ItemIO/commit/548369cc2af94e2d09ad0a34e9797d5979c508cf))

### Documentation

* docs: emojis ([`bda6fea`](https://github.com/edayot/ItemIO/commit/bda6feaebb240b23d1e5ac8c90df4573eaf0ee1b))

* docs: more emojis ([`47da332`](https://github.com/edayot/ItemIO/commit/47da3321d9b8db75b164cc3c5de8faa2a37c9842))

* docs: new logo ([`40970eb`](https://github.com/edayot/ItemIO/commit/40970ebe5bd0d9a2d7f26707befb24f8510c6fdf))

* docs: gutter ([`276b947`](https://github.com/edayot/ItemIO/commit/276b947b4fa768edbc4dad653211a6858ad667bb))

* docs: spelling ([`2e08402`](https://github.com/edayot/ItemIO/commit/2e084029d27ed18a88ddb7ee3b857c8d422d8068))

* docs: network spec ([`f2daeb7`](https://github.com/edayot/ItemIO/commit/f2daeb737695a3f05626126d281cb33da34d4e26))

* docs: delete the readme documentation & link the github pages ([`2da007a`](https://github.com/edayot/ItemIO/commit/2da007a9976790fb3aa11f65a78706d4dbe71522))

* docs: transfer function ([`3a637c1`](https://github.com/edayot/ItemIO/commit/3a637c1acfced5dbeaf8e1b093d2f8907a462743))

* docs: output ([`044955d`](https://github.com/edayot/ItemIO/commit/044955db2f85c1c257555b018fa28187a491820b))

* docs: input ([`dafa1be`](https://github.com/edayot/ItemIO/commit/dafa1bee2a7775728761f3991425763670835a3c))

* docs: new function calls ([`42f6180`](https://github.com/edayot/ItemIO/commit/42f6180357d9fc81b651a7d4c006b5327181fabf))

* docs: cross reference ([`05d5b4f`](https://github.com/edayot/ItemIO/commit/05d5b4fad7674155c57bef7840e0c021a6917c50))

* docs: basic usage ([`e4815d7`](https://github.com/edayot/ItemIO/commit/e4815d78c54fd38343f31a90a34cd338e1915ce9))

* docs: correct index ([`0a412e8`](https://github.com/edayot/ItemIO/commit/0a412e81fb55723075080b15acfc25b3e5b51bb0))

* docs: servos & cables refactor ([`db907dc`](https://github.com/edayot/ItemIO/commit/db907dc448ed73a324f696507a6329324783ac71))

* docs: ggds ([`a09c262`](https://github.com/edayot/ItemIO/commit/a09c26257a75935a38fd1ada45de6afe0a5bf7af))

* docs: spelling & no more custom_theme ([`81eaaf3`](https://github.com/edayot/ItemIO/commit/81eaaf37970c981922dda17d477515959cc4d7ea))

* docs: new formatting ([`8a43278`](https://github.com/edayot/ItemIO/commit/8a432784c2d7b2d2524269210fdcd0fb61bab5f9))

* docs: switch to a default sphinx install ([`fb504cc`](https://github.com/edayot/ItemIO/commit/fb504cc3366587156dbc205c531208f1c4b969ba))

* docs: more emojis ([`a93842d`](https://github.com/edayot/ItemIO/commit/a93842d3deaccad65525dc4c37a96ccc9b6c8052))

* docs: cables documentation ([`cae30f9`](https://github.com/edayot/ItemIO/commit/cae30f99b0c4c1aa2a9efa76d46bb26fd05cb1e0))

* docs: getting started ([`b4cd792`](https://github.com/edayot/ItemIO/commit/b4cd792659acf0409cabd999bc627fe1eaa29ec4))

* docs: added smithed convention ([`d47f9e7`](https://github.com/edayot/ItemIO/commit/d47f9e755655a6d92c9521164a81b9b806a1ddae))

* docs: networking tab ([`ed45b5a`](https://github.com/edayot/ItemIO/commit/ed45b5a794bd3077407702c58cd60dad8b536aec))

* docs: front page ([`88f2a6c`](https://github.com/edayot/ItemIO/commit/88f2a6c17d1512fc4f95b06432203c81771b4525))

* docs: mudkip & add filters ([`da39042`](https://github.com/edayot/ItemIO/commit/da39042f35fd731205db451a388b168be47cf54c))

### Features

* feat: implementing smithed id filter ([`5811ec2`](https://github.com/edayot/ItemIO/commit/5811ec2e655321194139599f0c3ea4a744b5fee0))

### Unknown

* Update README.md ([`2f55101`](https://github.com/edayot/ItemIO/commit/2f55101a0fe4880c7bb968227f53c21f62ee1077))

* goodbye my friend ([`a4277be`](https://github.com/edayot/ItemIO/commit/a4277be5ad48f169254954e2c7da146fba553d01))

* fkdkfd ([`1f58c8f`](https://github.com/edayot/ItemIO/commit/1f58c8fa50f40ace3e738a48fe49327f98ec67e9))

* coccek ([`581d3ee`](https://github.com/edayot/ItemIO/commit/581d3ee31a9c99b5ae44cc5c1d5b537c538c57d7))

* try ([`b36cfa1`](https://github.com/edayot/ItemIO/commit/b36cfa13abd410a19d05035ab8548d3a9b48829e))

* @ ([`00c2200`](https://github.com/edayot/ItemIO/commit/00c22003b7df2bf6662415c792437975ce3407f5))

* doc: containers & simpledrawer pub ([`df05782`](https://github.com/edayot/ItemIO/commit/df05782fe8d28b79ba62b2382bd9168b114bf575))

* Integrated filters support ([`c361653`](https://github.com/edayot/ItemIO/commit/c361653218924c4562e33995a3d3c952af641a61))

* delete unused variable ([`863b446`](https://github.com/edayot/ItemIO/commit/863b44637bff2ee133fbd4ea3210f2e515bf1f4e))

* update poetry ([`a8bd92b`](https://github.com/edayot/ItemIO/commit/a8bd92b9489ea9e7285e131770a899f155159ebe))


## v0.5.4 (2023-07-19)

### Bug fixes

* fix: the first container as no process queue ([`c999fa5`](https://github.com/edayot/ItemIO/commit/c999fa5299e9ce8d5bcef14bf81bcbe4d9ddcd8c))

### Chores

* chore: bugfix while merging datapacks ([`db4def3`](https://github.com/edayot/ItemIO/commit/db4def3f1415b8c508291d4b494e708b6738218b))

* chore: update common ([`859b464`](https://github.com/edayot/ItemIO/commit/859b464db85f5d7332d9ef0e780e90929b6db76e))

### Unknown

* update common ([`745ea38`](https://github.com/edayot/ItemIO/commit/745ea382a22768b8bb9a8794ff01101823a8c7ca))

* update common ([`4a4dc8f`](https://github.com/edayot/ItemIO/commit/4a4dc8f2086ba3debe2de2533b959eb7b44f8627))

* chore:update common ([`8769ae8`](https://github.com/edayot/ItemIO/commit/8769ae8f58ab46dcbfa56270bab2c7e69510f9b0))

* aa ([`6b4614f`](https://github.com/edayot/ItemIO/commit/6b4614f8e0b7bbcf163ecd205e1a573a15ef40d9))

* update readme ([`61458d4`](https://github.com/edayot/ItemIO/commit/61458d4f7d16df03b2fee4bec5e3ca64229d4c4c))

* Update README.md ([`cd5c228`](https://github.com/edayot/ItemIO/commit/cd5c2283c3670c61bce6edeaf73d247d8fc42638))


## v0.5.3 (2023-07-16)

### Bug fixes

* fix: real fix ([`13dca5c`](https://github.com/edayot/ItemIO/commit/13dca5c3d745f2b46b1db42c447df03a02982bc7))


## v0.5.2 (2023-07-16)

### Bug fixes

* fix: ctc filter now works properly ([`db74138`](https://github.com/edayot/ItemIO/commit/db74138b07a7d3420ad263fa408d115d671cd032))

### Unknown

* Update README.md ([`8fd4ed7`](https://github.com/edayot/ItemIO/commit/8fd4ed7d9a5ad147d6a5f423f1759b0446603d91))


## v0.5.1 (2023-07-06)

### Bug fixes

* fix: new stack16 items ([`0fc4083`](https://github.com/edayot/ItemIO/commit/0fc40838e447b7d1ed9bf66c081ffb0fb83e9bab))

### Unknown

* update readme ([`488a7c6`](https://github.com/edayot/ItemIO/commit/488a7c6db27accfa47a094da291a05dcc4a9da79))

* Update README.md ([`88cc99c`](https://github.com/edayot/ItemIO/commit/88cc99c9b19a18d939dda474c827d444e8f89655))


## v0.5.0 (2023-07-04)

### Bug fixes

* fix: decorated pots in #itemio:stack1 ([`62958db`](https://github.com/edayot/ItemIO/commit/62958db0f2bf7cf1bb94b184c842138bea39c76d))

* fix: success_transfer now work ([`3235c74`](https://github.com/edayot/ItemIO/commit/3235c74d115bb5f2d5e697218d2fa52e60ad2c4a))

* fix: switch success and inputs to itemio.io, ([`25f2630`](https://github.com/edayot/ItemIO/commit/25f2630833ef9cc5add2c08574b1850a56ab0fd5))

* fix: impl on predicates ([`b05dd95`](https://github.com/edayot/ItemIO/commit/b05dd950b2c12060c06331edf4d40d644c85703b))

* fix: item_modifiers anow use versioning ([`2788efb`](https://github.com/edayot/ItemIO/commit/2788efb04bbe55b117e8d94e2aa13741c6b183b1))

* fix: security init on servos ([`edc5710`](https://github.com/edayot/ItemIO/commit/edc571089351896eb3e13ef0b1a9f5041bdf70ff))

* fix: consistant use of item_modifiers / itemio.io ([`111ea71`](https://github.com/edayot/ItemIO/commit/111ea71b5cf05069deccd10430aa64a0928efcde))

### Chores

* chore: version pattern ([`012bde8`](https://github.com/edayot/ItemIO/commit/012bde82e4d4d604cb7af000fdbe46dc8ed9057e))

* chore: update common ([`0419056`](https://github.com/edayot/ItemIO/commit/04190567e5e4ae27f4b9d53c64fb6c30c065cac1))

* chore: beet in meta ([`983683a`](https://github.com/edayot/ItemIO/commit/983683af7562e25fc2729a3968d7a355e56638f3))

* chore: aaah ([`716ae3c`](https://github.com/edayot/ItemIO/commit/716ae3c3cd4117d44bb3b1b2f29889f79b023aab))

* chore: debug ([`7fcf5cf`](https://github.com/edayot/ItemIO/commit/7fcf5cf3ac312f8b760d886227ce80c7d0528d46))

* chore: smithed release protocol ([`fa66a84`](https://github.com/edayot/ItemIO/commit/fa66a845a724e6ca9868acd639fe8d2ad8cb668c))

* chore: ah ([`f449bcb`](https://github.com/edayot/ItemIO/commit/f449bcb35eb98c6b3cb6436446a419566bccfe84))

* chore: tests ([`f627767`](https://github.com/edayot/ItemIO/commit/f627767f25a303a81eb2a4004db50980c2f2c5cf))

* chore: update auto release ([`ba4294a`](https://github.com/edayot/ItemIO/commit/ba4294ad517ebcd86a2324da04dc35117e357a42))

* chore: change pack.png ([`8ae46ee`](https://github.com/edayot/ItemIO/commit/8ae46eee0162e5d30581038609390956f05b9752))

### Features

* feat: output custom now support filters ([`297d3fb`](https://github.com/edayot/ItemIO/commit/297d3fbb5324f8714ec0698b59a0e14229000685))

* feat: new filters implementation ([`ba48331`](https://github.com/edayot/ItemIO/commit/ba48331dda28aff34186046d9937e4a9e5ef54fd))

### Unknown

* a ([`fc37cd7`](https://github.com/edayot/ItemIO/commit/fc37cd776404a5c3e0c32fac6ea90b68adc16380))

* opti hopper minecart ([`332f8c7`](https://github.com/edayot/ItemIO/commit/332f8c7d123fa68a4169676d472c58a0d9b093ad))

* last filterS commit (i swear) ([`fad09f6`](https://github.com/edayot/ItemIO/commit/fad09f6c3dbe0bc84d6b40f569c258abe061a35d))

* readme ([`0608988`](https://github.com/edayot/ItemIO/commit/0608988dcc476b19f7971560612e7caf4b58420d))

* Update README.md ([`ce94290`](https://github.com/edayot/ItemIO/commit/ce942901627ba2b3b1d227923923dcaad90469a3))

* update readme ([`dc79960`](https://github.com/edayot/ItemIO/commit/dc7996025640cf870579ca27d462617114980f17))

* filters fix ([`bc6c38f`](https://github.com/edayot/ItemIO/commit/bc6c38f0f3d9337a7de67d7db934f4ed7edaf383))

* Update readme ([`0c01c61`](https://github.com/edayot/ItemIO/commit/0c01c61198db274937b5771e7619b666b486b586))

* added ctc back ([`10c18be`](https://github.com/edayot/ItemIO/commit/10c18be770a2134a8feace9730548e3986acd0a9))

* new bug handeling ([`8b206f0`](https://github.com/edayot/ItemIO/commit/8b206f0a5fd3278d211809e90b66b8ed7913137c))

* filters in try_input_after ([`7c8c253`](https://github.com/edayot/ItemIO/commit/7c8c2532eb2ff6224ab24cf532b3c9275acde66c))

* filters update auto handled output ([`810f7c3`](https://github.com/edayot/ItemIO/commit/810f7c3bf990812f9399cae6166433aadeec3fc9))

* filters update ([`19ed43d`](https://github.com/edayot/ItemIO/commit/19ed43debd7c654e51ac882ef3e07fb4dd6edab3))

* chore end ([`fd147e4`](https://github.com/edayot/ItemIO/commit/fd147e4b4366d28be2c8ce859d72109328e242c8))

* more readable ([`f3a5253`](https://github.com/edayot/ItemIO/commit/f3a52532cf5bc0c16ac96d79a8881d1426e957c6))

* a ([`7b5d65c`](https://github.com/edayot/ItemIO/commit/7b5d65cc8559f919ce3ecd8bb64d63c2e123509f))

* readme ([`5133336`](https://github.com/edayot/ItemIO/commit/5133336338ebc7ea8de2b2964e11f80c5b88ae7c))

* stuf ([`66744da`](https://github.com/edayot/ItemIO/commit/66744da27466b7d0504d85db656bb628d85033c6))

* rm ([`f6f6c32`](https://github.com/edayot/ItemIO/commit/f6f6c32845510746911e748bbc07307ede9c692e))

* filters implementation on output ([`3b85379`](https://github.com/edayot/ItemIO/commit/3b8537910ef32939de1607112826786c80fbe902))


## v0.4.1 (2023-06-27)

### Bug fixes

* fix: more checks on init ([`31f554d`](https://github.com/edayot/ItemIO/commit/31f554d786d825173da790d7d83cf32515a3dbbb))

* fix: variables are now set before auto_handled_output ([`080c6b1`](https://github.com/edayot/ItemIO/commit/080c6b1b713549e9583b5af237c7b23863451182))

### Chores

* chore(deps): bump cryptography from 39.0.0 to 41.0.0

Bumps [cryptography](https://github.com/pyca/cryptography) from 39.0.0 to 41.0.0.
- [Changelog](https://github.com/pyca/cryptography/blob/main/CHANGELOG.rst)
- [Commits](https://github.com/pyca/cryptography/compare/39.0.0...41.0.0)

---
updated-dependencies:
- dependency-name: cryptography
  dependency-type: direct:production
...

Signed-off-by: dependabot[bot] <support@github.com> ([`2c1887b`](https://github.com/edayot/ItemIO/commit/2c1887b8951f1977423e3ba6ba4c4b5c4a0b8bac))

* chore: update cryptography ([`a2bbbee`](https://github.com/edayot/ItemIO/commit/a2bbbee1b0a7af90e13153faa75d984885e72e0b))

* chore: update common ([`2dd9311`](https://github.com/edayot/ItemIO/commit/2dd93115879146ee6581bf770883f3c0dcca3f74))


## v0.4.0 (2023-06-20)

### Bug fixes

* fix: update smithed lib ([`b96395e`](https://github.com/edayot/ItemIO/commit/b96395eebe9e25ad05afd8a938b0612b965f9b6e))

* fix: Control if the chunk is loaded ([`3d9fed2`](https://github.com/edayot/ItemIO/commit/3d9fed2e319c092e2530fcf58fef0558590ad84f))

* fix: say ([`05bdac7`](https://github.com/edayot/ItemIO/commit/05bdac7bc44f45c2fd4af7250af4e21fb4ff2af4))

* fix: use of 1.20 `execute if loaded` ([`0d64a52`](https://github.com/edayot/ItemIO/commit/0d64a524c1ac636c323c5884879d680dd2275749))

### Chores

* chore: update stuffs ([`58cada3`](https://github.com/edayot/ItemIO/commit/58cada3642c453920510daa4e0f1b4acdff1cf26))

* chore: update script ([`e5a5a5a`](https://github.com/edayot/ItemIO/commit/e5a5a5a4afa5dd62631158502498496106e27aff))


## v0.3.0 (2023-02-23)

### Features

* feat: display and interaction add to #itemio:cables ([`3aa891e`](https://github.com/edayot/ItemIO/commit/3aa891e553f84dff1949fbae1c0aaf8f21f33ea9))

* feat: item_display added to #itemio:container ([`83daffb`](https://github.com/edayot/ItemIO/commit/83daffb4b25881dd65bcb7904bd1f81acef62878))


## v0.2.0 (2023-01-28)

### Bug fixes

* fix: Add queue checker ([`31b5a83`](https://github.com/edayot/ItemIO/commit/31b5a83984e9e3ed80b7cdee0c64522eef0c0d9c))

* fix: backward compatibility ([`cece72a`](https://github.com/edayot/ItemIO/commit/cece72aba8038f5cefc36c26f5f9067d2d6f84bd))

* fix: hopper_speed is now 8 ([`d5da503`](https://github.com/edayot/ItemIO/commit/d5da5037ff31cc0b6bec72f07c878bcc4395fd8d))

* fix: 👋20tick, cause hopper minecart+activator rails ([`f130135`](https://github.com/edayot/ItemIO/commit/f130135366e0eb2913f0399123aa4936ce5c5dde))

* fix: 20tick now run on 20tick ([`5977abc`](https://github.com/edayot/ItemIO/commit/5977abce30fa7324c54e5625d160cb9a6e131032))

* fix: only check initialised containers ([`259006f`](https://github.com/edayot/ItemIO/commit/259006f7a22625e1f7fb69ea4cb1aa9ea8b1532c))

* fix: disable minecart only work on marker container ([`b09cf4e`](https://github.com/edayot/ItemIO/commit/b09cf4ed0092014bb1f3b14757594fe8d1e11744))

### Chores

* chore: now on server ([`1703735`](https://github.com/edayot/ItemIO/commit/1703735a25506c238bc2dccc38aff1ce2dd9ca60))


## v0.1.1 (2023-01-18)

### Bug fixes

* fix: hangings signs added to #itemio:stack16 ([`9364e87`](https://github.com/edayot/ItemIO/commit/9364e876138314abbd5adcb3b2af01c8f76e1549))

### Chores

* chore: update common ([`6c55fd1`](https://github.com/edayot/ItemIO/commit/6c55fd1f7e4ec8132ebba9aae3e3c4b3b458658f))

* chore: update release workflow ([`e619e04`](https://github.com/edayot/ItemIO/commit/e619e0498500e3999c94759c64963f12c6aceb2b))

* chore: bringing back auto-release ([`42a1be3`](https://github.com/edayot/ItemIO/commit/42a1be37bdf54590d36a8d6710990b4e617d4280))

* chore: auto release should work ([`8f3f8d0`](https://github.com/edayot/ItemIO/commit/8f3f8d0df30c44ddd716c3d1bfd8a05a3589feec))

* chore: commit_version_number = true ([`5bd1d18`](https://github.com/edayot/ItemIO/commit/5bd1d1817b6e43514083107994fd030ee2efaf49))


## v0.1.0 (2023-01-09)

### Bug fixes

* fix: branch master ([`87ac0d9`](https://github.com/edayot/ItemIO/commit/87ac0d9bdd513878f088e6de0370ffefd48f7b9c))

* fix: Added yellow_shulker_box.json + git push in action ([`43c10c7`](https://github.com/edayot/ItemIO/commit/43c10c7f4c40a905fb0769ac652adfa8130151f5))

### Chores

* chore: lock file ([`1aade0e`](https://github.com/edayot/ItemIO/commit/1aade0e400b3ac15f42f8089801007cdc1fe4a86))

* chore: fin des actions ([`bac1880`](https://github.com/edayot/ItemIO/commit/bac18804cbcd34142694836f9181d7dba26e5c24))

* chore: add files to push ([`15a76e6`](https://github.com/edayot/ItemIO/commit/15a76e62d17e7a0808b54f86815234e46732d713))

### Features

* feat: Added auto-release ([`9f2934d`](https://github.com/edayot/ItemIO/commit/9f2934dbe2c5a4a6f4503c1d9c9568dd619b82f8))

### Unknown

* 0.1.0 ([`524de5b`](https://github.com/edayot/ItemIO/commit/524de5be9f60589acc9fbd039cf2cfa855cde9e4))

* [wwooooosh] ([`d797801`](https://github.com/edayot/ItemIO/commit/d797801f71b112fb7e2b50b9d066acc69a8e971e))

* update common ([`74d1f4e`](https://github.com/edayot/ItemIO/commit/74d1f4edcdda806d9ebb1974c4f002332764e8f4))

* update common ([`ef1dbd7`](https://github.com/edayot/ItemIO/commit/ef1dbd7fe6cd3e740ec6d6b5ab3ea02a96bd593b))

* update common ([`8a03707`](https://github.com/edayot/ItemIO/commit/8a03707d079bebaf174e257cd7597dce7c345cee))

* look better readme ([`173962b`](https://github.com/edayot/ItemIO/commit/173962b3c32d8e93f7c930c0b80126077705634d))

* look better ([`5aadc21`](https://github.com/edayot/ItemIO/commit/5aadc212861d6fd0d679266b7d581514246c3b5a))


## v0.0.3 (2022-12-30)

### Unknown

* to v0.0.3 ([`4cd0b25`](https://github.com/edayot/ItemIO/commit/4cd0b2526d5fee790c45d288c3cc97bbc82b8340))

* et four les fours ([`e17c327`](https://github.com/edayot/ItemIO/commit/e17c327f7e330e0352d8de24f65f70bfcdba4a6a))

* For hopper also ([`6110fb9`](https://github.com/edayot/ItemIO/commit/6110fb9ef9712cf510abe024bfce87614ded7fb3))

* Ahah v0.0.3 incoming, same commit as before but for 9 containers ([`9cc41fc`](https://github.com/edayot/ItemIO/commit/9cc41fcda6b92841a87dd883f9011a5553108307))

* Update README.md ([`e811b0c`](https://github.com/edayot/ItemIO/commit/e811b0c5899102a1a7471596af509402dabd464d))

* update airdox_.py,common.yaml ([`91ded92`](https://github.com/edayot/ItemIO/commit/91ded9262bfaa2a6409fa7b05fc381695898fa6e))

* added the airdox_ plugin to automatically add license ([`61e1457`](https://github.com/edayot/ItemIO/commit/61e1457f5a1b4568b109a3223be3761a9cbe1a8e))


## v0.0.2 (2022-12-27)

### Unknown

* update version ([`976d49a`](https://github.com/edayot/ItemIO/commit/976d49a9594362a2757f4b7ac1266f6d1a02a513))

* update common ([`8e8ad60`](https://github.com/edayot/ItemIO/commit/8e8ad609744f01dd90604397a151c5ee1f93dd66))

* les items qui était input dans un multiple de leurs full stack dans un container vanilla détruisait une partie des items, ajout des scores de configuration des servos dans le readme ([`2806e45`](https://github.com/edayot/ItemIO/commit/2806e45d962629abc4d29cad1905242a9c31bb05))

* ahah 0.0.2 incoming ([`feda11a`](https://github.com/edayot/ItemIO/commit/feda11a75a40aa8879baadca4b7a879552c6d01e))

* -r ([`e584107`](https://github.com/edayot/ItemIO/commit/e584107dd903d2772849681775790ed90d36af22))

* rdme ([`d4f3388`](https://github.com/edayot/ItemIO/commit/d4f3388a77e7898daca86e3596b96dea7b359f1a))

* readmeeee ([`0faedb8`](https://github.com/edayot/ItemIO/commit/0faedb8cc2643152ec8613f3847b684cf05fc117))


## v0.0.1 (2022-12-21)

### Unknown

* zip ([`f22518b`](https://github.com/edayot/ItemIO/commit/f22518b55cc27fae05f6318a4dfbbde29e3bea80))

* update readme ([`f88a54f`](https://github.com/edayot/ItemIO/commit/f88a54f87ff18cc81c2f32f1db9cd51f6cd5e639))

* update common and pack.png ([`20cdf08`](https://github.com/edayot/ItemIO/commit/20cdf083291c40f81761bfb4cf909f2f17239d42))

* added versioning verification ([`5d1bb3c`](https://github.com/edayot/ItemIO/commit/5d1bb3ceb8baf69f10400c25870f214a70fbd2a1))

* changement api ([`7f84066`](https://github.com/edayot/ItemIO/commit/7f840668349801b746ad543b8833eb0e33af9675))

* more compatibity ([`cde9fc8`](https://github.com/edayot/ItemIO/commit/cde9fc8c6a82b70d3a854146ab4638709f1a2822))

* more versioning ([`67b465b`](https://github.com/edayot/ItemIO/commit/67b465b648bb69a7aaaad6754ab783c55e693dcd))

* ajout du controle de version ([`bd47fde`](https://github.com/edayot/ItemIO/commit/bd47fde195b720f0158e1fa8182eb8927e2b5966))

* update beet ([`6cc4872`](https://github.com/edayot/ItemIO/commit/6cc48720b65e8ed609a2788709fd348540740f5e))

* hello ([`4fddd83`](https://github.com/edayot/ItemIO/commit/4fddd83f957fe4953250d680e4fc726767ef8343))

* passage à beet et restructure du code ([`ac4c661`](https://github.com/edayot/ItemIO/commit/ac4c6611eae2ef96e70a95a600b3998a9731fcc4))

* plus de protection sur les doubles coffres si entre deux chunk ou debug stick ([`ea875e2`](https://github.com/edayot/ItemIO/commit/ea875e2e0c2fafde9b7b8b953a59437429a68d94))

* changements minimes ([`595f792`](https://github.com/edayot/ItemIO/commit/595f792916ea8e37dbff7feea48f4dacfab6b5c2))

* les doubles chests fonctionnent ([`fa424f6`](https://github.com/edayot/ItemIO/commit/fa424f6bfbe83471f616b56bd24a735f5fc0c81f))

* t ([`4000035`](https://github.com/edayot/ItemIO/commit/40000355f77fba535ae67d2c1c9bea5669cf0d49))

* gauche et droite on rempli d'abord droite puis gauche ([`8240c21`](https://github.com/edayot/ItemIO/commit/8240c2141a9016c39f346321e01e173bb85051ae))

* pas sur que ca fonctionne mais c'est l'input vanilla double chest ([`b863308`](https://github.com/edayot/ItemIO/commit/b86330870304aa4c94be831c732f0b5943532338))

* update des hoppers (plus de duppli ni de strange behaviour sauf double coffre mais flemme) ([`c5137c8`](https://github.com/edayot/ItemIO/commit/c5137c82f3646f3de7f912c2f01c3b81483e6bb8))

* update readme ([`25a7183`](https://github.com/edayot/ItemIO/commit/25a71839f2e198f60932d1b7ed37b938223a3d54))

* update license ([`89ef17c`](https://github.com/edayot/ItemIO/commit/89ef17c1553cd464509a465a70142454f7fa496f))

* wow ([`883f07b`](https://github.com/edayot/ItemIO/commit/883f07be166e91a988766b4c9a1108b260acd836))

* changement de version ([`0c5211a`](https://github.com/edayot/ItemIO/commit/0c5211a056f8af63b836f3d2866c3378a1a34e31))

* changements readme pour faire + de documentation ([`4628ee2`](https://github.com/edayot/ItemIO/commit/4628ee2bb5e05c72b0db7e26bda5bc52a1ddd5f8))

* Changements sur le versioning et enumerate auto ([`ba5195b`](https://github.com/edayot/ItemIO/commit/ba5195b0a21dedcd56c9273e16e281dd341d03ac))

* le message s'affiche quand c'est vraiment load lol ([`4110ee0`](https://github.com/edayot/ItemIO/commit/4110ee0cc10b043c3e5c7d4614179e88a2e4436d))

* je suis débile ([`bf49e18`](https://github.com/edayot/ItemIO/commit/bf49e18641a25c0460257f548bf7029a95edf96e))

* BUG+Gjniubhginbdfkhjndfnqswhbfvbcjhb ([`4020ea3`](https://github.com/edayot/ItemIO/commit/4020ea300f104845bd8b1ec32de0a493bbc50273))

* fix ([`d27d8e5`](https://github.com/edayot/ItemIO/commit/d27d8e54b672a620ad640f554f3118fbd9eaa0d9))

* changement make_release + arondi de merde ([`aef430f`](https://github.com/edayot/ItemIO/commit/aef430f5b674ff355c7af5aade786dd41aafc23b))

* enumerate and resolve ([`ba33b68`](https://github.com/edayot/ItemIO/commit/ba33b68f0c60e929ed926a972a570a095a3e98ae))

* système de cooldown lorsque l'on fait un full input vanilla ou custom, aussi l'ajout d'un funtion tag ([`98a8ac6`](https://github.com/edayot/ItemIO/commit/98a8ac65ba3b73af52047f1bf15b92cf207313b0))

* bugfix des calls ([`f241086`](https://github.com/edayot/ItemIO/commit/f241086a7e09ab911f5f748db31ba393a0338914))

* empechement de fonctionnement de certains items ([`7bf16a8`](https://github.com/edayot/ItemIO/commit/7bf16a8a211be25a574dc935d3c3d593017b8904))

* itemio est packé ([`ff094e8`](https://github.com/edayot/ItemIO/commit/ff094e80d5df02299666ef5d26ed55140624c34d))

* les versions sont check à chaque call ([`b3f50a9`](https://github.com/edayot/ItemIO/commit/b3f50a986acd8dd0a70345d0b888f2d77bad557b))

* tag not_vanilla_container pour les auto_handled_io ([`78b70cf`](https://github.com/edayot/ItemIO/commit/78b70cfc0525672289592cea67ca2b01d7503a24))

* item transport fonctionne entre les dimensions ([`680f08c`](https://github.com/edayot/ItemIO/commit/680f08c8bb7c0591ee316e8eddc8fe305d417b83))

* process_queue pour les hoppers ([`932b0a9`](https://github.com/edayot/ItemIO/commit/932b0a9efe508fa295644b38ce091932baa5b6ca))

* process_queue pour les servos ([`a288544`](https://github.com/edayot/ItemIO/commit/a288544646cd303b3bccf6010f3a0febda9950a2))

* empeche le double transfert en un tick ([`369a476`](https://github.com/edayot/ItemIO/commit/369a476eacea3d3a5775b79907b5f5e763bf6504))

* vanilla input / output ([`0c19b7a`](https://github.com/edayot/ItemIO/commit/0c19b7abe6e55ec90f9b4e4ddebcaf09bcbdf05b))

* itemio fonctionne dans toutes les dimensions ([`e931835`](https://github.com/edayot/ItemIO/commit/e93183576dfd22807a39162d14e100b96b350f12))

* 2 ([`03b3245`](https://github.com/edayot/ItemIO/commit/03b32450f2a911bfa55385c22b38f34eb678b44d))

* bugfix ([`bee354b`](https://github.com/edayot/ItemIO/commit/bee354bd52ec6fab0a2d7062c7c3f0d81620cba3))

* séparation input/output ([`04b2ab5`](https://github.com/edayot/ItemIO/commit/04b2ab55aff42a8a5f90b71e8ff3815cf64e6cc3))

* les servos acceptent maintenant plusieurs filtres ([`cd70748`](https://github.com/edayot/ItemIO/commit/cd707484f0b19eab7005a3a6024478a7f170071a))

* update readme ([`cf16457`](https://github.com/edayot/ItemIO/commit/cf164577852894b83c5db489517b2c20acaf1e96))

* ajout du readme pour les principales fonctionnalités ([`3d9e667`](https://github.com/edayot/ItemIO/commit/3d9e6676443de978ea6c65fc06bc89757c433981))

* changements make_release ([`02f1ba0`](https://github.com/edayot/ItemIO/commit/02f1ba023cd6c6848b101876e9ee96ffdaf0fe21))

* les hoppers peuvent extraire des items ([`7a5382d`](https://github.com/edayot/ItemIO/commit/7a5382d9927913cc6239dd7d819c193232aac51a))

* auto handled input et outpu finis ([`cfdfd0b`](https://github.com/edayot/ItemIO/commit/cfdfd0b61fd6d77cadc6cc30eaee70bc8a0a0038))

* modification ([`94b6dde`](https://github.com/edayot/ItemIO/commit/94b6ddeee5c6f3053014abc6fe0c05cfeea8ac81))

* maj hopper et ajout des auto hadled input et output (pout simpledrawer) ([`8053f9e`](https://github.com/edayot/ItemIO/commit/8053f9e2f2202fd6597102a9bb1b8cb39088cedf))

* plus de sécurité ([`01146ed`](https://github.com/edayot/ItemIO/commit/01146ed8f95847422eec21f5df3c27f0e4213d08))

* suppression du resource pack (trés utile pour une lib) ([`eb97349`](https://github.com/edayot/ItemIO/commit/eb97349b531f380989ca21e52c215c023ac5cb99))

* bugfix sur le custommodeldata + sur la fonction transfer ([`b805065`](https://github.com/edayot/ItemIO/commit/b805065dd7589241e6f94b095b947d0a7d3aff65))

* fin du namespace example et ajout d'un etat pour les network qui ne sont pas des cabes(servo) ([`4c8efdd`](https://github.com/edayot/ItemIO/commit/4c8efddfb420c4d2abcf193e6e4ca4ca745d4064))

* root advancement ([`84a4d29`](https://github.com/edayot/ItemIO/commit/84a4d29de598d8903b537a8fd5e5a9b6b0e62d95))

* ajout du fonction tag #itemio:event/cable_update, fonctionne à l'identique à celui d'energy ([`10e86e7`](https://github.com/edayot/ItemIO/commit/10e86e70be8f359f3f74ca63611c9f6537226795))

* fin du auto eject intégré :( ([`76412cc`](https://github.com/edayot/ItemIO/commit/76412ccd651852beb9323a6f24437ce99f9e39b0))

* added the stack limit tag ([`7807570`](https://github.com/edayot/ItemIO/commit/7807570ca87787a0d8837f2229b004509c940822))

* changement fonction transfert et les items néccésitant un filtre sont maintenant normlement accepté ([`1c2915d`](https://github.com/edayot/ItemIO/commit/1c2915dc3a2ba25d9f3131ca9cf48a943a4f15e8))

* plus facile à lire, aussi un cable placé ne génére pas forcément un nouvel id ([`6b9472c`](https://github.com/edayot/ItemIO/commit/6b9472c3cddede45828a93358ee9407255d1c56a))

* des cables et des réseaux ([`9c611a3`](https://github.com/edayot/ItemIO/commit/9c611a3655bf66d656276f9ae1b6060a2b19cf20))

* ajout du filtre à l'input ([`06670ad`](https://github.com/edayot/ItemIO/commit/06670ad87fbea4f6677d5e4f2358dfb7a29f54f5))

* changement fonctionnement transfert ([`d8724c1`](https://github.com/edayot/ItemIO/commit/d8724c15e035996ddd19ed6e7e3cf10ea3ab7795))

* centralisation des try_input_after ([`b4c35bb`](https://github.com/edayot/ItemIO/commit/b4c35bb3160e45bd1aca6f2de42761ba3b9ddfd5))

* moins de test ([`4fb574a`](https://github.com/edayot/ItemIO/commit/4fb574ad1bd9e47771a428b374a344f718436f19))

* plus de sécurité ([`1c61545`](https://github.com/edayot/ItemIO/commit/1c61545087cbe0743aa97e81cf6fb0f3fa11b05a))

* output fonctionne sur les four et dérivés ([`f4d6baf`](https://github.com/edayot/ItemIO/commit/f4d6baf371d7a50f808ed5d60ab38a5c099ddecd))

* auto eject et auto input / les hoppers sont compatibles ([`10f6f47`](https://github.com/edayot/ItemIO/commit/10f6f47593bdd66cbec010482c32eb364dbe0b69))

* filtre d'id intégré ([`5752f6b`](https://github.com/edayot/ItemIO/commit/5752f6b39a8a7a5fdf6130469c82f9019f22e6d7))

* tag de function ([`39a040b`](https://github.com/edayot/ItemIO/commit/39a040b60f5569346967ee87fb5bb4cc954bed12))

* transfer accept maintenant des filtres et des nbt match ([`80c2382`](https://github.com/edayot/ItemIO/commit/80c23825a649ba029d3b611e92a6e37f381a22e0))

* transfer. ([`91e50b7`](https://github.com/edayot/ItemIO/commit/91e50b70938f3ae1dba24f2027fd281ce8c280a5))

* output et input sont totalement isolé pour permettre le bon fonctionnement de transfer ([`36f5459`](https://github.com/edayot/ItemIO/commit/36f5459f60e3c5fbb811f493905a1642cdb1183d))

* rename of storage ([`810a1ef`](https://github.com/edayot/ItemIO/commit/810a1ef34098761f8b5347961053f34b094a590d))

* filtre pour l'output vanilla ([`b885e5f`](https://github.com/edayot/ItemIO/commit/b885e5f8a3b3d77611c23361fc85fd7fde71aebf))

* added all side config ([`ae49c43`](https://github.com/edayot/ItemIO/commit/ae49c432d6650ed442e334f42b554acc539d69c9))

* changement de la structure des item modifier
petites descriptions pour les input et ouput calls ([`2f38568`](https://github.com/edayot/ItemIO/commit/2f38568f7fb6039e52a6d577b7d9eb2990777ce2))

* output pour les block vanilla ([`8fe4551`](https://github.com/edayot/ItemIO/commit/8fe45512f9642786728c225a65dde5257c8cf450))

* test_nbt bugfix ([`2e28d03`](https://github.com/edayot/ItemIO/commit/2e28d037ff9f9ff9c57cef404f3bd28370f0a948))

* le système d'output fonctionne ([`b7f359b`](https://github.com/edayot/ItemIO/commit/b7f359b2e7009e0aff1b4b800a7deb60b3fabf14))

* added autoeject ([`d43bc91`](https://github.com/edayot/ItemIO/commit/d43bc91ce900ba1c22a5dceaaee45f1e4940f3de))

* réarrangment des call et des event ([`7ab95bd`](https://github.com/edayot/ItemIO/commit/7ab95bdf465ffe420b0bfe4260fb98d36abd49ac))

* output fonctionne avec tout les slots ([`a5eba5a`](https://github.com/edayot/ItemIO/commit/a5eba5ac5c823f2021a9a7a866fd96a24eb6742c))

* esquisse du syteme d'output ([`d6e2064`](https://github.com/edayot/ItemIO/commit/d6e20649532fcfee3c1111d058207d5bc0a265d6))

* hopper et file reorganisation ([`4cd7b12`](https://github.com/edayot/ItemIO/commit/4cd7b1294255c37c312f6fde2df95e4ec0bde2fc))

* disabling minecart ([`3dad0f0`](https://github.com/edayot/ItemIO/commit/3dad0f073df86ed859b9b5509d432820149ddd62))

* bug sur les filter ([`7bed184`](https://github.com/edayot/ItemIO/commit/7bed184fae54b2806fc6c527e2035781d629ad71))

* réarrangement des fichiers ([`ab00be7`](https://github.com/edayot/ItemIO/commit/ab00be7d59c61c5f3b7c85c5fbd464a58883d257))

* ajout des filtres à l'input ([`562b6c3`](https://github.com/edayot/ItemIO/commit/562b6c30d3c3c738a729c548dab7d4c77b82c1ee))

* vanilla IO pour les fours les barrel, les dropper ([`e6b4433`](https://github.com/edayot/ItemIO/commit/e6b4433f452e3a2370a318750557754785901782))

* l'input fonctionne parfaitement ([`0a5080b`](https://github.com/edayot/ItemIO/commit/0a5080be5e2230dffcac873fe3c6ec7c44a424d1))

* side vérification ([`4469a8e`](https://github.com/edayot/ItemIO/commit/4469a8e6176ebefa9f188a2fdc56694b9f5f5d03))

* le système d'input est opérationnel ([`ca45b04`](https://github.com/edayot/ItemIO/commit/ca45b04f8b12864d894fb8b2dca1c04ffb3c7cc8))

* slot0 ([`3a8c0b2`](https://github.com/edayot/ItemIO/commit/3a8c0b2cd0453ebf83158d49678b5e8eedb239e0))

* commencement ([`5cddecb`](https://github.com/edayot/ItemIO/commit/5cddecbefcddabbe557f00d7715a166c4dba7354))

* itemio ([`061257f`](https://github.com/edayot/ItemIO/commit/061257f070344b55bce44ecf96e8c1a74edc2513))

* Initial commit ([`13d6209`](https://github.com/edayot/ItemIO/commit/13d62095d33b6ca699a1ba3fc332860fa319a11c))
