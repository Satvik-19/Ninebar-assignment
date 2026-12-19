# Evaluation freeze manifest

Implementation commit: 56fe29004d9238018c31ee7d7a3c3afcdedef17a
Freeze commit: recorded separately in final evaluation metadata; this file does not reference itself.
Status: Ready for human review and a separate freeze commit.

Model: gemini-3.5-flash-lite (human configured).
Rewrite settings: {"maxOutputTokens": 256, "temperature": 0}
Answer settings: {"maxOutputTokens": 512, "responseMimeType": "application/json", "temperature": 0}
Seed: omitted; the current Gemini transport does not accept a seed parameter.
V2 rewrite prompt SHA-256: 648268b4f281e2a6b4754a56156e1f78edb5d2bb4bbfcb106a3b4d19eed25157
V3 answer prompt template SHA-256 (question sentinel and no evidence/history): c8388571464300e9a7aa8c95d9cb16030810fdad32df5e6bcb89d57e86d3c75e
V3 answer implementation source SHA-256: 3b7df98ed40ae6c8be318c69442ea2e156d364a5ef91f78eb653fb75eda5352b
Frozen rewrite source SHA-256: 9fde8cce8a4f8d04324e6f980971337b47292461c49074640b8903f70cebad70
Row B retrieval composition SHA-256: 252de8607f0c0ba168fb704f0238eb2a3d089fea31aa45e266572af010c304b6
Dense retrieval source SHA-256: 92a7a83ae0e6c46082ebcb63f7af1b60e7c1af8bd06f5b28f249f5efcffc4b5c
Vector store source SHA-256: bbc8b685ebea45a611e3726aa9c6457bb3356e82ccc3ad684b28067d5357d478
Model configuration source SHA-256: c2c6114c078ac5b20509d972b48dbcc3987219c02b601b8e13fa61d4dbc9a12d
LLM cache identity source SHA-256: 4d2393c86239621f00050b9c16a5cb5ed3bd5177ddafafa6efc414b27d43d48d
Abstention safeguard source SHA-256: 8a1b794547631f635254079c0135414ed0b61a9b21a5d5b8814fc61096ec53af
Regression gate source SHA-256: 04bfe94b6842a9b97b44eae4e9b7d5992406de2cac424156541b52b585fcb8e7
Citation validator source SHA-256: 84c78e35a7c0cf2304cf4be01d621bd8ebced179733a9fb857b691c5ff4c13d0
Extraction fallback source SHA-256: 6cc172404b1d93b1dd4dbb4489be5d826bb2ede30d79e173a10d88848ad908a1
Score threshold: 0.60 (strictly below top cosine score).
Row A dev Recall@5 gate: 0.80.
Corpus manifest SHA-256: aea163a22b841ba8fe2aba0b8b4030ad5c645c3227cca94121b444c1430ff0b7
Chunker source SHA-256: a33895881f2b2a02f5cdefb2d6d3ec7354d415de6b6e21f2ca219e813c35161c
Frozen Row A result SHA-256: 71ac10f6aeeae66dfa2b6ed0c87eaf329d8dcc653ab34e691c59abe98d7d7e44
Official runner source SHA-256: 317bbad01da45b082b91699b7bd031007c0664d177525b9aaf8ea326f0bd0349
Shared evaluation source SHA-256: fe289c8b1580f29c0ea783e0ce73cb1bba2a21e40e3cbeefce497ed38eca85c5
Makefile SHA-256: 6b4bfb6f6ba82fce28bf5dedfd4a3d786677b583d85327b7923d3c4b747196c2
Raw files aggregate SHA-256: 99d8a66322152681d0d0cf2f6f9e0fab6994b1ac8735910d37947e9b55f3fc17
Parsed files aggregate SHA-256: 1381ad8a83b87a7cf16509bbd8c7ea921ee38daf45db793e9d23bc6d641edd69
Gold files aggregate SHA-256: 9ac8b1e4d2e621c81f9fb79c919e482d733665189669671e680f6c13764b46dd
Dev split canonical SHA-256: e0b641033052234df5764efefcdbfdc610fc3b54addb9591427e1c2a420270c1
Test split canonical SHA-256: 00aa7e40fb18e9b2894a32b6800f85497fa46eacf4476e27a2a8356a8a2b5260
Aggregate hashes encode sorted [path, SHA-256] pairs as compact UTF-8 JSON; committed freezes hash Git blob bytes.
Retrieval: local BAAI/bge-small-en-v1.5, dense top-5, existing DenseRetriever; B uses V2, B-offline uses the frozen rule helper.
Index: embedded Qdrant, cosine, dimension 384, uuid5(chunk_id); observed points: 638. Re-ingestion and snapshot verification must pass.
Evaluation: separate dev/test, prior four teacher-forced turns, V3 common answer generator, 1,000 question-level bootstrap samples, seed 0.
Model weights revision recorded in D-004; runtime machine/index timings are not byte-reproducible.

