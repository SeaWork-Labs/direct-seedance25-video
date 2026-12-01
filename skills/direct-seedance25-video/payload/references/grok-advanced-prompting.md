# Grok Imagine 进阶提示词方法

## 目录

1. 先分清入口
2. 六层Prompt编译器
3. 镜头、焦点与运动
4. 时间节拍与连续性
5. 表演、情绪与对白
6. 声音与预设声音参考
7. 多参考图编排
8. 产品、材质与广告镜头
9. 手机实拍与UGC
10. 编辑与延展
11. 失败诊断与单变量返修
12. 快速模板

## 1. 先分清入口

不要先写风格词，先锁定素材和模式。Grok提示词的最大分歧不是文风，而是“谁负责首帧、谁负责身份、谁负责下一段动作”。

| 模式 | 首帧由谁负责 | Prompt的首要任务 | 最容易犯的错 |
|---|---|---|---|
| `grok-t2v` | Prompt和模型共同生成 | 完整描述主体、空间、动作和镜头 | 把静态图生视频的“只写变化”规则套进文生 |
| `grok-i2v` | 输入图负责首帧 | 写首帧之后发生的变化 | 重复长篇外貌，反而诱发漂移 |
| `grok-r2v` | 参考图负责身份/物件，模型生成首帧 | 逐张分配角色、服装、场景和道具职责 | 写“全部参考全部继承”或误当作首帧锁定 |
| `grok-edit` | 原视频负责全部既有内容 | 只改变一个变量 | 同时改颜色、道具、动作和背景 |
| `grok-extend` | 原视频真实尾帧负责接缝 | 从尾帧继续下一件可见事件 | 从新镜头重新描述人物和环境 |

官方API当前支持文生、图生、参考图生、视频编辑和视频延展；消费端、API和第三方入口不一定开放同样的模型、时长、分辨率、声音和参考槽位。能力确认写在生产说明中，不混入纯净Prompt。

## 2. 六层Prompt编译器

按以下顺序组织，必要时删掉不影响结果的层：

```text
[主体/来源] → [一个主动作] → [一个主运镜与焦点] → [物理反馈/光线] → [声音/对白] → [保持项/终态/局部禁止]
```

### 2.1 主体/来源

- T2V：写清人物或物体、初始姿态、景别和所在空间。
- I2V：把输入图当作身份、服装、构图和初始光线锁；Prompt从动词开始。
- R2V：写“`<IMAGE_1>`是角色脸，`<IMAGE_2>`是服装，`<IMAGE_3>`是场景”，再写动作。
- Edit：写源视频中要被改变的对象，不重新描述整条视频。
- Extend：写“从实际尾帧开始”的下一事件，不写新的开场。

### 2.2 一个主动作

用“动词＋方向/幅度＋物理反馈＋结果”替代抽象形容词：

```text
She turns once toward the window, takes one step back, and stops. Her sleeve reacts to the movement.
```

不要写：`make the scene dynamic and cinematic`。如果一个镜头需要三件互不相关的事，拆成三条短片或用延展连接。

### 2.3 一个主运镜与一个焦点

先决定观众要看谁/什么，再决定摄影机怎样服务它：

```text
The camera slowly pushes in, keeping her eyes in focus.
```

静态机位直接写：`Camera not moving.` 不要只写`stable camera`或`steady shot`，因为实践中它们可能被理解为“平滑移动”。

### 2.4 物理反馈与光线

只给会改变画面的物理层：头发、衣摆、雨、积水、烟、窗帘、反射、阴影、蒸汽、机械部件。每条提示词最多选2–3种，避免把画面做脏。

```text
Only the loose hair strands and coat hem move in the wind. The face, body, and background remain stable.
```

### 2.5 声音/对白

用`Sound:`集中写声源、距离、节拍和是否有音乐：

```text
Sound: two footsteps on wet stone, close breathing, distant traffic, no music.
```

对白写说话者、原文、语言和口型要求；一条短片只放一到两句关键台词，并将精确发音、口型和字幕作为生成后验收项。

### 2.6 保持项/终态/局部禁止

最后写：

```text
Keep the face, outfit, product shape, composition, and background unchanged. End with the subject facing the doorway. No extra people, no subtitles, no duplicated hands.
```

保持项保护已有内容，禁止项只压制当前镜头的高风险错误；二者都不能替代主动作。

## 3. 镜头、焦点与运动

### 3.1 运镜词与可见效果

