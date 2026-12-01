<!-- 分片 1/2；源文件：grok-prompt-library-extended.md -->
# Grok Imagine 扩展Prompt库

## 目录

1. 镜头运动与构图
2. 环境物理与氛围
3. 手机实拍与UGC
4. 多参考图与角色一致性
5. 产品广告与商业展示
6. 动作、武打与追逐
7. 女频情绪与关系短剧
8. 编辑、延展与连续性
9. 舞蹈、音乐与节拍
10. 巨物尺度、科幻与新中式未来

本库在基础30条之外新增50条，按任务读取5条左右。Prompt默认英文，用户锁定台词不翻译；所有`Sound:`、`Keep`和`No`均为清晰组织方式，不是官方强制语法。

## 1｜镜头运动与构图

### F1｜栏杆前景揭示｜T2V

```text
A woman waits beneath a station canopy behind a wet metal railing. The camera slowly pushes through the foreground railing until her face becomes clear. Pale morning light stays soft and the platform remains empty. Sound: distant train brakes, light rain, quiet station ambience. End on a clean medium close-up. No readable signs, no extra people, no subtitles.
```

### F2｜前景到背景焦点转移｜I2V

```text
The camera holds still as focus shifts from a single flower in the foreground to the woman standing by the window. She turns her eyes toward the flower without moving her head. Soft daylight remains unchanged. Sound: quiet room tone and a faint curtain movement. Keep her face, outfit, furniture, composition, and background unchanged. No text, no extra objects.
```

### F3｜俯拍下降到人物｜T2V

```text
From directly above, a lone man stands at the center of a clean geometric courtyard. The camera slowly descends and tilts from the pattern of the ground to his face. A long shadow moves across the paving as the light shifts slightly. Sound: distant wind and one restrained footstep. End in a high-angle medium shot. No crowd, no text, no camera shake.
```

### F4｜低角度巨物揭示｜T2V

```text
A tiny human figure stands at the base of a colossal white stone gate. The low-angle camera tilts upward and slowly pulls back, revealing the full height of the gate and the small figure below. Thin clouds move behind the architecture. Sound: low wind and distant stone resonance. End with the figure occupying less than one percent of the frame. No modern signs, no extra vehicles, no smoke.
```

### F5｜后退跟拍入长廊｜T2V

```text
A woman walks slowly toward the camera through a long sunlit corridor, keeping her eyes forward. The camera tracks backward at the same pace and stops as she reaches the center of the frame. Reflected light moves across the polished floor. Sound: measured footsteps and quiet interior ambience, no music. End on a balanced symmetrical composition. No extra people, no readable text, no cuts.
```

## 2｜环境物理与氛围

### G1｜雨打玻璃｜I2V

```text
Rain begins to slide down the window while the subject remains still beside it. Camera not moving. Only the curtain edge and a few hair strands move in the soft draft; the face, outfit, and room stay stable. Sound: rain on glass, quiet breathing, low room tone, no music. Keep the original composition and lighting unchanged. No lightning, no text, no extra people.
```

### G2｜草地风向｜T2V

```text
A young woman stands still in a clean field of tall grass and slowly turns her head toward the wind. The camera makes a gentle side-tracking move. The grass bends in one consistent direction and her coat hem follows the same wind. Sound: soft wind through grass and one distant bird. End with her looking toward the horizon. No dust, no extra figures, no text.
```

### G3｜厨房蒸汽｜I2V

```text
Steam rises from the bowl on the table while the chef places one spoon beside it. The camera makes a slow push-in toward the bowl and stops. Warm practical light remains clean across the counter. Sound: gentle simmering, one ceramic tap, quiet kitchen ambience. Keep the bowl shape, hands, counter, and composition unchanged. No extra utensils, no readable labels, no smoke.
```

### G4｜雪中停步｜T2V

```text
A lone traveler takes one step through fresh snow and stops beneath a dark pine tree. The camera tracks slightly forward and holds. Snow falls in sparse clean flakes while the coat fabric responds to the cold wind. Sound: one footstep compressing snow, light wind, distant forest ambience. End with the traveler looking toward the white valley. No blizzard, no extra people, no text.
```

### G5｜水面倒影｜T2V

```text
A woman walks to the edge of a perfectly still reflecting pool and stops. The camera slowly pans from her reflection to her real figure. One small ripple expands from her final footstep while the surrounding architecture stays clear. Sound: one footstep, a soft water ripple, distant bells. End with the reflection and subject aligned. No dirty water, no extra objects, no subtitles.
```

