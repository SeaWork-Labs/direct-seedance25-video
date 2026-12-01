# Grok Imagine 视频Prompt库

## 目录

1. 使用规则
2. 人物与情绪微动作
3. 动作与物理反馈
4. 电影氛围与空间揭示
5. 对白、口播与反应
6. 产品广告与材质展示
7. 质量检查速表

本文件是基础库；需要镜头进阶、模式合同、手机实拍、参考图、编辑/延展、舞蹈和巨物尺度时，读取 [Grok进阶提示词方法](grok-advanced-prompting.md) 与 [Grok扩展Prompt库](grok-prompt-library-extended.md)。

## 使用规则

- 默认优先使用英文纯净Prompt，便于直接复制；用户锁定的中文或英文台词不翻译。
- 图生视频优先使用“动作＋运镜＋声音＋保持项”，不要重复描述首帧。
- 每条Prompt只保留一个主要动作和一个主运镜。
- `Sound:` 是组织声音的标签，不是必须的特殊语法。
- `camera not moving` 用于锁定机位；需要动作时让人物、衣物、光线或环境承担运动。
- `[ ]` 为可替换字段；尖括号图像标记仅用于参考图生视频API或已支持该语法的入口。
- 官方R2V入口可用`<IMAGE_1>`等标记映射参考图，预设声音可用`<AUDIO_0>`等标记；不支持的消费端不要强行复制这些标记。

## A｜人物与情绪微动作

### A1｜人物轻微转头｜I2V

```text
The woman slowly turns her head toward the camera and blinks once. Camera not moving. A gentle breeze moves only a few loose strands of hair. Soft window light remains unchanged. Sound: quiet room tone and faint fabric movement, no music. Keep her face, hairstyle, outfit, composition, and background unchanged. No morphing, no subtitles, no extra people.
```

### A2｜克制心动｜I2V

```text
The woman looks at the person off camera, holds her breath for a moment, then lowers her eyes with a restrained smile. The camera makes a very slow push-in. Warm afternoon light stays soft across her face. Sound: quiet room tone and a faint breath. Keep her identity and outfit unchanged. No exaggerated smile, no tears, no text.
```

### A3｜强撑体面｜I2V

```text
The woman hears the unseen remark, keeps her chin raised, and slowly releases her clenched fingers at her side. Camera not moving. The light remains cool and even, with a small shadow across one side of her face. Sound: restrained room tone and a faint sleeve movement. Keep the face, hair, clothing, and background unchanged. No crying, no extra characters, no subtitles.
```

### A4｜压抑愤怒｜I2V

```text
The man stops smiling, tightens his jaw, and looks directly toward the person off camera. The camera slowly pushes in until his eyes fill the frame. Cold overhead light remains fixed. Sound: controlled breathing and distant room ambience, no music. Keep his face, hairstyle, clothing, and composition unchanged. No shouting, no facial distortion, no text.
```

### A5｜惊讶后强行镇定｜I2V

```text
The woman looks up sharply, her eyes widen for a moment, then she steadies her breathing and returns to a neutral expression. Camera not moving. Soft daylight stays unchanged. Sound: one small breath and quiet interior ambience. Keep her face, hair, outfit, and background unchanged. No sudden camera movement, no extra people, no subtitles.
```

### A6｜风中肖像｜I2V

```text
The subject remains still and slowly closes their eyes against the wind. The camera performs a subtle left-to-right orbit of less than 20 degrees. Wind moves only the hair and coat hem; the face and body remain stable. Sound: low wind and soft cloth movement, no music. Preserve the original identity, outfit, lighting, and composition. No morphing, no added objects.
```

## B｜动作与物理反馈

### B1｜雨中奔跑停步｜T2V

```text
A lone courier runs three steps across a rain-soaked rooftop and stops at the edge. The camera tracks backward at the same pace, then settles into a medium-wide frame. Wind moves the scarf and coat hem while water splashes under each footstep. Sound: rain, three footsteps, rooftop wind, distant traffic, no music. End with the courier facing the skyline. No cuts, no extra people, no text.
```

### B2｜翻越障碍｜T2V

```text
A young runner vaults over a low concrete barrier and lands cleanly on the other side. The camera follows in one smooth side-tracking shot. Dust scatters from the landing and the loose shirt fabric reacts to the movement. Sound: shoes scraping concrete, one landing impact, distant city ambience. End with the runner accelerating forward. No cuts, no duplicated limbs, no text.
```

### B3｜拔刀停势｜I2V

