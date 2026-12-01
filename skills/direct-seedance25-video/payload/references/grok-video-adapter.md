# Grok Imagine 视频适配器

## 目录

1. 模型路由与当前能力
2. Grok提示词母结构
3. 专用写法
4. Seedance→Grok转换
5. 纯净输入与生产说明
6. 专项审查

## 用途

当目标模型是 Grok Imagine Video，而不是 Seedance 2.5 时，读取本文件。将 Seedance 的镜头、动作、空间、声音和连续性信息，压缩为 Grok 更容易执行的自然语言短镜头提示词。

资料核验日期：2026-08-06。Grok 的消费端、xAI API 和第三方路由可能不同；涉及时长、分辨率、参考数量、声音和入口参数时，优先核验当前入口。

## 1. 模型路由

| 模式 | 输入锚点 | Prompt主要写什么 | 生产用途 |
|---|---|---|---|
| `grok-t2v` | 无参考图 | 完整主体、动作、空间、运镜、光影、声音和终点 | 概念镜头、空镜、场景预演 |
| `grok-i2v` | 一张起始图 | 只写图片将发生的变化、运镜、声音和保持项 | 人物资产、分镜图、产品图 |
| `grok-r2v` | 参考人物/服装/场景/道具图 | 说明每张参考图的职责，再写动作和镜头 | 跨镜人物、服装、场景组合 |
| `grok-edit` | 已有视频 | 只写一个修改项，其他内容保持 | 换色、加道具、局部修复 |
| `grok-extend` | 已批准视频 | 从实际最后一帧继续写下一件可见事件 | 长镜头、连续剧情 |