| 目标 | 推荐写法 | 适用画面 |
|---|---|---|
| 亲密逼近 | `camera slowly pushes in` | 告白、反应、产品细节 |
| 揭示空间 | `camera pulls back to reveal` | 巨构、城市、关系距离 |
| 横向展示 | `camera pans slowly left/right` | 群像、走廊、商品陈列 |
| 跟随人物 | `camera tracks the subject` | 行走、奔跑、进场 |
| 环绕主体 | `camera slowly orbits the subject` | 人像、产品、服装 |
| 垂直上升 | `camera rises above the subject` | 尺度、地形、建筑 |
| 低角度压迫 | `low-angle camera tracks forward` | 巨物、权力、动作威胁 |
| 前景窥视 | `camera pushes through a foreground obstruction` | 门框、栏杆、雨幕 |
| 焦点转移 | `rack focus from the foreground to the subject` | 反应、揭示、关系戏 |
| 锁定机位 | `Camera not moving` | 微表情、口播、静物 |
| 手机跟拍 | `handheld phone camera, mostly stable` | UGC、生活化短剧 |
| 动作主观 | `camera follows just behind the subject` | 逃亡、追逐、进入空间 |

### 3.2 控制复合运镜

复合运镜最多保留2–3个连续节拍，并写清顺序：

```text
The camera orbits 20 degrees, then slowly pushes in and holds on her eyes.
```

不要同时写“固定机位、持续环绕、快速拉远、剧烈手持抖动”。如果必须有复杂运动，先把动作拆片，再用延展保持尾帧。

### 3.3 让焦点服务剧情

- 强台词：先锁说话者眼睛，台词后再转向接收者反应。
- 产品：先锁结构和材质，再转向Logo/标签；可读文字尽量后期添加。
- 动作：先锁接触点，再跟随结果，不让镜头运动遮挡发力和落点。
- 巨物：先锁人物小比例，再拉远揭示尺度，最后稳定停住。

## 4. 时间节拍与连续性

### 4.1 用短节拍，不写整集时间轴

时间提示是实践写法，不是官方固定语法。单镜需要先后关系时，最多写2–3个节拍：

```text
(0–2s) The woman notices the sound behind her.
(2–5s) She turns once and grips the door handle.
(5–8s) The camera pushes in and holds on her hand.
```

每个节拍只推进一个信息；不在一个短片中同时安排奔跑、打斗、对白、变装、环境崩塌和三次运镜。

### 4.2 延展接缝十二项

调用`grok-extend`前，从尾帧记录：主体位置、身体相位、手部占用、视线方向、镜头高度、镜头方向、焦点、光向、色温、环境运动、道具状态、声音底。Prompt只写下一件事件和必须继承的接缝指纹。

```text
Continue from the last frame. The woman is still facing the doorway with her right hand on the handle. She opens it one more step and looks into the dark room. Preserve the camera height, warm side light, rain sound, and the existing composition. End with the doorway fully open.
```

### 4.3 续拍失败的返修顺序

1. 先修尾帧状态：人物、手、道具和视线。
2. 再修摄影机：高度、方向、焦点和停止距离。
3. 再修光线与声音底。
4. 最后才加新动作，不要一轮同时改五项。

## 5. 表演、情绪与对白

### 5.1 情绪必须落到身体

使用“外部触发→身体反应→眼神/呼吸→一个主动作→不可逆收尾”：

| 情绪目标 | 可拍行为 |
|---|---|
| 强撑体面 | 先稳住下巴，攥紧手指，再把手指松开 |
| 克制心动 | 看向对方，屏住呼吸，移开视线，嘴角只动一下 |
| 压抑愤怒 | 停止微笑，咬紧下颌，视线锁住对方，不提高音量 |
| 震惊镇定 | 眼睛短暂睁大，呼吸中断，随后恢复中性表情 |
| 心死告别 | 直视对方说完台词，收回手，转身离开画面 |
| 委屈破防 | 先保持礼貌表情，声音变轻，眼泪只在收尾出现 |

不要只写“她很伤心/愤怒/心动”，也不要在一个短片里叠加两个相反的主情绪。

### 5.2 单句对白合同

```text
[Speaker] looks at [receiver] and says in natural Mandarin: "[exact line]". Keep the mouth visible and clear. After the line, [one visible reaction]. Sound: clear voice, [specific room tone], no extra dialogue, no subtitles.
```

口播、同期对白和画外OS分开写：

