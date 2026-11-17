# 🦆 DuckSpace.org · 1-Click 3D MuJoCo Lab & `.ONNX` Hub for MicroDuck / Open Duck Mini

<p align="center">
  <a href="https://duckspace.org/?hf=HannesVonEssen/microduck-basketball">
    <img src="./media/duckspace_3d_basketball.gif" alt="Microduck blind 256-unit LSTM balancing on a 24 cm rolling basketball inside DuckSpace.org 50 Hz browser MuJoCo apartment" width="680" />
  </a>
</p>

<p align="center">
  <a href="https://duckspace.org"><img src="https://img.shields.io/badge/Launch_3D_Lab-DuckSpace.org-ff7a2f?style=for-the-badge" alt="Launch 3D Lab" /></a>
  <a href="https://duckspace.org/?hf=HannesVonEssen/microduck-basketball"><img src="https://img.shields.io/badge/%F0%9F%8F%80_Basketball_LSTM-1--Click_Demo-00aeec?style=for-the-badge" alt="1-Click Basketball LSTM" /></a>
  <a href="https://duckspace.org/?lang=zh"><img src="https://img.shields.io/badge/%E4%B8%AD%E6%96%87%E7%89%88-DuckSpace.org-fb7299?style=for-the-badge" alt="中文版" /></a>
  <a href="https://duckspace.org/?lang=ru"><img src="https://img.shields.io/badge/%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-DuckSpace.org-7c3aed?style=for-the-badge" alt="Русский" /></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-Apache_2.0-10b981?style=for-the-badge" alt="Apache 2.0" /></a>
</p>

<p align="center">
  <b>Languages:</b>
  <a href="#-中文说明-microduck--open-duck-mini-在线-3d-物理实验室">🇨🇳 中文说明</a> ·
  <a href="#-日本語ガイド-ブラウザで動く-50hz-mujoco-3d-実験室">🇯🇵 日本語</a> ·
  <a href="#-english-1-click-browser-mujoco-lab--onnx-showcase">🌍 English</a> ·
  <a href="#-на-русском-3d-полигон-mujoco-и-витрина-onnx">🇷🇺 На русском</a> ·
  <a href="#-add-a-1-click-3d-badge-to-your-repo">🏷️ Add 1-Click Badge to Your Repo</a>
</p>

---

## 🇨🇳 中文说明：MicroDuck / Open Duck Mini 在线 3D 物理实验室

