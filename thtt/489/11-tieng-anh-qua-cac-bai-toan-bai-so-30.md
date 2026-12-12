---
layout: thtt_article
title: "Tiếng Anh qua các bài toán – Bài số 30 & Bài dịch số 26"
slug: 11-tieng-anh-qua-cac-bai-toan-bai-so-30
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lân, Hồ Hải"
issue: 489
month: "03"
year: 2018
magazine_pages: "35"
pages: [37]
lang: vi
permalink: /thtt/489/11-tieng-anh-qua-cac-bai-toan-bai-so-30/
---

## Bài số 30

**Problem.** Given a cylinder with the height $2$ and the radius of the bases $1$. Let $AB$ and $CD$ are two diameters on the bases which are perpendicular to each other. Compute the angle between the lines through $AC$ and $BD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/489/figures/hinh-11-01.svg' | relative_url }}" alt="Hình trụ với hai đường kính đáy vuông góc AB và CD">
</figure>

**Solution.** We choose the coordinates as in the picture. Then we have $A(0; -1; 0)$, $B(0; 1; 0)$, $C(1; 0; 2)$, and $D(-1; 0; 2)$. Then $\overrightarrow{AC} = (1; 1; 2)$, $\overrightarrow{DB} = (1; 1; -2)$. Let $\alpha$ be the angle between $\overrightarrow{AC}, \overrightarrow{BD}$. Then

$$\cos\alpha = \frac{\overrightarrow{AC} \cdot \overrightarrow{BD}}{|\overrightarrow{AC}| \cdot |\overrightarrow{BD}|} = -\frac{1}{3}.$$

Hence $\alpha = \arccos\left(-\dfrac{1}{3}\right) \approx 109.5^\circ$. Therefore the angle between the lines through $AC$ and $BD$ is $180^\circ - \arccos\left(-\dfrac{1}{3}\right) \approx 70.5^\circ$.

**Remark.** The angle between two lines is between $0^\circ$ and $90^\circ$. The angle between two vectors is between $0^\circ$ and $180^\circ$.

**Từ vựng:**
- *Cylinder*: hình trụ
- *Base (of cylinder)*: mặt đáy (của hình trụ)

*Translated by Nguyen Phu Hoang Lan (College of Science – Vietnam National University, Hanoi).*

## Bài dịch số 26

**Bài toán.** Chứng minh rằng đồ thị của hàm bậc ba $f(x) = ax^3 + bx^2 + cx + d$ ($*$) với $a \neq 0$ luôn có tâm đối xứng.

**Lời giải.** Đầu tiên, ta thấy hàm số $g(x) = ax^3 + cx$ là hàm số lẻ nên đồ thị $(C_1)$ của nó nhận gốc tọa độ làm tâm đối xứng. Đồ thị $(C_2)$ của hàm $h(x) = ax^3 + cx + d$ nhận được từ $(C_1)$ bằng cách tịnh tiến lên trên hoặc xuống dưới $d$ đơn vị tùy thuộc dấu của $d$, do đó $(C_2)$ cũng có tâm đối xứng.

Bây giờ ta thực hiện phép đổi biến để làm triệt tiêu số hạng $bx^2$ trong $(*)$ (đổi biến nghĩa là tịnh tiến đồ thị sang trái hoặc sang phải). Cụ thể, ta có $a(x + r)^3 + b(x + r)^2 + \dots = ax^3 + (3ar + b)x^2 + \dots$. Chọn $r = -\dfrac{b}{3a}$ thì thu gọn được $f(x)$ về dạng $h(x) = a'x^3 + c'x + d'$. Do đó đồ thị hàm số $f(x) = ax^3 + bx^2 + cx + d$ ($a \neq 0$) luôn có tâm đối xứng. $\square$

*Lưu ý:* Bằng phương pháp này, ta có thể tìm được tọa độ tâm đối xứng của đồ thị hàm bậc ba. *(Tuyên dương các bạn có bài dịch tốt từ Hưng Yên, Thừa Thiên Huế, Bến Tre — Hồ Hải, Hà Nội).*