xAI官方当前文档列出文生视频、图生视频、参考图生视频、视频编辑和视频延展五类请求模式。标准生成时长为1–15秒；文生/图生可到1080p，参考图生视频最高720p；生成视频默认包含音轨。R2V最多7张参考图、最多3个预设声音，参考图不会像I2V那样锁定首帧；I2V与R2V不能在同一请求混用。API编辑输入最长8.7秒且继承原视频时长、画幅和分辨率（最高720p）；API延展要求输入2–15秒、延展段2–10秒，输出继承输入画幅和分辨率（最高720p）。这些是当前API边界，不等同于每个消费端入口。[xAI Video Generation](https://docs.x.ai/developers/model-capabilities/video/generation)｜[xAI Image-to-Video](https://docs.x.ai/developers/model-capabilities/video/image-to-video)｜[xAI Reference-to-Video](https://docs.x.ai/developers/model-capabilities/video/reference-to-video)｜[xAI Video Editing](https://docs.x.ai/developers/model-capabilities/video/editing)｜[xAI Video Extension](https://docs.x.ai/developers/model-capabilities/video/extension)

## 2. Grok提示词母结构

### 文生视频

```text
[主体与初始画面]
+ [一个主要动作：方向、速度、幅度、结果]
+ [景别、机位与一个主运镜]
+ [光线与环境物理变化]
+ [声音、对白或无对白]
+ [最终可见状态]
+ [必要保持项与禁止项]
```

### 图生视频

```text
[只写主体要发生的变化]
+ [一个主运镜，或 camera not moving]
+ [头发、衣摆、雨、烟、光线等物理反馈]
+ [Sound: 具体声源]
+ [Keep ... unchanged]
+ [3–8个当前镜头高风险禁止项]
```

### 参考图生视频

```text
[参考图之间的职责关系]
+ [一个主要动作]
+ [一个主运镜]
+ [光影、环境和声音]
+ [参考图中必须保持的身份/结构]
+ [禁止新增或变形项]
```

### 视频编辑

```text
Change only [一个修改项]. Keep [人物、动作、镜头、光线、背景、声音] unchanged. No [当前高风险错误].
```

### 视频延展

```text
Continue from the last frame: [下一件可见动作]. Preserve [人物、构图、动作相位、相机方向、光线、环境运动和声音底]. The camera [一个新运镜]. End with [稳定终态].
```

## 2.1 当前API入口的硬分流

| 目标 | 输入与官方约束 | Prompt写法 |
|---|---|---|
| `grok-t2v` | 只提交文字Prompt；标准生成1–15秒 | 先写主体、主动作、主运镜，再补环境、声音和终态 |
| `grok-i2v` | 一张起始图；图像是首帧锚点，可用URL、Base64或`file_id` | 只写首帧之后的变化；补`Keep ... unchanged` |
| `grok-r2v` | 至少一张参考图或受支持的预设声音；最多7张图、3个声音；最高720p | 用`<IMAGE_1>`等标明职责；参考图指导身份/物件，不等于首帧锁定 |
| `grok-edit` | 已有MP4；API输入最长8.7秒，输出继承原视频属性 | `Change only ... Keep ... unchanged`，只改一个变量 |
| `grok-extend` | 已有MP4；API输入2–15秒，延展段2–10秒 | 从实际尾帧写下一件事件，先锁动作相位、相机方向和声音底 |

`<IMAGE_1>`、`<IMAGE_2>`和`<AUDIO_0>`是官方API示例中的参考标记；只有当前入口支持时才使用。官方参考声音为预设`voice_id`，不是自定义上传音频；声音参考还受地区与合作方权限限制。

编辑和延展不应继续沿用文生/图生的`duration`、`aspect_ratio`和`resolution`假设：API会继承源视频属性。消费端或第三方页面若出现不同选项，以实际入口为准。

## 3. Grok专用写法

### 3.1 把最重要的信息放在开头

第三方实测资料普遍建议：前20–30个词先放主体、主要动作和镜头，后面再写氛围、声音和保持项。30–60词适合多数图生视频短镜头，但这属于实践区间，不是xAI公布的硬性字数规则。[Scenario指南](https://help.scenario.com/articles/5410526625-grok-imagine-video-a-guide-to-ai-motion-creation)｜[ImagineArt指南](https://www.imagine.art/blogs/grok-imagine-video-1-5-prompt-guide)

### 3.2 用物理动词替代抽象风格词

- 不写：`dramatic、cinematic、dynamic、make it cool`。
- 改写：`she turns sharply toward the doorway`、`dust scatters from the landing`、`the coat hem reacts to the wind`。
- 每个镜头只保留一个主动作，最多添加一到两个因果相关的微动作。

### 3.3 一条提示词只保留一个主运镜

优先使用：

```text
camera slowly pushes in
camera pulls back to reveal
camera pans left/right
camera tracks the subject
camera slowly orbits the subject
camera rises above the subject
camera not moving
```

若确实需要复合路径，最多写两到三个连续节拍；不要同时写互相冲突的“环绕、固定、快速拉远、持续手持抖动”。

### 3.4 图生视频不重复描述首帧

源图已经承担人物脸、服装、构图、色彩和场景主体。Prompt只写运动和变化，再补：

```text
Keep the face, hairstyle, outfit, body proportions, composition, lighting, and background unchanged.
```

产品图额外锁定：

```text
Keep the product shape, label placement, material, and reflections structurally unchanged.
```

### 3.5 声音写成声音设计

`Sound:` 或 `AUDIO:` 是清晰的组织方式，不是官方强制语法。声音必须写具体声源，并尽量与画面动作绑定：

```text
Sound: rain on the umbrella, three footsteps on wet stone, distant traffic, no music.
```

对白使用引号，并标明语言；口播和关键台词尽量短。声音、口型、音量和发音仍需人工验收。[Replicate提示词指南](https://replicate.com/blog/grok-imagine)

### 3.6 终点必须可见

不要只写“最后保持电影感”。要写清最后人物、道具、视线、位置和构图：

```text
End with the woman facing the doorway, her hand still on the handle, holding the final composition for a brief moment.
```

### 3.7 用“正向动作→保持项→局部禁止”替代全局否定

推荐顺序：先让模型知道要发生什么，再说明哪些内容不能漂移，最后只压制当前镜头最可能失败的项。

```text
The woman turns once toward the doorway and stops. Camera slowly pushes in. Rain light remains soft and the coat hem moves slightly. Sound: one breath and distant rain. Keep her face, outfit, doorway, and composition unchanged. No extra people, no subtitles, no duplicated hands.
```

不要把`no morphing, no blur, no shake, no distortion, no text, no logo, no extra objects...`扩展成全局禁令；禁止项越多，越容易稀释主动作。

### 3.8 时间节拍只写因果，不写整条分镜表

当一个镜头确实需要先后节拍时，最多写2–3个短节拍，并让每个节拍只有一个主要事件：

```text
(0–2s) She looks toward the closed door.
(2–5s) She opens it and steps back once.
(5–8s) The camera pushes through the doorway and holds on the dark room.
Sound: one latch click, one door impact, quiet hallway ambience.
```

这是一种实践性时间提示，不是官方固定语法；复杂动作应拆片或使用延展，不把30秒Seedance时间轴压成一条Grok Prompt。

## 4. Seedance → Grok 转换表

| Seedance信息槽位 | Grok转换方式 |
|---|---|
| 核心剧情目标 | 改成主体在镜头中必须完成的一个可见事件 |
| 主体锁定 | 图生视频使用源图；参考图生视频使用角色职责和 `Keep ... unchanged` |
| 场景与空间账本 | 文生视频完整写；图生视频只补会改变运动的空间信息 |
| 景别、焦段、机位 | 保留景别和自然语言镜头术语；删除不影响结果的参数堆叠 |
| 动作五段链 | 压缩为一个主动作＋方向/速度/接触点＋物理反馈＋终态 |
| 多段时间轴 | 拆成多条短片，或先生成一段再使用 `grok-extend` |
| 台词/VO/OS | 同期对白写说话者、原句、语言和声音；VO/OS明确不要求同步口型 |
| 镜头运动与焦点 | 只保留一个主运镜和一个焦点落点 |
| 色调锁 `CL-xx` | 改写成光源、色温、主色、曝光和环境变化 |
| 同期声 | 改写为 `Sound:` 后的具体声源、材质声和空间底噪 |
| 最终落点 | 改成 `End with ...` 的可见稳定构图 |
| 制作备注 | 删除镜号、资产编号、版本号、替换原因、方便剪辑和验收结论 |
| Seedance禁止项 | 只保留当前镜头3–8个高风险禁止项，不复制全局禁令 |

## 5. Seedance → Grok 编译流程

1. 读取 `MODEL_PROFILE`，先判断是 `grok-t2v`、`grok-i2v`、`grok-r2v`、`grok-edit` 还是 `grok-extend`。
2. 从Seedance提示词中提取锁定的身份、空间、动作、声音、台词和终态；删除生产说明。
3. 若有首帧，把人物、服装、构图和色调交给图片，不在Prompt中重复长篇描写。
4. 把复杂动作链压缩为一个主动作；保留最关键的方向、接触点和反馈。
5. 把多运镜压缩为一个主运镜；需要多段变化时拆片或使用延展。
6. 将声音集中到一句 `Sound:`，对白单独保留原文。
7. 将全局禁止项压缩为当前镜头最容易失败的3–8项。
8. 执行“画面可见性审查”和“模型输入污染审查”，再输出Grok纯净Prompt。

## 6. 纯净输入与生产说明分离

### 生产说明可以保留

```text
目标模式、参考图职责、Seedance原始镜号、模型版本、平台参数、返修变量、验收标准。
```

### Grok纯净Prompt中删除

```text
镜号、资产文件名、内部路径、旧镜替换说明、方便剪辑、模型必须、确保一致、参考某导演、后期补音、生成流程说明。
```

## 7. Grok专项审查

- [ ] 已选择正确模式；没有把 `i2v`、`r2v`、编辑和延展混写。
- [ ] 图生视频Prompt没有重复首帧已经提供的静态信息。
- [ ] 开头已经出现主体、主要动作和主运镜。
- [ ] 每镜只有一个主要动作和一个主运镜。
- [ ] 动作具备方向、速度、接触/反馈或可见终态。
- [ ] 声音写了具体声源；对白短且有明确说话者。
- [ ] 人物、服装、产品、构图和背景保持项已写清。
- [ ] 禁止项不超过当前镜头需要，且没有引入正文不存在的新对象。
- [ ] 没有镜号、资产路径、制作备注和抽象作者解释。
- [ ] 结果经过人物脸、手部、文字、Logo、口型、声音和接缝检查。

## 官方与实测来源

- [xAI Video Generation](https://docs.x.ai/developers/model-capabilities/video/generation)
- [xAI Image-to-Video](https://docs.x.ai/developers/model-capabilities/video/image-to-video)
- [xAI Reference-to-Video](https://docs.x.ai/developers/model-capabilities/video/reference-to-video)
- [xAI Video Editing](https://docs.x.ai/developers/model-capabilities/video/editing)
- [xAI Video Extension](https://docs.x.ai/developers/model-capabilities/video/extension)
- [xAI Imagine Video 1.5 with References](https://x.ai/news/grok-imagine-video-1-5-references)
- [Scenario：Grok Imagine Video 1.5 Essentials](https://help.scenario.com/articles/5410526625-grok-imagine-video-a-guide-to-ai-motion-creation)
- [Replicate：How to prompt Grok Imagine Video 1.5](https://replicate.com/blog/grok-imagine)
- [EvoLink：Grok Imagine Video 1.5评测](https://evolink.ai/zh/blog/grok-imagine-video-1-5-preview-review)