- 同期对白：人物在画内，口型主镜可见。
- VO：人物可以不说话，声音来自旁白，不要求口型。
- OS：写明声音来自画外，画内人物只做反应。
- 预设声音：只有受支持的R2V API入口才使用`<AUDIO_0>`等标记。

### 5.3 口播与手机实拍

口播镜头优先静态或轻微推近，台词短、语气明确、背景声低。不要用持续抖动假装真实；手机感来自近距离构图、自动曝光轻微呼吸、自然手持幅度和生活化声场。

## 6. 声音与预设声音参考

### 6.1 声音四元组

```text
[声源] + [距离/空间] + [与动作的同步点] + [音乐或静默]
```

例：

```text
Sound: a latch clicks close to camera, two footsteps recede down the hallway, light rain outside the window, no music.
```

具体写“雨打伞面、鞋底擦湿石、玻璃落桌、金属入鞘”，不要只写“氛围感音乐、震撼音效、电影级声音”。

### 6.2 声音层级

1. 关键对白/口播。
2. 与动作同步的近景效果声。
3. 空间底噪。
4. 音乐或明确无音乐。

如果台词不清，先删音乐，再减少环境声，最后缩短台词；不要同时改镜头和人物表演。

## 7. 多参考图编排

### 7.1 每张图只承担一个主职责

```text
<IMAGE_1> = character identity and face
<IMAGE_2> = clothing design and material
<IMAGE_3> = location architecture
<IMAGE_4> = key prop shape
```

然后写：

```text
The person from <IMAGE_1> wears the outfit from <IMAGE_2> in the location from <IMAGE_3>, holding the prop from <IMAGE_4>.
```

不要写“参考图全部内容都保持”，因为身份、衣服、场景和道具可能发生职责冲突。

### 7.2 R2V不等于I2V

I2V把一张图作为起始画面；R2V使用参考图指导生成，但不锁定首帧。要锁住具体构图，优先使用I2V；要组合角色、服装、场景和产品，使用R2V并明确每张图的角色。

### 7.3 参考图返修

参考图导致漂移时，按以下顺序减少变量：

1. 只保留角色图和场景图。
2. 删除风格图和非必要道具图。
3. 将主动作缩短为一个动词。
4. 加入保持项，不复制首帧长描述。
5. 重新生成后再逐张加回参考图。

## 8. 产品、材质与广告镜头

产品Prompt要依次锁定：产品结构、展示动作、镜头路径、光线移动、材质反馈、声音、标签/Logo保持项、终态。

```text
The centered watch remains structurally unchanged while the camera slowly pushes in toward the dial. A narrow reflection travels across the bezel and the second hand moves once. Sound: one precise mechanical tick, quiet studio room tone, no music. Keep the case shape, hands, dial layout, and label placement unchanged. End with the dial filling the frame. No new text, no extra hands, no morphing.
```

材质动词：

- 玻璃：`light refracts`, `one droplet slides`, `controlled highlight travels`。
- 金属：`reflection sweeps`, `surface catches a narrow rim light`。
- 布料：`fabric folds`, `hem responds to a soft breeze`。
- 皮革：`surface flexes`, `subtle leather creak`。
- 液体：`surface ripples`, `one droplet falls`, `condensation gathers`。
- 食物：`steam rises`, `sauce glistens`, `crust cracks once`。

不要用随机火花、烟尘和高频粒子补“高级感”；产品广告优先干净背景、明确高光和单一材质变化。

## 9. 手机实拍与UGC

### 9.1 手机感四要素

- 近距离或中近景构图。
- 轻微但不持续的手持偏移。
- 自动曝光/白平衡的细小呼吸，不做剧烈闪烁。
- 近距离人声、衣料声和真实室内底噪。

### 9.2 UGC模板

```text
A young woman records a direct-to-camera message on a phone in a small bedroom. She adjusts the phone once, looks into the lens, and says in natural Mandarin: "[short line]". Handheld phone framing, mostly stable, natural breathing movement, no beauty filter. Sound: clear close voice, quiet room tone, faint fabric movement. No subtitles, no extra people, no sudden camera shake.
```

不要在同一条UGC Prompt中同时加入长台词、走位、快速推拉、滤镜变化和复杂背景事件；先把人声和口型生成稳定，再做第二版镜头变化。

## 10. 编辑与延展

### 10.1 Edit单变量模板