```text
The swordsman draws the blade in one fast motion and settles into a stable guard position. The camera makes a short controlled push-in toward the hands and blade. The coat hem reacts to the movement and dust drifts across the ground. Sound: metal leaving the sheath, one sharp footstep, low wind, no music. Keep the face, costume, blade shape, and background unchanged. No extra weapons, no text.
```

### B4｜门被撞开｜T2V

```text
A woman pulls the old wooden door open and steps backward as it strikes the wall. The camera tracks slightly left with her movement and stops when the doorway fills the frame. Dust falls from the frame and the hanging cloth swings from the impact. Sound: hinge creak, door impact, falling dust, quiet hallway ambience. End with the dark room visible beyond the doorway. No cuts, no new characters, no subtitles.
```

### B5｜人物跌倒后的起身｜I2V

```text
The injured man plants one hand on the floor, shifts his weight forward, and slowly rises to one knee. The camera tilts down slightly and then holds. His sleeve drags across the ground and loose dust moves near his hand. Sound: strained breathing, fabric against stone, quiet room tone. Keep his face, body proportions, clothing, and lighting unchanged. No blood increase, no morphing, no extra people.
```

### B6｜巨物压境｜T2V

```text
A tiny human figure stands in the foreground as an enormous mechanical structure descends through the clouds behind them. The camera slowly pulls back and rises, revealing the extreme scale difference. Clouds shear around the structure and small debris moves across the ground. Sound: deep mechanical rumble, wind pressure, distant metal resonance. End with the human reduced to a small silhouette. No explosions, no text, no extra vehicles.
```

## C｜电影氛围与空间揭示

### C1｜雨夜街巷｜T2V

```text
A woman stands alone beneath a transparent umbrella in a narrow rain-soaked alley. The camera slowly pushes forward from behind a wet foreground railing. Neon reflections ripple across the pavement while rain falls in front of the lens. Sound: rain on the umbrella, distant traffic, soft footsteps, no music. End in a close three-quarter view of her face. No extra people, no text, no cuts.
```

### C2｜清晨车站｜T2V

```text
An empty platform waits before sunrise as one commuter walks into the frame and stops beneath the station light. The camera pans slowly from the empty tracks to the commuter. Pale morning haze drifts above the rails and a distant train light appears. Sound: low station ambience, far train brakes, light footsteps. End with the commuter looking toward the arriving train. No readable signs, no crowd, no music.
```

### C3｜室内关系压迫｜I2V

```text
The woman remains seated while the unseen person across from her slowly places a glass on the table. The camera makes a restrained push-in toward the space between them. A narrow window light divides the table into warm and cool halves. Sound: glass touching wood, quiet breathing, low room tone. Preserve the original composition and identities. No new people, no subtitles, no camera shake.
```

### C4｜雾中揭示｜T2V

```text
The camera moves slowly through dense morning fog toward a motionless figure standing beneath an old archway. As the fog thins, the figure's face and hands become visible. A weak backlight outlines the shoulders while droplets fall from the stone. Sound: low wind, distant water, no music. End on a still medium close-up. No sudden reveal, no text, no additional figures.
```

### C5｜室内光线变化｜I2V

```text
The subject stays seated and turns their eyes toward the window as a cloud passes outside. The camera remains fixed while the soft daylight briefly dims and returns. A curtain moves slightly in the breeze. Sound: quiet room tone, distant birds, faint fabric movement. Keep the face, clothing, furniture, composition, and background unchanged. No dramatic lightning, no text.
```

### C6｜规模拉远｜T2V

```text
A lone traveler walks across a small stone bridge while the camera slowly pulls back to reveal a vast ancient city built into the cliffs. Mist moves through the lower valley and small birds cross the distant sky. Sound: river water, light wind, distant bells, no music. End with the traveler occupying only a tiny part of the frame. No modern buildings, no text, no cuts.
```

## D｜对白、口播与反应

### D1｜正面口播｜I2V

```text
The woman takes one quiet breath, looks directly into the camera, and says in natural Mandarin: "你终于来了。" The camera slowly pushes in while keeping her eyes in focus. Soft overcast window light and quiet interior room tone. Keep her face, hair, clothing, and background unchanged. Clear voice, no subtitles, no music, no extra people.
```

### D2｜克制告白｜T2V

```text
A young man stands across from the woman, hesitates, then says in natural Mandarin: "我不是一时冲动。" Use a medium close-up on the man with a very slow push-in. The woman remains blurred in the foreground and does not speak. Sound: quiet room tone and controlled breathing, no music. End on the man's steady gaze. No subtitles, no extra dialogue, no cuts.
```

