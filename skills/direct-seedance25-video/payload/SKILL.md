---
name: direct-seedance25-video
version: "1.0.0"
display_name: "Seedance 2.5 / Grok 视频导演"
display_name_en: "Seedance 2.5 / Grok Video Director"
description_zh: "将剧情、分镜和多模态参考素材编译为可直接生成、审查和局部返修的 Seedance 2.5 或 Grok Imagine 视频提示词。"
description_en: "Compile stories, shot plans, and multimodal references into generation-ready, auditable, and locally repairable prompts for Seedance 2.5 or Grok Imagine."
description: 为 Seedance 2.5 与 Grok Imagine 创建、改写、审查和返修可直接生成的视频提示词，支持文字生视频、图生视频、参考图、视频延长、定向编辑、多模态素材分工、Seedance→Grok提示词转换、因果状态链、人物/道具连续性账本、真实长镜与多镜编译、情绪台词、手机实拍、动作/舞蹈/FPV、实测案例吸收与分类Prompt库。Use when 用户要求 Seedance 2.5、Grok Imagine、15–30 秒生成组、多镜叙事、一镜到底或伪一镜、真人短剧、告白争吵与情绪爆发、ACT 动作戏、舞蹈视频、穿越机/FPV 运镜、人物与道具一致性、第三人触发反应、参考图/视频/音频映射、生成失败诊断、提示词污染清理，或把新验证成功案例沉淀进本地提示词方法。
---

# Seedance 2.5 / Grok 视频导演

把剧情、分镜和多模态资产编译成可生成、可检查、可局部返修的 Seedance 2.5 或 Grok Imagine 成品。优先保证本轮唯一核心目标、人物一致性、剧情清晰和空间连续，再追求运镜与风格。用户未指定模型时，先根据入口、素材类型和时长要求选择模型，并声明选择结果。

## 开始前

- 锁定：核心目标、总时长、画幅、生成模式、人物/场景/道具资产、台词、声音和最终落点。
- 若缺失信息会产生两个相反方案，只问一个最关键的问题并暂停；否则声明最少假设并继续。
- 用户锁定的台词、身份、动作结果、参考职责、镜号和格式一字不改。
- 不确定平台当前开放的参数时，按目标模型读取 [official-capabilities.md](references/official-capabilities.md) 或 [Grok Imagine视频适配器](references/grok-video-adapter.md)，将模型能力与具体入口参数分开陈述。
- 目标入口为火山方舟 API 时，必须把 `resolution`、`ratio`、`duration`、`output_format`、`generate_audio` 等请求参数放在 Prompt 外；数字时间段若用于剧情节拍则保留在 Prompt 内。先核对任务类型合同，再写正文。
- 将官方能力、当前入口实测和用户本地成功案例分开记录；单次成功只作为项目证据，不自动升级成通用能力结论。

## 路由任务

先读取 [core-structure.md](references/core-structure.md)，再只加载当前任务需要的模块：

| 本轮主任务 | 必读模板 |
|---|---|
| 长镜头、一镜到底、无缝延长 | [template-one-take.md](references/template-one-take.md) |
| 真人短剧、对话戏、手机实拍 | [template-short-drama.md](references/template-short-drama.md) |
| 单句告白、道歉、挽留、决裂或安抚的高情绪表演 | 先用 `direct-emotion-dialogue-performance` 锁定关系目标、可见阻碍、战术、节拍与收尾；写实3D→Q版峰值再读取 [emotion-performance-routing.md](references/emotion-performance-routing.md)；本技能只负责参考映射、空间、镜头、声音和纯净编译 |
| 拳脚、冷兵器、追逐、巨物战 | [template-action.md](references/template-action.md) |
| 独舞、双人舞、群舞、唱跳 | [template-dance.md](references/template-dance.md) |
| 穿越机、FPV、极速空间飞行 | [template-fpv.md](references/template-fpv.md) |
| 多图、多视频、多音频、白模或续拍 | [reference-routing.md](references/reference-routing.md) |
| 多镜状态连续、真正连续长镜、移动对话、第三人反应或成功案例沉淀 | [validated-case-compiler.md](references/validated-case-compiler.md) |
| 火山方舟 API、官方参数、任务报错、输入规格或真人肖像素材 | [official-capabilities.md](references/official-capabilities.md)，再读取 [reference-routing.md](references/reference-routing.md) |
| 联网增补、外部实测方法或新案例吸收 | [external-evidence.md](references/external-evidence.md)，再按 [validated-case-compiler.md](references/validated-case-compiler.md) 执行证据升级 |
| Grok Imagine 文生、图生、参考图生、编辑或延展 | [Grok Imagine视频适配器](references/grok-video-adapter.md)，再按任务读取 [Grok进阶提示词方法](references/grok-advanced-prompting.md) 与 [基础Prompt库](references/grok-prompt-library.md)/[扩展Prompt库](references/grok-prompt-library-extended.md) |

30秒ACT一镜到底任务还需读取 [act-one-take-checklist.md](references/act-one-take-checklist.md)，交付前逐项核对。