## File hashes

### Raw

- `data/raw/Camera Module 2 - Raspberry Pi Documentation.html`: `415fab4dbe645ae7ffc5a9e16064768a6db5985e47b4b15fe78b856d18bc9a27`
- `data/raw/Camera Module hardware - Raspberry Pi Documentation.html`: `6230fe0d373c03840168700eb8d6e79d5036f719f150fc4acade910110a36195`
- `data/raw/Camera Module software and installation - Raspberry Pi Documentation.html`: `ed078de93c31c9802c0b72e5e6026ee408029443783ee2bedb0ae47e69d167c0`
- `data/raw/Compute Module hardware - Raspberry Pi Documentation.html`: `816b766a97cefd63c8d298e9c2b5305d467ac0075c96d11b7723fd7d2536a38f`
- `data/raw/config.txt - Raspberry Pi Documentation.html`: `55489f3985679b75b50178820c65a227b60ce7af0ede70d1e8a8d893bb3ca9ee`
- `data/raw/Configuration - Raspberry Pi Documentation.html`: `85bcc31be9a5460cfefb590af575eb9cd63c349ff4a57b06a019babb07db8f13`
- `data/raw/Getting started - Raspberry Pi Documentation.html`: `86b3c0ff140d065326cd167357f80c68567a8ec29060955dbcf5c5aef63ca65b`
- `data/raw/High Quality Camera - Raspberry Pi Documentation.html`: `b5ec34e1c3f8d5856a346f1f8913aeea0b1ae546ccbebf8c38a1cae2f3317969`
- `data/raw/Raspberry Pi computer hardware - Raspberry Pi Documentation.html`: `babcd1a93fc422dabc786aca944091e0e0de07e81f60b0a65780bd48429d6d48`
- `data/raw/Remote access - Raspberry Pi Documentation.html`: `a920a1d6dd11766974c6321c2128a2fedab4b76ac20260d3f9ebd1de8d4c7784`

### Parsed

- `data/parsed/camera-module-2.md`: `b86b2d1e313d026bf6e8c71d52f6d3ae98bde8afc6ee85cb19010b6e843dcd96`
- `data/parsed/camera-software.md`: `8cb0f467a0464e2cd48b2e1201356acc043d703a16e4e347d4499eea0897243a`
- `data/parsed/camera.md`: `9bf43cc36cc111cf2c5a520c3b3cbeb587f95d8e0fde2989ca49193728cb2761`
- `data/parsed/compute-module.md`: `6cd342300746c85dc4baabc9ec52f8bd2bdbb04fefa2fa6be1f10cd15881f1a9`
- `data/parsed/config_txt.md`: `e9098685c3a8e7ce0aacdcef10f4528da0aa1de99e870360583d7142b4e0f57d`
- `data/parsed/configuration.md`: `19e42d50be72c47b3a4da8bc2210f22812443c0475a9ef14bab61019151d7392`
- `data/parsed/getting-started.md`: `c482ca11fbae53b8528969c12e6348fc56a6ed1dd74f079b251bbaf58cb726cc`
- `data/parsed/high-quality-camera.md`: `1c254b8c97d220da9ceb5e2b30eaf7cd09aed277f80f3346b522ac0309e8ec8d`
- `data/parsed/raspberry-pi.md`: `44a1bc31ed2e282d5173274a8463f5cfc4aed242a99b6e615ce671904f220e97`
- `data/parsed/remote-access.md`: `8fbb9e9f5e3620ceab38a1068c0d905389ab7d977b2b61bb5db8fa54212bc715`

### Gold

- `eval/gold/gold_batch_A.json`: `29f332b5c474fcb27399508197cd05c14af6b3836b8e7582000ca2fe18b70d87`
- `eval/gold/gold_batch_B.json`: `e21f6fe8fd356fbbaa22728b6c07f8677c873e2cf3096eff453c21129819a1b2`
- `eval/gold/gold_batch_C.json`: `73d861032ef8c3ca8f34fec3fe06f73a533e7bc63e63da7e3b0f8e81ffa417a8`

