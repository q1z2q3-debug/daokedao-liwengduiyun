# 润泽说 道可道之笠翁对韵

全卷九十课（001–090）已上线，安卓安装包 v0.29.1 已随卷发行。

蒙学读本：清·李渔《笠翁对韵》，三十韵，按通行本实有段数排课（二至四段不等），一段一课，全卷九十课。

- 在线阅读：https://q1z2q3-debug.github.io/daokedao-liwengduiyun/
- 课次表：https://q1z2q3-debug.github.io/daokedao-liwengduiyun/课次表.html
- 安卓安装包：https://q1z2q3-debug.github.io/daokedao-liwengduiyun/dl/daokedao-liwengduiyun-v0.29.1.apk

## 体例

与《声律启蒙》同一管线：每课一幅六格对图（左为上句、右为下句，中缝即「对」）＋拼音声调线谱（五条横线为五度高低，红线为字调走向）＋儿童版（这一段在说什么／做三件事／认三个字）＋家长版（为什么这一段／对仗拆解／韵部与平仄／三个词／四问）＋男女对读朗诵音轨（报题一遍，一组一段，男声上句、女声下句）。

## 结构

- `scripts/outline.py`　全卷三十韵九十课课次骨架
- `scripts/data_*.py`　课页内容源（唯一内容源）
- `scripts/dui_paint.py`　Pillow 分层作对图
- `scripts/assemble.py`　音轨装配（切静默、段间节奏、响度统一）
- `scripts/build_liyun.py`　装配器，产出 `docs/lessonNNN.html`、`docs/index.html`、`docs/课次表.html`、`docs/fig/线谱-NNN.svg`
- `docs/`　Pages 站点（main 分支 /docs）

## 构建

```
python3 scripts/dui_paint.py
python3 scripts/build_liyun.py
```

## 底本与许可

底本：清·李渔《笠翁对韵》，按平水韵三十韵分卷，参校通行本。正文 CC BY-NC-SA 4.0，`scripts/` 走 MIT。
