# Best interaction

## Freezing the corpus before retrieval evaluation

Corpus selection used a structured design session with Codex. I drafted replies with Claude as a reviewing assistant, then read and sent them. My unassisted interventions are summarized below.

Codex recommended retaining a useful section while respecting the agreed exclusions.

> I recommend adding **Network booting** back, while keeping the agreed Remote access exclusions.

It also flagged the evidence boundary for Remote access.

> They do not explicitly name Pi 5, so they cannot alone support a Pi 4-versus-Pi 5 comparison.

I approved the addition and specified a fallback order before ingestion.

> pre-register a fallback now, so nobody can say we tuned the corpus to the results. if the real chunk count after ingestion is under 250, we add back excluded hardware sections in this fixed order: (1) Raspberry Pi boot modes, (2) NVMe SSD boot, (3) USB boot modes, (4) Frequency management and thermal control. before you write it down, check each of those actually has pi 4 / pi 5 specific material, and tell me if the order should change.

I also set a boundary for gold writing.

> anything about pi 4 vs pi 5 has to be answered from the hardware page, and remote access can only support pi 3 / pi 4 questions. i don't want gold questions that quietly need remote access to say something about pi 5.

Codex challenged the fit of one fallback section.

> **USB boot modes does not explicitly name either model.** If model-specific coverage were a strict requirement for every fallback, that section would need reconsideration. I preserved your specified order and recorded the limitation.

Codex also checked IMX355 against the saved page after I questioned the sensor name. Ingestion produced 638 chunks, above the target range. The fallback applied only below 250, so I decided

> 638 is above the approximate 250-600 target and I accept it: boundaries stay frozen.

[D-001](adr/0001-corpus.md) records the boundaries and decision. Gold was written against the frozen parsed text afterwards.

I also made several unassisted scope decisions. I requested a single list of design questions to end the planning loop, reset planning-only work to move implementation forward, and asked to retain the vector-store choice when a review removed too much scope. I delegated gold drafting to a separate Claude session and reviewed the questions myself.

## Camera Module 2 entity preservation

The dev follow-up in Q-B-02 asked about older Camera Module 2 boards. V1 changed the product identity to Camera Module v1. The user meant a manufacturing revision within the same product.

The human directed a general correction

> Preserve the exact identity of the entity established in the conversation, including its product family, model and generation. References to older, newer, previous or updated versions of an entity do not imply a different product model or generation unless the conversation explicitly establishes that change. Distinguish changes within the same product from changes between different products.

Codex added the human's instruction to V2 while preserving V1 and its recordings. The recorded V2 rewrite was “Raspberry Pi Camera Module 2 sensor model before change”; Recall@5 for Q-B-02 was 1.0. Across the five dev follow-ups, Recall@5 rose from 0.800 for V1 to 1.000 for V2. The bounded experiment also exposed topic-switch and ambiguous-reference limitations.

The human then set the boundary for further work

> V2 is permanently frozen as the official LLM Row B prompt. Do not tune it further.

This decision kept a small dev sample from becoming a repeated tuning target. Work moved to the deterministic path. The recorded camera interaction below shows the resulting behavior in a real session.

## Recorded camera conversation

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

The first turn establishes Camera Module 2. The follow-up asks about the older boards without naming the product. The recorded rewrite preserves that identity and the manufacturing-change qualification. The cited passage explicitly distinguishes IMX219 and IMX355.

![Recorded camera conversation and evidence drawer](assets/camera-evidence.jpg)