👉 **国内直连免翻墙 · 浏览器一键直玩：[https://duckspace.org/?lang=zh](https://duckspace.org/?lang=zh)**  
🏀 **盲态 24cm 滚球平衡 LSTM 一键实测：[https://duckspace.org/?hf=HannesVonEssen/microduck-basketball&lang=zh](https://duckspace.org/?hf=HannesVonEssen/microduck-basketball&lang=zh)**

**DuckSpace.org** 是专为 **MicroDuck / Open Duck Mini (BDX) / XGO-Duck** 双足机器人打造的开源 `.ONNX` 动作策略广场与 **50Hz 浏览器端 MuJoCo WebAssembly** 真实物理测试间。无需安装 Python、Isaac Lab 或 mjlab，打开网页即可试跑（核心 `.onnx` 与实拍视频均托管于自有全球 CDN，中国大陆可直接流畅访问）。

### 核心亮点
* **一键直连任意 Hugging Face `.ONNX` 仓库 (`?hf=org/repo`)**：支持标准前馈 MLP (`[1, 61] -> [1, 14]`) 与 **循环神经网络 LSTM (`obs + h_in/c_in`)**，支持鼠标直接拖拽球体或机身施加真实 `xfrc_applied` 外力干扰测试抗推恢复！
* **多款主流硬件舵机配置切换（动作 / Movements）**：内置 **飞特舵机 Feetech HD-1910 (7.4V)**、**飞特金属齿 HL-2915 (12V)**、**Feetech STS3215**、**陆吾智能 Luwu XGO-Duck UNO Q** 以及官方 **Dynamixel XL330-M288** 参数与齿轮回差（Backlash）仿真，在烧录真机前保护塑料齿轮。
* **真实家庭障碍与自由滚动篮球**：支持 24cm 自由滚动 6-DOF 篮球 (`0.62 kg`, `condim = 6`)、最高 22mm 长毛地毯、拖鞋、移动扫地机器人、充电桩与互动橘猫。
* **AI 智能大脑（心智 / Mind）**：在线体验防跌落 SLAM 自主巡航、视觉语义探索、逗猫追踪、语音对话口型同步（DuckEcho）与低电量自动回充。
* **支持社区投稿 `.ONNX` 与「仿真 + 真机实拍」双视频对比**，内置中/英/俄自动互译。

---

## 🇯🇵 日本語ガイド：ブラウザで動く 50Hz MuJoCo 3D 実験室

👉 **インストール不要・ブラウザで今すぐ起動：[https://duckspace.org/?lang=en](https://duckspace.org/?lang=en)**  
🏀 **24cm バスケットボール盲目 LSTM バランスを 1 クリック体験：[https://duckspace.org/?hf=HannesVonEssen/microduck-basketball](https://duckspace.org/?hf=HannesVonEssen/microduck-basketball)**

**DuckSpace.org** は、**MicroDuck / Open Duck Mini (BDX)** 二足歩行ロボット向けの `.ONNX` 強化学習ポリシー共有ハブ＆ブラウザ完結型 **50Hz MuJoCo WebAssembly** 3D 物理シミュレータです（Isaac Lab / mjlab / Genesis / Eden 等で学習した `[1, 61] -> [1, 14]` `.onnx` モデルに対応）。

* **1 クリック `.ONNX` 起動 (`?hf=org/repo`)**：通常の MLP ポリシーに加え、隠れ状態を持つ **再帰型 LSTM (`h_in` / `c_in`)** や片足フラミンゴ立ち、ローラースケート、バックフリップにもネイティブ対応。マウスドラッグで直接ボールや胴体に外力（`xfrc_applied`）を加えて復帰性能を検証できます。
* **サーボ特性＆バックラッシュ比較（Movements）**：`Dynamixel XL330`、`Feetech HD-1910 / HL-2915 / STS3215`、`XGO-Duck UNO Q` のトルク・ギアガタつきを切り替え、カーペット（最大 22mm）やロボット掃除機、猫のいる部屋で実機投入前に安全テストが可能です。
* **自律 AI ブレイン＆音声対話（Mind）**：自律ナビゲーション、猫の追従、音声リップシンク対話（DuckEcho）、自動充電ドッキングをブラウザ上で試せます。

---

## 🌍 English: 1-Click Browser MuJoCo Lab & `.ONNX` Showcase

👉 **Launch Interactive 3D Lab: [https://duckspace.org](https://duckspace.org)**  
🏀 **Try Blind 24 cm Basketball LSTM in 1 Click: [https://duckspace.org/?hf=HannesVonEssen/microduck-basketball](https://duckspace.org/?hf=HannesVonEssen/microduck-basketball)**

**DuckSpace.org** is an open `.ONNX` skill showcase and **50 Hz MuJoCo WebAssembly** 3D apartment lab for **MicroDuck / Open Duck Mini (BDX)** bipedal robots. Test any reinforcement learning checkpoint directly in the browser with zero local setup.

### Key Capabilities
* **1-Click Hugging Face Deep-Links (`?hf=<org>/<repo>`)**: Load any compatible Hub `.onnx` policy directly into the 3D apartment (`https://duckspace.org/?hf=YOUR_NAME/YOUR_REPO`), supporting both feed-forward MLPs and **recurrent 3-input LSTMs (`obs + h_in/c_in`)**.
* **Honest 6-DOF Physics & Mouse Shoves (`Movements`)**: Includes a free-rolling 24 cm size-7 basketball (`0.62 kg`, `condim = 6`, `BAM XL330 M6` actuator physics + `20 ms` bus lag), 22 mm plush rugs, slippers, an autonomous Roomba, and a ginger cat. Click and drag the ball or robot torso live with your mouse (`xfrc_applied` spring-damper) to test push recovery!
* **Multi-Servo Hardware Garage**: Switch live between **Pollen Dynamixel XL330-M288**, **Feetech HD-1910 / HL-2915**, **Luwu XGO-Duck UNO Q**, and **Feetech STS3215** profiles with gear-backlash simulation.
* **Autonomous AI Brains & Voice (`Mind`)**: Explore SLAM navigation, pet companion tracking, live beak-synced voice chat (`DuckEcho`), and auto-docking behaviors, or upload your own `.onnx` + real hardware video!

---

## 🇷🇺 На русском: 3D-полигон MuJoCo и витрина `.ONNX`

👉 **Открыть витрину и 3D-комнату: [https://duckspace.org/?lang=ru](https://duckspace.org/?lang=ru)**  
🏀 **Слепой LSTM-баланс на мяче 24 см в 1 клик: [https://duckspace.org/?hf=HannesVonEssen/microduck-basketball&lang=ru](https://duckspace.org/?hf=HannesVonEssen/microduck-basketball&lang=ru)**

**DuckSpace.org** это интерактивная витрина `.ONNX`-навыков (с реальными видео живых сборок) и браузерная 3D-квартира на честной физике **MuJoCo WebAssembly 50 Гц** для робоуток **MicroDuck / Open Duck Mini**.

* **Раздел «Движения» (`Movements`)**: запуск любых `.onnx`-походок и трюков (MLP и рекуррентные **LSTM**, баланс на 6-DOF баскетбольном мяче 24 см, стойка фламинго на одной лапе, ролики, кувырки) с переключением сервоприводов (`XL330`, `Feetech HD-1910 / HL-2915 / STS3215`, `XGO-Duck UNO Q`), высоты ворса ковра и проверкой толчками мыши (`xfrc_applied`).
* **Раздел «Разум» (`Mind`)**: автономная навигация по комнате, реакция на кота и робот-пылесос, говорящий режим `DuckEcho` с синхронизацией клюва и возврат на зарядную док-станцию.
* **Прямые 1-клик ссылки `/?hf=org/repo` и загрузка своих моделей**: публикуйте свои `.onnx` и парные видео (3D-симуляция + живой робот).

---

## 🏷️ Add a 1-Click 3D Badge to Your Repo

Trained a Microduck / Open Duck `.onnx` policy on Hugging Face? Drop this Markdown badge into your GitHub or Hugging Face `README.md` so anyone can test your checkpoint live in our 3D MuJoCo room in 1 click:

[![Run in 3D on DuckSpace.org](https://img.shields.io/badge/%F0%9F%A6%86_Run_in_3D-DuckSpace.org-ff7a2f?style=for-the-badge)](https://duckspace.org/?hf=HannesVonEssen/microduck-basketball)

```markdown
[![Run in 3D on DuckSpace.org](https://img.shields.io/badge/%F0%9F%A6%86_Run_in_3D-DuckSpace.org-ff7a2f?style=for-the-badge)](https://duckspace.org/?hf=YOUR_ORG/YOUR_REPO)
```

---

## 📐 `.ONNX` Policy Tensor Specification (50 Hz)

Exported `.onnx` checkpoints use the standard MicroDuck `61D -> 14D` interface at **50 Hz** (`timestep = 0.005 s`, `decimation = 4`), with native support for both feed-forward MLP and recurrent LSTM state tensors:

| Tensor | Shape | Type | Description |
| :--- | :--- | :--- | :--- |
| **Input (`obs`)** | `[1, 61]` | `float32` | `[base_ang_vel(3), projected_gravity(3), joint_pos(14), joint_vel(14), last_action(14), command(13)]` |
| **Optional (`h_in`, `c_in`)** | `[L, 1, H]` | `float32` | Recurrent LSTM hidden & cell states carried across 50 Hz steps (e.g. `[1, 1, 256]`) |
| **Output (`act`)** | `[1, 14]` | `float32` | Target joint position offsets (`action_scale` applied at 50 Hz) |
| **Optional (`h_out`, `c_out`)** | `[L, 1, H]` | `float32` | Updated recurrent LSTM hidden & cell states |

### 14-DOF Joint Order
`left_hip_yaw`, `left_hip_roll`, `left_hip_pitch`, `left_knee`, `left_ankle`, `neck_pitch`, `head_pitch`, `head_yaw`, `head_roll`, `right_hip_yaw`, `right_hip_roll`, `right_hip_pitch`, `right_knee`, `right_ankle`

### Validate Your `.ONNX` Locally (MLP or LSTM)
```bash
pip install onnxruntime numpy
python3 examples/validate_onnx.py policies/hannes-basketball-lstm.onnx
python3 examples/validate_onnx.py policies/BEST_alpha_walking.onnx
```

---

## 📦 Reference `.ONNX` Policies in [`./policies`](./policies)

| File | Category | Architecture | Servo Profile | Description |
| :--- | :--- | :--- | :--- | :--- |
| [`hannes-basketball-lstm.onnx`](./policies/hannes-basketball-lstm.onnx) | Ball Balance | Recurrent `LSTM(256)` | `XL330` / `HD1910` | Blind balance & rolling walk on a 24 cm basketball (by Hannes von Essen, Apache-2.0) |
| [`BEST_alpha_walking.onnx`](./policies/BEST_alpha_walking.onnx) | Carpet Walk | MLP | `XL330` / `HD1910` | Baseline omnidirectional walking policy |
| [`rough-walk-g.onnx`](./policies/rough-walk-g.onnx) | Rough Terrain | MLP | `XL330` / `HD1910` | High-clearance rough terrain and thick rug walker |
| [`happy-hop.onnx`](./policies/happy-hop.onnx) | Hop / Jump | MLP (Episodic) | `XL330` | Happy Hop bipedal hopping gait with backlash randomization |
| [`kissqy-hd1910-roulade.onnx`](./policies/kissqy-hd1910-roulade.onnx) | Trick / Roll | MLP | `HD1910` | Forward somersault roll & recovery |
| [`kissqy-hd1910-ground-pick.onnx`](./policies/kissqy-hd1910-ground-pick.onnx) | Trick / Crouch | MLP | `HD1910` | Deep ground pick / bow maneuver |
| [`duckbuddy-walk.onnx`](./policies/duckbuddy-walk.onnx) | AI Mind Base | MLP | `HL2915` | Low-level locomotion controller for autonomous AI Mind |

---

## 🙏 Credits & Open-Source Ecosystem Attribution

* **Pollen Robotics & Hugging Face:** [pollen-robotics/microduck](https://github.com/pollen-robotics/microduck) & [pollen-robotics/microduck_rl](https://github.com/pollen-robotics/microduck_rl) (Apache License 2.0)
* **Blind Basketball LSTM Policy:** [HannesVonEssen/microduck-basketball](https://huggingface.co/HannesVonEssen/microduck-basketball) (Apache License 2.0)
* **Chinese Feetech HD-1910 Community Replica:** [fanhao375/microduck-replica](https://github.com/fanhao375/microduck-replica)
* **R17 Firmware & Single-Leg Balance:** [kissqy/Microduck-kissqy](https://github.com/kissqy/Microduck-kissqy)
* **XGO-Duck UNO Q Hardware Platform:** [LuwuDynamics/xgoduck_hardware](https://github.com/LuwuDynamics/xgoduck_hardware)
* **DuckBuddy Voice + Vision AI Companion:** [Animan-AI/DuckBuddy](https://github.com/Animan-AI/DuckBuddy)
