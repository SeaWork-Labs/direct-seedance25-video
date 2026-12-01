<!-- 分片 2/2；源文件：grok-prompt-library-extended.md -->
```text
A contemporary dancer lowers from standing to one knee in a single controlled movement and holds the final shape. The camera tilts down slightly and stops. The loose fabric follows the descent while the studio floor remains clean. Sound: one soft foot contact, breath, quiet studio room tone. End on the held pose. No extra dancers, no dramatic smoke, no subtitles.
```

### N5｜音乐节拍反应｜I2V

```text
The performer hears one strong beat, lifts the chin once, and holds a confident pose. Camera not moving. A narrow light sweep crosses the background without changing the face or costume. Sound: one crisp beat and faint room ambience, no lyrics. Keep the identity, outfit, composition, and body proportions unchanged. No extra movement, no text, no morphing.
```

## 10｜巨物尺度、科幻与新中式未来

### O1｜新中式巨构门楼｜T2V

```text
A tiny human figure stands on a bright stone terrace before an immense new-Chinese monumental gate with layered roofs and clean bronze structural details. The camera slowly pulls back and rises to reveal the extreme scale difference. Clouds drift behind the architecture. Sound: low wind, distant bronze resonance, no music. End with the person as a small point in the lower foreground. No modern signage, no smoke, no extra vehicles.
```

### O2｜星际工业平台｜T2V

```text
A lone worker stands in the foreground as a colossal orbital industrial platform rotates slowly above the planet. The camera pulls back from the worker to reveal the platform's massive scale. Clean white structural lights move along the hull. Sound: low mechanical vibration, radio static far away, no music. End with the worker occupying less than one percent of the frame. No explosions, no readable text, no debris cloud.
```

### O3｜外星巨兽远景｜T2V

```text
A tiny human silhouette crosses a bright salt plain while an enormous alien creature rises far behind the horizon. The camera slowly pans from the human to the creature and holds. The creature's shadow moves across the plain without dust obscuring the frame. Sound: low distant call, wind across the salt, one footstep. End with the scale contrast clearly readable. No gore, no extra creatures, no text.
```

### O4｜中式未来城市天门｜T2V

```text
A tiny traveler walks beneath a colossal elevated city gate combining traditional rooflines with clean future transit structures. The camera tracks backward and rises slightly, keeping the traveler at the bottom of the frame. Soft blue daylight separates the warm architecture from the cool sky. Sound: distant transit hum, light wind, one footstep. End on the full gate. No advertisements, no readable signs, no crowd.
```

### O5｜重工业巨型机械臂｜I2V

```text
The small worker in the source image looks up as one colossal mechanical arm moves slowly above the clean industrial yard. The camera tilts upward once and holds on the worker and arm in the same frame. Controlled work lights travel across the metal surface. Sound: deep motor hum, one hydraulic release, distant workshop ambience. Keep the worker, outfit, yard, and color separation unchanged. No sparks, no smoke, no text.
```

## 快速选用表

| 用户目标 | 优先读取 |
|---|---|
| 角色微表情、女频情绪、短台词 | L1–L5 + `grok-advanced-prompting.md`第5节 |
| 单镜动作、追逐、兵器 | K1–K5 + `grok-advanced-prompting.md`第3/4节 |
| 参考人物、服装、场景、产品 | I1–I5 + `grok-advanced-prompting.md`第7节 |
| 手机实拍、口播、UGC | H1–H5 + `grok-advanced-prompting.md`第9节 |
| 产品广告、材质、Logo稳定 | J1–J5 + `grok-advanced-prompting.md`第8节 |
| 续拍和定向编辑 | M1–M5 + `grok-advanced-prompting.md`第10节 |
| 巨构、星际、人与巨物 | O1–O5 + `grok-advanced-prompting.md`第3节 |

## 使用后审查

- 主体是否在前20–30个词内出现。
- 是否只有一个主要动作和一个主运镜。
- 声音是否写成具体声源，而不是抽象氛围。
- I2V是否避免重复首帧；R2V是否声明每张图职责。
- Edit是否只改一个变量；Extend是否从真实尾帧继续。
- 画面是否干净：没有随机字幕、Logo、脏点、无关粒子和新增人物。
