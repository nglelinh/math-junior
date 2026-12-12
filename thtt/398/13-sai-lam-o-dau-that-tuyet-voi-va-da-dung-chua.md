---
layout: thtt_article
title: "Giải đáp bài «Thật tuyệt vời!» & Đã đúng chưa?"
slug: "13-sai-lam-o-dau-that-tuyet-voi-va-da-dung-chua"
section: "Sai lầm ở đâu?"
author: "Ngọc Hiển, Thân Văn Dự"
issue: 398
month: "08"
year: 2010
magazine_pages: "30"
pages: "30"
lang: vi
permalink: /thtt/398/13-sai-lam-o-dau-that-tuyet-voi-va-da-dung-chua/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/398/photos/header-sai-lam.webp' | relative_url }}" alt="Sai lầm ở đâu?">
</figure>

### Giải đáp bài: Thật tuyệt vời!
*(Đề đăng trên THTT số 390, tháng 12 năm 2009)*

Bạn Nam đã giải quyết được điều kiện cần, nhưng sai lầm ở điều kiện đủ khi lập luận: *Nếu hệ $(**)$ có nghiệm thì hệ $(*)$ có nghiệm.* Thực chất với $m \le 2$, mọi nghiệm của hệ

$$\begin{cases} 4x^2 - 3xy + 3y^2 = 6 \\ x^2 + xy - 2y^2 = 2 \end{cases} \tag{**}$$

cũng là nghiệm của hệ hệ quả

$$\begin{cases} 4x^2 - 3xy + 3y^2 \le 6 \\ x^2 + xy - 2y^2 \ge m, \end{cases} \tag{***}$$

nhưng mọi nghiệm của $(***)$ chưa chắc là nghiệm của hệ

$$\begin{cases} 4x^2 - 3xy + 3y^2 \le 6 \\ x^2 + xy - 2y^2 = m. \end{cases} \tag{*}$$

**Lời giải đúng** *(theo bạn Đinh Thị Nho, 11 Toán, THPT chuyên Thái Bình)*:
Nhận thấy $4x^2 - 3xy + 3y^2 = \left(x - \dfrac{3}{2}y\right)^2 + 3x^2 + \dfrac{3}{4}y^2 \ge 0$.
- Với $x = y = 0$ thì từ $(*)$ có $m = 0$.
- Với $a = 4x^2 - 3xy + 3y^2 \in (0; 6]$:
  - Nếu $y = 0$ thì $\dfrac{m}{a} = \dfrac{1}{4} \Rightarrow 0 < m \le \dfrac{3}{2}$.
  - Nếu $y \ne 0$, đặt $t = \dfrac{x}{y}$ thì $\dfrac{m}{a} = \dfrac{t^2 + t - 2}{4t^2 - 3t + 3}$ (1). Hệ $(*)$ có nghiệm khi và chỉ khi PT
$$\left(\frac{4m}{a} - 1\right)t^2 - \left(\frac{3m}{a} + 1\right)t + \left(\frac{3m}{a} + 2\right) = 0$$
có nghiệm với $0 < a \le 6$, tức $\Delta = -39\left(\dfrac{m}{a}\right)^2 - 14\left(\dfrac{m}{a}\right) + 9 \ge 0 \Leftrightarrow -\dfrac{9}{13} \le \dfrac{m}{a} \le \dfrac{1}{3}$. Kết hợp với $0 < a \le 6$ được $-\dfrac{54}{13} \le m \le 2$.

Tóm lại: $-\dfrac{54}{13} \le m \le 2$.

*Nhận xét (Ngọc Hiển):* Tuyên dương các bạn Đinh Thị Nho (Thái Bình), Nguyễn Văn Hoàng (Nghệ An), Lê Văn Trọng, Đàm Văn Tú (Vĩnh Phúc).

---

### Đã đúng chưa?

Một học sinh nêu lời giải cho bài toán hình học dưới đây. Bạn hãy kiểm tra xem cách giải đó đã đúng chưa nhé!

**Bài toán.** *Chứng minh rằng tứ giác $ABCD$ là hình bình hành khi và chỉ khi*

$$\overrightarrow{AB}\cdot\overrightarrow{AD} + \overrightarrow{BA}\cdot\overrightarrow{BC} + \overrightarrow{CB}\cdot\overrightarrow{CD} + \overrightarrow{DC}\cdot\overrightarrow{DA} = 0.$$

**Lời giải của học sinh:**

$$\overrightarrow{AB}\cdot\overrightarrow{AD} + \overrightarrow{BA}\cdot\overrightarrow{BC} + \overrightarrow{CB}\cdot\overrightarrow{CD} + \overrightarrow{DC}\cdot\overrightarrow{DA} = 0$$

$$\Leftrightarrow \left(\overrightarrow{AB}\cdot\overrightarrow{AD} - \overrightarrow{AB}\cdot\overrightarrow{BC}\right) + \left(-\overrightarrow{BC}\cdot\overrightarrow{CD} + \overrightarrow{CD}\cdot\overrightarrow{AD}\right) = 0$$

$$\Leftrightarrow \overrightarrow{AB}\left(\overrightarrow{AD} - \overrightarrow{BC}\right) + \overrightarrow{CD}\left(\overrightarrow{AD} - \overrightarrow{BC}\right) = 0 \Leftrightarrow \left(\overrightarrow{AD} - \overrightarrow{BC}\right)\cdot\left(\overrightarrow{AB} + \overrightarrow{CD}\right) = 0$$

$$\Leftrightarrow \left(\overrightarrow{AD} - \overrightarrow{BC}\right)\cdot\left(\overrightarrow{AB} - \overrightarrow{DC}\right) = 0 \Leftrightarrow \left[\begin{aligned} \overrightarrow{AD} - \overrightarrow{BC} &= \vec{0} \quad (1) \\ \overrightarrow{AB} - \overrightarrow{DC} &= \vec{0} \quad (2) \end{aligned}\right.$$

(1) $\Leftrightarrow \overrightarrow{AD} = \overrightarrow{BC} \Leftrightarrow$ tứ giác $ABCD$ là hình bình hành; (2) $\Leftrightarrow \overrightarrow{AB} = \overrightarrow{DC} \Leftrightarrow$ tứ giác $ABCD$ là hình bình hành.

*Thân Văn Dự (GV THPT Sơn Động số 3, Bắc Giang)*
