# Best interaction

Human steering excerpt from the conversational retrieval milestone

> V2 is permanently frozen as the official LLM Row B prompt. Do not tune it further.

The preceding dev comparison exposed an entity-preservation failure on an older Camera Module 2 question. After a bounded V2 experiment, the agent recorded V2 and its diagnostic limitations. The human then froze V2 and directed work toward the deterministic path. This preserved the experimental boundary and avoided repeated tuning on a small dev set. The agent subsequently documented the frozen prompt and offline results in the workflow and evaluation records. The recorded camera conversation below demonstrates the frozen LLM path. It uses the actual preceding generated turn. Source identifiers and passages come from the saved replay and frozen parsed corpus.

## Turn 1

Question: which sensor do the newer Camera Module 2 boards use?

Retrieval query: which sensor do the newer Camera Module 2 boards use?

Answer: Camera Module 2 boards manufactured from November 2026 use the Sony IMX355 sensor [1].

Provenance: gemini_replay, original_no_history. Recording set `demo`, session `camera`.

Retrieved IDs

- `camera:hardware-specifications:007`
- `camera-module-2:sensor-change:001`
- `camera-module-2:sensor-change-updating-your-linux-driver:001`
- `camera-module-2:sensor-change-identifying-the-sensor:001`
- `camera:hardware-specifications:003`

Cited passages

[1] `camera:hardware-specifications:007` — https://www.raspberrypi.com/documentation/accessories/camera.html

```text
Camera Module hardware > Hardware specifications

Note | Camera Module 2s manufactured from November 2026 use the Sony IMX355 sensor instead of the Sony IMX219. Both sensors have the same 8-megapixel resolution. For more information, including how to identify which sensor your camera module uses, see Sensor change.
```

## Turn 2

Question: what sensor did the older ones use before the change?

Retrieval query: What sensor did older Camera Module 2 boards use before the November 2026 manufacturing change

Answer: Camera Module 2s manufactured before November 2026 used the Sony IMX219 sensor [1].

Provenance: gemini_replay, rewrite_replay. Recording set `demo`, session `camera`.

Retrieved IDs

- `camera-module-2:sensor-change:001`
- `camera:hardware-specifications:007`
- `camera-module-2:sensor-change-identifying-the-sensor:001`
- `camera-module-2:sensor-change-updating-your-linux-driver:001`
- `camera:hardware-specifications:002`

Cited passages

[1] `camera-module-2:sensor-change:001` — https://www.raspberrypi.com/documentation/accessories/camera-module-2.html

```text
Camera Module 2 > Sensor change

Camera Module 2s manufactured before November 2026 use the Sony IMX219 sensor. Camera modules manufactured from November 2026 use the Sony IMX355 sensor.

The IMX355 sensor offers the same 8-megapixel resolution as the IMX219, but benefits from improved tuning algorithms that provide better colour reproduction.
```

The first turn establishes Camera Module 2. The follow-up asks about the older boards without naming the product. The recorded rewrite preserves that identity and the manufacturing-change qualification. The cited passage explicitly distinguishes IMX219 and IMX355. This example demonstrates one successful replay and does not establish general rewrite reliability.

![Recorded camera conversation and evidence drawer](assets/camera-evidence.jpg)