混合任务只指定一个主模板。辅模板只补充必要字段，不把两套完整提示词叠加。例如：

- 舞蹈一镜到底：舞蹈为主，一镜到底只补路线与接缝。
- 穿越机动作戏：FPV 为主，动作戏只补接触与反馈。
- 短剧追逐：短剧为主，动作戏只补起势—结果链。

## 标准编译流程

1. 写一句镜头命题：观众从知道/感到 A 变为 B，必须通过可见事件 C 完成。
2. 锁定 `MODEL_PROFILE`：`seedance-2.0`、`seedance-2.5` 或 `grok-imagine`，同时锁定 `ENTRY_PROFILE`：消费端、火山方舟 API、第三方入口或未指定；明确 T2V/I2V/R2V/编辑/延展、画幅、时长、参考职责和入口参数。火山方舟 API 还需先锁 `omni_reference_task_type`。
3. 建立资产账本与空间账本：人物、服装、伤妆、道具、场景、光线、声音的素材职责，以及人物左右前后、朝向、入口、出口、障碍、轴线和摄影机安全侧。
4. 建立因果状态账本：`初始状态→可见触发→有序动作→台词/物理变化→反应→可读终态`；逐人、逐关键道具写清始态、变化和终态，先修断链再写镜头。
5. 选择一种主编译模式：连贯多镜、真正连续长镜或对话关系。不得把多镜剪辑伪称真正一镜到底；口型、接触、身份或反应覆盖不足时主动放弃长镜。
6. 按用户与当前入口的时长组织闭合生成组；项目采用 15–20 秒分组时，只在完整台词、动作结果、到达、焦点交接或稳定姿态后切分。每组写明终态和上下游接口，不把本地分组习惯表述为官方时长限制。
7. 有台词时锁定说前—说时—说后、口型主镜、接收者反应和明确对话边界；第三人只在指定词、动作或声源触发后完成一次反应。
8. 将十类信息压缩编译进纯净提示词：目标剧情；主体锁定；空间站位；起幅；动作；镜头；台词；落点；光影质感；声音与禁止项；这些是信息槽，不要求写成十个标题。
9. 执行 [quality-gates.md](references/quality-gates.md)；每轮返修只改变一个失败变量。

## Grok输出切换

当目标为 Grok Imagine 时：

- 读取 [Grok Imagine视频适配器](references/grok-video-adapter.md)，按 T2V/I2V/R2V/Edit/Extend 选择提示词合同。
- 图生视频只写首帧之后的变化，不重复长篇外貌和场景描述；文生视频才完整描述主体和环境。
- 开头优先放主体、主要动作和一个主运镜；每镜只保留一个主动作和一个主运镜。
- 将同期声集中为 `Sound:` 句；对白保留原文、说话者和语言，生产说明与纯净Prompt分离。
- 需要分类案例时读取 [Grok Imagine视频Prompt库](references/grok-prompt-library.md)，按人物、动作、电影氛围、对白口播或产品广告选择，不把整库一次性加载。
- 需要进阶编译时读取 [Grok进阶提示词方法](references/grok-advanced-prompting.md)，只加载当前模式、镜头、声音、参考图或返修章节；需要批量案例时读取 [Grok扩展Prompt库](references/grok-prompt-library-extended.md)。
- Seedance→Grok转换只保留剧情功能、主体、空间、动作、镜头、声音和终态；删除镜号、资产编号、版本号、返修备注和“确保模型”等元指令。

## 强制规则