### D3｜冲突台词后反应｜T2V

```text
In a tight close-up, the woman says in natural Mandarin: "你现在才知道，已经晚了。" Hold her face for a brief beat, then rack focus to the silent man in the background as he lowers his eyes. Sound: clear voice, faint room tone, no music. No extra dialogue, no subtitles, no camera shake. End on the man's visible reaction.
```

### D4｜双人短对白｜T2V

```text
The woman says in natural Mandarin: "你要走吗？" The man answers: "这次不走。" Use a static medium two-shot with both faces readable. The woman turns toward him after his answer and the man remains still. Sound: clear short dialogue and quiet evening room tone, no music. No subtitles, no overlapping speech, no extra people.
```

### D5｜冷静拒绝｜I2V

```text
The woman looks toward the person off camera and says in natural Mandarin: "不用解释了。" She then turns her eyes away without moving her body. Camera not moving. Cool soft light, quiet room tone, clear voice, no music. Keep the face, hairstyle, clothing, composition, and background unchanged. No subtitles, no extra dialogue.
```

### D6｜手机自拍视频｜T2V

```text
A young woman records a direct-to-camera message on a phone in a quiet bedroom. She adjusts the phone slightly, smiles briefly, and says in natural Mandarin: "我已经到家了。" The framing remains handheld but mostly stable, with natural small breathing movement. Sound: clear voice, soft room tone, faint fabric movement. No subtitles, no beauty filter, no extra people.
```

## E｜产品广告与材质展示

### E1｜玻璃香水瓶｜I2V

```text
The camera performs a very slow 15-degree orbit around the centered glass perfume bottle. A warm light sweep moves across the glass while one condensation droplet slides down the front surface. Sound: a delicate glass chime, one soft water droplet, quiet studio ambience, no music. Keep the bottle shape, label placement, cap, material, and background structurally unchanged. No new labels, no text, no morphing.
```

### E2｜金属手表｜T2V

```text
A premium mechanical watch rests on dark stone as the camera slowly pushes in toward the dial. A narrow white reflection travels across the metal bezel and the second hand moves once. Sound: a faint mechanical tick and quiet studio room tone. End with the dial filling the frame. No hands entering the shot, no extra text, no logo changes, no music.
```

### E3｜服装面料｜I2V

```text
The model remains still while the camera slowly tracks from the shoulder seam down to the fabric texture. A gentle side light moves across the material and the hem responds slightly to a soft breeze. Sound: quiet studio ambience and faint fabric movement, no music. Keep the model's face, body proportions, garment structure, and color unchanged. No added jewelry, no text, no morphing.
```

### E4｜护肤品涂抹｜I2V

```text
The woman gently touches one drop of serum to her cheek and smiles slightly. The camera makes a slow controlled push-in toward the skin and product texture. Soft morning window light remains clean and diffused. Sound: quiet room tone and subtle fingertip movement, no music. Keep her face, skin texture, hair, outfit, bottle shape, and background unchanged. No beauty filter, no text, no extra hands.
```

### E5｜饮料冷凝水｜T2V

```text
A chilled transparent bottle stands on a clean stone surface as the camera slowly orbits from left to right. Condensation gathers and one droplet slides downward; a thin mist drifts around the base. Cool directional light creates a controlled highlight on the bottle. Sound: a soft fizz, one droplet, quiet studio ambience, no music. Keep the bottle shape and label placement unchanged. No extra text or objects.
```

### E6｜工业机械部件｜T2V

```text
A precision metal mechanism begins rotating inside a clean industrial workshop. The camera tracks slowly along the moving gears and ends on the central rotating joint. Narrow white work lights slide across the brushed metal surfaces. Sound: synchronized mechanical clicks, a low motor hum, distant workshop ambience. End with the mechanism operating smoothly. No sparks, no smoke, no unreadable labels, no camera shake.
```

## 质量检查速表

| 检查项 | 通过标准 |
|---|---|
| 模式 | T2V/I2V/R2V/Edit/Extend只选一种 |
| 动作 | 一个主动作，有方向、反馈和终态 |
| 运镜 | 一个主运镜，或明确锁定机位 |
| 声音 | 有具体声源、对白或明确无对白 |
| 连续性 | 脸、服装、道具、构图、光线和声音底清楚 |
| 纯净度 | 无镜号、资产路径、制作说明和抽象结论 |
| 风险 | 手、文字、Logo、口型、复杂动作和声音已安排验收 |