## 3｜手机实拍与UGC

### H1｜卧室报平安｜T2V

```text
A young woman records a direct-to-camera message on a phone in a clean bedroom. She adjusts the phone once, looks into the lens, and says in natural Mandarin: "我已经到家了。" Handheld phone framing, mostly stable, natural breathing movement. Sound: clear close voice, quiet room tone, faint fabric movement. No beauty filter, no subtitles, no extra people.
```

### H2｜街头边走边说｜T2V

```text
A young man walks three steps along a quiet sidewalk while recording a phone message to camera. He glances once toward the street and says in natural Mandarin: "我马上回来。" The camera follows at arm's length with small natural handheld movement. Sound: clear voice, two footsteps, distant traffic, no music. End with him looking into the lens. No face filter, no subtitles, no sudden shake.
```

### H3｜镜前试衣反馈｜I2V

```text
The woman in the source image turns once in front of the mirror and gives a small approving nod. The phone camera remains mostly stable with a slight natural hand movement. Soft bedroom light stays unchanged. Sound: quiet room tone and faint fabric movement. Keep her face, body proportions, outfit structure, mirror, and background unchanged. No beauty filter, no extra reflection, no text.
```

### H4｜后台快速口播｜T2V

```text
A young performer stands just outside a clean backstage doorway and speaks directly to a phone camera: "准备好了吗？" She leans slightly toward the lens, then holds still. Close handheld framing, mostly stable, practical backstage light. Sound: clear voice, distant muffled crowd, one fabric movement, no music. End on her direct eye contact. No subtitles, no extra people entering frame.
```

### H5｜产品UGC推荐｜T2V

```text
A woman holds a small skincare bottle beside her face and says in natural Mandarin: "我每天只用这一支。" The phone camera makes a subtle push-in while keeping both her eyes and the bottle readable. Soft clean bathroom light, no beauty filter. Sound: clear close voice and quiet room tone. Keep the bottle shape and label placement unchanged. No extra hands, no subtitles, no logo changes.
```

## 4｜多参考图与角色一致性

### I1｜角色、服装、场景组合｜R2V

```text
<IMAGE_1> = the character's face and identity. <IMAGE_2> = the approved dark-blue coat. <IMAGE_3> = the stone train platform. The character from <IMAGE_1> wears the coat from <IMAGE_2> and walks three steps across the platform from <IMAGE_3>. The camera tracks backward once. Sound: footsteps, distant train brakes, light wind. Preserve each reference responsibility. No extra characters, no text, no clothing changes.
```

### I2｜双角色关系镜头｜R2V

```text
<IMAGE_1> = the woman, <IMAGE_2> = the man, and <IMAGE_3> = the quiet dining room. The woman from <IMAGE_1> places one glass on the table while the man from <IMAGE_2> watches silently. The camera slowly pushes in toward the space between them. Sound: glass on wood, quiet breathing, low room tone. Preserve both identities and the room layout. No extra dialogue, no new people, no subtitles.
```

### I3｜角色与车辆｜R2V

```text
<IMAGE_1> = the courier's identity and outfit. <IMAGE_2> = the approved black motorcycle. The courier from <IMAGE_1> sits on the motorcycle from <IMAGE_2> and turns the handlebar once. The camera makes a controlled side-tracking move. Sound: one engine ignition, coat fabric, distant rain. Preserve the face, outfit, motorcycle shape, and wet street. No helmet change, no extra vehicles, no text.
```

### I4｜产品与空间｜R2V

```text
<IMAGE_1> = the glass perfume bottle. <IMAGE_2> = the clean marble vanity. The bottle from <IMAGE_1> remains centered on the vanity from <IMAGE_2> while the camera makes a slow 20-degree orbit. One narrow reflection travels across the glass. Sound: one delicate glass chime and quiet studio ambience. Preserve the bottle shape, cap, label placement, and vanity structure. No new text, no extra products, no morphing.
```

### I5｜人物与预设声音｜R2V API

```text
<IMAGE_1> = the speaker's identity. <AUDIO_0> = the approved preset voice. The person from <IMAGE_1> looks into the camera and says in natural Mandarin: "我们现在开始。" The camera slowly pushes in and holds on the eyes. Sound: clear voice from <AUDIO_0>, quiet room tone, no extra dialogue, no music. Preserve the face, hairstyle, outfit, and background. No subtitles, no mouth distortion.
```