- 本技能的 Seedance 2.5 纯净提示词正文采用 5000 个 Unicode 字符的本地交付上限；这是本技能的防溢出规则，不得表述为官方接口硬上限。去除首尾空白后计数，正文内部的标点、空格和换行均计入，不得拆成多个提示词块规避。
- 火山方舟 API 官方建议中文 Prompt 尽量不超过 500 字、英文不超过 1000 词，以减少注意力分散；这是软建议，不得为了达标删改用户锁定的台词、身份、动作结果或参考职责。
- 任务锁定、参考映射、审查和下一步选项必须放在纯净提示词之外，不计入正文，也不得混入正文。
- 火山方舟 API 的画幅、总时长、分辨率、输出格式、帧率和声音开关属于请求参数，默认不重复写进 Prompt；用户原有的剧情时间戳、镜头持续时间和声画触发点不属于接口参数，仍可保留。
- 使用最小充分表达：只写会影响生成结果的信息。用户未提供且不影响一致性、空间或动作因果的外貌、服装细节、对手造型、精确尺寸、机位数值、道具数量和声音不得擅自补充；能继承的不重复，能不写则不写。
- 只写画面可见、声音可听或会直接改变动作的内容。
- 使用“原本/开始时”锁始态，“闻言/当……时”锁触发，“接着/随后”推进单向因果链，“与此同时”最多增加一个低优先级并行层，“说到‘……’时”锁词级反应，“最终/镜尾”锁停止状态。
- 动作使用“起始状态→发力/换重→路径→接触→反馈→结果→下一接口”。
- 摄影机必须有起点、相对位置、触发、路径、速度变化、焦点和停止构图。
- 用户、参考或项目已经锁定专业光学数值时，每个可见镜头写清焦段与 T 值，真正连续长镜保持同一组数值；手机实拍只写等效焦段与实际拍摄限制。自然遮挡可以重构构图，但不得把隐藏剪辑伪称真正连续长镜；伪一镜必须明确接缝合同。
- 只有用户或已验证案例明确采用横向拉丝时才加入；必须由镜内可见高亮光源或强掠射反光触发，颜色、高度、遮挡衰减和离场跟随光源，不遮住眼睛、嘴部、手部、接触点或关键屏幕信息。
- 台词逐字锁定；同期台词配置清楚口型主镜；VO 不要求口型；OS 的说话者留在画外。
- 镜尾明确写“台词已说完/等待回应/尚未回答/动作停稳”等边界，使当前节拍闭合；需要钩子或续拍时，只从明示终态与交接接口继续。只有关键台词同时承载移动、多人身份、道具、接触或第三人反应时才另做独立口型安全镜。
- 高情绪短台词必须先回答：人物想让关系方做什么、什么可见阻碍迫使她说、她用台词采取什么行动、说完如何不可逆地收尾。每镜只保留一个主情绪、一个主身体动作和一次情绪转折。
- 强信息后保留反应镜；长句、关键句和强情绪台词给 A 安全镜。
- 写实3D→Q版时，写实段承载口型和微表情；Q版只保留一个短促变形或符号，随后回到同一人物、服装、道具和空间，不用特效遮挡脸部或口型。
- 文件、屏幕、手机界面、招牌和字幕默认不生成可读文字；只有用户明确提供并要求呈现时才逐字锁定。
- 参考素材逐项声明职责，不写“全部参考所有内容”。
- 禁止项只留 3–8 个当前镜头的高风险项，禁止引入正文未出现的新对象。
- 不把“4K、电影级、丝滑、震撼、专业”当作动作或平台参数。
- 不虚构尚未开放的 API、入口参数、测试结果或生成成功率。
- 吸收新成功案例时只提炼可见机制，区分模型行为与剧本、美术、剪辑、资产或偶然因素；至少跨一个不同场景复验后，才把单案例信号提升为稳定规则。

## Grok专项硬规则

- `grok-t2v` 写完整镜头；`grok-i2v` 只写首帧之后的变化；`grok-r2v` 逐张声明参考图职责；`grok-edit` 只改一个变量；`grok-extend` 从实际尾帧继续。
- 前20–30个词优先放主体、主要动作和主运镜；这是实测排序建议，不当作固定字数限制。
- 一条Grok Prompt默认只有一个主动作和一个主运镜；复杂Seedance时间轴拆片或延展。
- 声音集中写入 `Sound:`；对白标注说话者、原文和语言；不把制作说明写成模型指令。
- 图生视频显式保持脸、发型、服装、构图、背景和关键道具；禁止项只写当前镜头的3–8个高风险项。
- 参考图生视频按官方入口使用 `<IMAGE_1>` 等映射；声音参考只在支持的 R2V 入口使用 `<AUDIO_0>` 等标记，不把第三方 `@image1` 语法混入 API Prompt。
- API能力与消费端能力分开：R2V最多7张参考图且最高720p；编辑输入最长8.7秒并继承原视频时长/画幅/分辨率；延展输入2–15秒、延展段2–10秒，具体入口上线情况仍需现场核验。
- Grok纯净Prompt与模型参数、参考职责、镜号、资产编号和返修说明分离；参数不能用“4K/电影级”等风格词替代。

## 输出合同

默认交付：

1. **任务锁定**：核心目标、目标模型/版本、模式、画幅、时长、资产、禁止越界。
2. **参考映射**：每个 `@图片/@视频/@音频/@白模` 的唯一职责；无素材时写“无”。
3. **生产结构**：复杂任务给时间轴、站位/路线或动作链；简单单镜可压缩。
4. **目标模型纯净提示词**：Seedance 2.5 或 Grok Imagine 的一段可直接复制成品，不混入解释；消费端设置或 API 请求参数单独列出。
5. **安全镜与单变量返修**：只针对高风险节点。
6. **生成后短审查**：人物、空间、动作、台词、声音、污染和越界。
7. **下一步**：给 2–4 个与当前成品直接相关的选项。

用户只要提示词时，直接给“纯净提示词＋一行短审查＋下一步选项”，不要强行输出全部生产说明。

## 审计

交付前人工读取 [quality-gates.md](references/quality-gates.md)。需要检查本地提示词文档时运行：

```bash
python3 scripts/audit_seedance25_prompt.py prompt.md --mode one-take
python3 scripts/audit_seedance25_prompt.py prompt.md --mode short-drama --strict
python3 scripts/audit_seedance25_prompt.py prompt.md --mode short-drama --entry volc-api
```

`--mode` 可选 `general`、`one-take`、`short-drama`、`action`、`dance`、`fpv`。脚本只检查结构与明显冲突，不能替代成片审查。

用户只要求诊断时，只报告最小失败层和最小修改量，不静默改写整篇；用户要求成品返修时再应用修改并复审。
