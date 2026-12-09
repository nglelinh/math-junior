---
layout: post
title: "Tổng và hiệu của hai vector"
chapter: '37'
order: 2
lang: vi
categories:
- chapter37
lesson_type: required
excerpt: "Quy tắc ba điểm (nối đuôi), quy tắc hình bình hành, tính chất phép cộng, vector đối và quy tắc hiệu hai vector."
---

Đi bộ $3\text{ km}$ về hướng Đông rồi rẽ $4\text{ km}$ về hướng Bắc, bạn không cách điểm xuất phát $7\text{ km}$ mà chỉ cách $5\text{ km}$ theo đường chim bay! Cộng hai vector dịch chuyển không phải là cộng độ dài thông thường mà là **nối đuôi hai mũi tên** — hoặc dùng **quy tắc hình bình hành** khi hai lực kéo cùng tác dụng vào một vật.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- cộng hai vector bằng **quy tắc ba điểm** ($\overrightarrow{AB} + \overrightarrow{BC} = \overrightarrow{AC}$) và **quy tắc hình bình hành**;
- nhận biết **vector đối** ($-\vec{a}$) và vận dụng **quy tắc hiệu** ($\overrightarrow{OB} - \overrightarrow{OA} = \overrightarrow{AB}$);
- rút gọn biểu thức vector và tính độ dài hợp lực trong các bài toán vật lí.

</div>

## Tổng hai vector

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Quy tắc ba điểm và hình bình hành).**
1. **Quy tắc ba điểm (nối đuôi):** Với ba điểm $A, B, C$ bất kì:
   $$\overrightarrow{AB} + \overrightarrow{BC} = \overrightarrow{AC}.$$
2. **Quy tắc hình bình hành:** Nếu $ABCD$ là hình bình hành thì:
   $$\overrightarrow{AB} + \overrightarrow{AD} = \overrightarrow{AC}.$$
</div>

## Vector đối và hiệu hai vector

Vector có cùng độ dài và **ngược hướng** với $\vec{a}$ gọi là **vector đối** của $\vec{a}$, kí hiệu $-\vec{a}$ (với $\overrightarrow{AB}$, vector đối là $\overrightarrow{BA}$).

<div class="textbook-theorem" markdown="1">
**Quy tắc 2 (Quy tắc hiệu chung gốc).** Với ba điểm $O, A, B$ bất kì:

$$\overrightarrow{OB} - \overrightarrow{OA} = \overrightarrow{AB} \quad (\text{chú ý đảo thứ tự: đi từ điểm sau } A \text{ tới } B!).$$
</div>

- Nếu $I$ là **trung điểm** của đoạn $AB$ thì $\overrightarrow{IA} + \overrightarrow{IB} = \vec{0}$.
- Nếu $G$ là **trọng tâm** của $\triangle ABC$ thì $\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} = \vec{0}$.

## Minh hoạ: Kéo thả cộng hai vector

Hãy kéo đầu mũi tên của $\vec{u}$ (xanh dương) và $\vec{v}$ (xanh lục) để quan sát hợp vector $\vec{u} + \vec{v}$ (màu đỏ) tạo thành đường chéo của hình bình hành:

{% include interactive-frame.html path="interactives/chapter37/vector-playground.html" title="Minh hoạ: Cộng vectơ theo quy tắc hình bình hành" description="Kéo thả hai vectơ u, v để quan sát tổng u + v và tích vô hướng u · v." height="450px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Rút gọn biểu thức: $\overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CD}$.

<details>
<summary>Đáp án</summary>

$(\overrightarrow{AB} + \overrightarrow{BC}) + \overrightarrow{CD} = \overrightarrow{AC} + \overrightarrow{CD} = \overrightarrow{AD}$.

</details>

**Bài tập 2 (Thông hiểu).** Cho $4$ điểm $A, B, C, D$ bất kì. Chứng minh: $\overrightarrow{AB} + \overrightarrow{CD} = \overrightarrow{AD} + \overrightarrow{CB}$.

<details>
<summary>Đáp án</summary>

Chuyển vế hoặc dùng quy tắc hiệu:
$\overrightarrow{AB} - \overrightarrow{AD} = \overrightarrow{DB}$, và $\overrightarrow{CB} - \overrightarrow{CD} = \overrightarrow{DB}$.
Vì $\overrightarrow{AB} - \overrightarrow{AD} = \overrightarrow{CB} - \overrightarrow{CD}$, chuyển vế suy ra $\overrightarrow{AB} + \overrightarrow{CD} = \overrightarrow{AD} + \overrightarrow{CB}$.

</details>

**Bài tập 3 (Vận dụng).** Hai lực $\vec{F}_1, \vec{F}_2$ cùng tác dụng vào một chất điểm $O$, có cường độ đều bằng $30\text{ N}$ và hợp với nhau một góc $60^\circ$. Tính cường độ của hợp lực $\vec{F} = \vec{F}_1 + \vec{F}_2$.

<details>
<summary>Đáp án</summary>

Dựng hình bình hành $OACB$ với $\overrightarrow{OA} = \vec{F}_1, \overrightarrow{OB} = \vec{F}_2$. Vì $OA = OB = 30$ và $\widehat{AOB} = 60^\circ$ nên $OACB$ là hình thoi, $\triangle OAB$ là tam giác đều cạnh $30$.
Đường chéo $OC = 2 \cdot \dfrac{30\sqrt{3}}{2} = 30\sqrt{3} \approx 51{,}96\text{ N}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Nối đuôi:** $\overrightarrow{AB} + \overrightarrow{BC} = \overrightarrow{AC}$.
- **Chung gốc trừ:** $\overrightarrow{OB} - \overrightarrow{OA} = \overrightarrow{AB}$.
- **Hình bình hành:** $\overrightarrow{AB} + \overrightarrow{AD} = \overrightarrow{AC}$.
</div>