## 5｜产品广告与商业展示

### J1｜高级手表微距｜I2V

```text
The watch remains centered while the camera performs a slow macro push-in toward the dial. A narrow reflection moves once across the bezel and the second hand advances one tick. Sound: one precise mechanical tick, quiet studio room tone, no music. Keep the case, dial layout, hands, metal texture, and label placement unchanged. End with the dial filling the frame. No extra hands, no new text, no morphing.
```

### J2｜香水瓶旋转｜I2V

```text
The perfume bottle rotates slowly less than 30 degrees on the clean pedestal. The camera remains fixed while a warm light sweep travels across the glass. Sound: one soft glass chime and faint studio ambience, no music. Keep the bottle shape, cap, liquid color, label placement, reflections, and background unchanged. End with the front label facing camera. No new text, no extra bottles, no smoke.
```

### J3｜跑鞋落地｜T2V

```text
A single running shoe drops onto a clean concrete surface and settles upright. The camera makes a short low-angle push-in toward the sole. A small controlled puff of air moves the laces, without dust covering the product. Sound: one rubber impact and a soft lace movement, no music. End with the shoe stable in a hero frame. No extra shoes, no unreadable label, no debris.
```

### J4｜饮料冷凝水｜I2V

```text
One condensation droplet slides down the chilled bottle while the camera slowly orbits from left to right. Cool studio light stays clean and a single controlled highlight follows the curve of the bottle. Sound: faint fizz, one droplet, quiet studio ambience, no music. Keep the bottle shape, label placement, cap, and background unchanged. No new text, no extra products, no morphing.
```

### J5｜汽车内饰展示｜T2V

```text
The camera slowly tracks across the front console of a clean luxury car and stops on the steering wheel stitching. A narrow daylight reflection moves across the leather surface. Sound: quiet cabin tone and one soft control click. End with the stitching sharply in focus. No driver, no readable dashboard text, no reflections of a crew, no camera shake.
```

## 6｜动作、武打与追逐

### K1｜格挡停势｜I2V

```text
The fighter raises one forearm to block a single incoming strike and settles into a stable guard. The camera makes a short controlled push-in toward the contact point. The coat hem reacts to the impact and the feet remain planted. Sound: one impact, one sharp breath, low room ambience. Keep the face, costume, body proportions, and background unchanged. No extra weapons, no duplicated limbs, no blood.
```

### K2｜雨中急停｜T2V

```text
A courier runs three steps across a wet alley and stops before the closed gate. The camera tracks backward at the same pace and settles into a medium-wide frame. Water splashes under the final footstep and the jacket hem swings forward. Sound: three footsteps, wet impact, rain and distant traffic, no music. End with the courier facing the gate. No cuts, no extra people, no text.
```

### K3｜翻越栏杆｜I2V

```text
The runner places both hands on the low railing, vaults over it once, and lands on the other side. The camera follows in one smooth side-tracking move. The shirt fabric and shoes react to the landing while the background remains stable. Sound: hands on metal, one landing impact, quiet street ambience. Keep the identity, clothing, railing, and composition unchanged. No duplicated limbs, no extra runners, no text.
```

### K4｜拔刀后停住｜T2V

```text
A swordsman draws one blade in a single fast motion and stops in a balanced guard position. The camera pushes in toward the hands and blade, then holds. The coat hem reacts to the movement and a clean breeze crosses the floor. Sound: metal leaving the sheath, one footstep, low wind, no music. End on the stable guard. No second weapon, no sparks, no text.
```

### K5｜门后退避｜T2V

```text
A woman pulls open an old wooden door and steps backward once as it strikes the wall. The camera tracks slightly left with her movement and stops when the dark doorway fills the frame. The hanging cloth swings from the impact. Sound: hinge creak, door impact, quiet hallway ambience. End with her holding the edge of the door. No cuts, no new characters, no subtitles.
```

## 7｜女频情绪与关系短剧

### L1｜想挽留但不说｜I2V

```text
The woman watches the person off camera reach for the door, inhales once, and releases her hand from the table edge. The camera slowly pushes in toward her eyes. Her expression stays controlled, but her fingers remain tense. Sound: one breath, distant door hinge, quiet room tone. Keep her face, outfit, furniture, and composition unchanged. No tears, no extra dialogue, no subtitles.
```