```text
Change only [one visible variable]. Keep the subject identity, action, camera movement, lighting, background, duration, aspect ratio, and audio unchanged. No other changes.
```

可编辑变量示例：一个配饰、一个衣服颜色、一个背景道具、一个局部材质。若一次要改两项，先并行生成两个单变量版本，再选择是否叠加。

### 10.2 Extend单事件模板

```text
Continue from the actual last frame. Preserve [subject pose, hand position, gaze direction, camera height, camera direction, focus, lighting, ambient motion, and sound bed]. The subject [one next visible event]. The camera [one new move]. End with [stable final state].
```

延展不是“重新生成下一镜”；它是“保留尾帧状态＋新增一件事件”。

## 11. 失败诊断与单变量返修

| 失败表现 | 只改什么 | 推荐修法 |
|---|---|---|
| 人物脸漂移 | 保持项 | `Keep the face, hairstyle, body proportions, and outfit unchanged.` |
| 动作不发生 | 主动词 | 把`looks dramatic`改成一个具体动词和结果 |
| 动作过多 | 动作数量 | 删除所有非主动作，只留一个主要事件 |
| 镜头乱动 | 摄影机锁 | `Camera not moving.`或明确一条路径 |
| 画面太脏 | 物理反馈 | 删除烟尘/火花/粒子，只留一种可见反馈 |
| 产品变形 | 产品保持项 | 锁形状、标签位置、材质和反射结构 |
| 口型不稳 | 台词长度 | 缩短台词、固定说话者、保持嘴部可见 |
| 声音泛化 | 声源 | 将“氛围音”改成具体声源和距离 |
| 参考图错配 | 参考职责 | 逐张写`<IMAGE_n> = ...`，删除无关参考 |
| 延展接不上 | 尾帧指纹 | 先写手、视线、相机、光线和声音底 |
| 编辑改太多 | 变更范围 | 用`Change only`并列出必须不变的层 |
| 结尾无落点 | 最终状态 | 用`End with ...`写人物、道具、视线和构图 |

### 11.1 最小A/B测试

一次只对比一个变量：

```text
A：camera not moving
B：camera slowly pushes in
其他内容：逐字相同。
```

每次记录：主体一致性、动作完成度、镜头服从度、声音同步、结尾稳定性和画面洁净度。不要用不同主体、不同参考图和不同Prompt长度同时比较。

## 12. 快速模板

### T2V

```text
[主体] performs [one main action] in [space]. [One camera move] keeps [focus target] readable. [Light and 1–2 physical feedback details]. Sound: [specific sources], [music or no music]. End with [visible stable state]. No [3–8 current risks].
```

### I2V

```text
[One change after the source frame]. [One camera move or Camera not moving]. [Allowed physical motion]. Sound: [specific sources]. Keep [identity, outfit, composition, background, product structure] unchanged. No [current risks].
```

### R2V

```text
<IMAGE_1> = [role], <IMAGE_2> = [role], <IMAGE_3> = [role]. The subject from <IMAGE_1> uses [one action] with [one camera move]. Preserve [reference responsibilities]. Sound: [specific sources]. End with [stable state]. No [current risks].
```

### Edit

```text
Change only [one variable]. Keep the subject, action, camera, lighting, background, duration, aspect ratio, resolution, and audio unchanged. No other changes.
```

### Extend

```text
Continue from the actual last frame. Preserve [tail-frame continuity vector]. The subject [one next event]. The camera [one move]. Sound: [continue the existing sound bed]. End with [stable state].
```

## 来源与核验

- [xAI Video Generation](https://docs.x.ai/developers/model-capabilities/video/generation)
- [xAI Image-to-Video](https://docs.x.ai/developers/model-capabilities/video/image-to-video)
- [xAI Reference-to-Video](https://docs.x.ai/developers/model-capabilities/video/reference-to-video)
- [xAI Video Editing](https://docs.x.ai/developers/model-capabilities/video/editing)
- [xAI Video Extension](https://docs.x.ai/developers/model-capabilities/video/extension)
- [ImagineArt：Grok Imagine Video 1.5 Prompt Guide](https://www.imagine.art/blogs/grok-imagine-video-1-5-prompt-guide)
- [JXP：Grok Imagine Video 1.5 Prompt Guide](https://www.jxp.com/grok-imagine/blog/grok-imagine-video-1-5-prompt-guide)

官方能力与第三方方法必须分开标注：前者决定入口能不能做，后者只提供Prompt排序、镜头词和返修启发。