### L2｜道歉后等待｜T2V

```text
A young man says in natural Mandarin: "对不起。" He lowers his hands and waits for the woman's response across the room. The camera holds a static medium two-shot, then makes a tiny push-in toward the silence between them. Sound: clear voice, quiet room tone, no music. End with the woman looking away. No extra dialogue, no subtitles, no camera shake.
```

### L3｜嫉妒后克制｜I2V

```text
The woman sees the unseen person smile at someone else, tightens her grip on the glass, then places it down carefully. The camera makes a slow push-in toward her hand and face. Warm light remains unchanged. Sound: glass touching wood, controlled breathing, distant conversation, no music. Keep her identity, outfit, table, and background unchanged. No shouting, no tears, no subtitles.
```

### L4｜背叛后的冷静告别｜T2V

```text
The woman looks directly at the man and says in natural Mandarin: "我们到此为止。" She removes one ring from her finger and places it on the table. The camera slowly pushes in toward the ring. Sound: clear voice, one metal tap, quiet room tone, no music. End with her hand leaving the frame. No extra dialogue, no tears, no subtitles.
```

### L5｜久别重逢停顿｜T2V

```text
The woman and man stop three steps apart in a quiet station entrance and look at each other without speaking. The camera slowly tracks forward until the space between them narrows. A soft breeze moves their coats in the same direction. Sound: distant station ambience, two breaths, no music. End on their still eye contact. No hug, no extra people, no subtitles.
```

## 8｜编辑、延展与连续性

### M1｜延展：继续开门｜EXTEND

```text
Continue from the actual last frame. The woman is still holding the half-open door with her right hand and facing the dark room. She opens it one more step and looks inside. Preserve her hand position, gaze direction, camera height, warm side light, hallway composition, and rain sound. End with the doorway fully open. No new characters, no cuts, no subtitles.
```

### M2｜延展：镜头转向接收者｜EXTEND

```text
Continue from the actual last frame. Preserve the man's seated posture, the woman's position in the foreground, the camera height, and the quiet room tone. The camera slowly pans from the man's face to the woman's silent reaction. End with both faces readable in a balanced two-shot. No new dialogue, no new furniture, no sudden zoom, no subtitles.
```

### M3｜编辑：增加一条项链｜EDIT

```text
Change only the woman's necklace to a small silver pendant. Keep the face, hair, outfit, body proportions, action, camera movement, lighting, background, duration, aspect ratio, resolution, and audio unchanged. No other changes.
```

### M4｜编辑：更换衣服颜色｜EDIT

```text
Change only the coat color from dark blue to deep burgundy. Keep the face, hairstyle, garment structure, body proportions, action, camera movement, lighting, background, duration, aspect ratio, resolution, and audio unchanged. No pattern change, no new accessories, no other edits.
```

### M5｜编辑：移除一个桌面物件｜EDIT

```text
Remove only the small glass from the right side of the table. Keep the people, hand positions, dialogue, camera movement, lighting, table surface, background, duration, aspect ratio, resolution, and audio unchanged. No new objects, no texture changes, no other edits.
```

## 9｜舞蹈、音乐与节拍

### N1｜水袖转身｜I2V

```text
The dancer performs one slow turn to the left and lets the long sleeves follow the rotation. The camera makes a gentle half-orbit and stops when she faces the lens again. The floor and background remain clean and stable. Sound: one soft drum pulse and controlled fabric movement, no crowd noise. Keep the face, costume, body proportions, and lighting unchanged. No extra dancers, no text.
```

### N2｜街舞定点｜T2V

```text
A solo dancer takes two precise side steps and stops in a strong final pose. The camera tracks sideways with the movement and holds on the full body. The jacket hem reacts to the footwork. Sound: two beat hits, shoe friction, low bass, no vocals. End on the clean final pose. No extra dancers, no limb duplication, no camera shake.
```

### N3｜双人同步转身｜R2V

```text
<IMAGE_1> = dancer one and <IMAGE_2> = dancer two. Both dancers take one synchronized step toward camera and turn their shoulders in the same direction. The camera slowly pushes in while keeping both bodies fully visible. Sound: one clear beat, two foot impacts, restrained fabric movement. Preserve both identities and outfits. No extra dancers, no contact changes, no text.
```

### N4｜现代舞落地｜T2V

