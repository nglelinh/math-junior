---
layout: thtt_article
title: "Hướng dẫn giải đề thi học sinh giỏi toán THCS TP Hồ Chí Minh năm học 2003–2004"
slug: "03-huong-dan-giai-de-thi-hoc-sinh-gioi-toan-thcs-tp-ho-chi-minh-2003-2004"
section: "Đề thi học sinh giỏi"
author: "Nguyễn Đức Tấn"
issue: 325
month: "07"
year: 2004
magazine_pages: "3–4"
pages: "3–4"
lang: vi
permalink: /thtt/325/03-huong-dan-giai-de-thi-hoc-sinh-gioi-toan-thcs-tp-ho-chi-minh-2003-2004/
---

*(Đề thi đã đăng trên THTT số 321, tháng 3 năm 2004)*

## I. Phần bắt buộc

### Bài 1

**a)** Điều kiện:
$$\begin{cases} 2x - 3 \ge 0 \\ 5 - 2x \ge 0 \end{cases} \Leftrightarrow \frac{3}{2} \le x \le \frac{5}{2}.$$

Áp dụng BĐT Cô-si cho hai số không âm ta có:
$$\sqrt{2x - 3} + \sqrt{5 - 2x} \le \frac{(2x - 3) + 1}{2} + \frac{(5 - 2x) + 1}{2} = 2. \tag{1}$$

Mặt khác:
$$3x^2 - 12x + 14 = 3(x - 2)^2 + 2 \ge 2. \tag{2}$$

Từ $(1), (2)$ ta thấy phương trình $\sqrt{2x - 3} + \sqrt{5 - 2x} = 3x^2 - 12x + 14$ có nghiệm duy nhất $x = 2$.

**b)** Giải hệ phương trình:
$$\begin{cases} \sqrt{x + 1} + \sqrt{y} = 4 \\ x + y = 7. \end{cases} \tag{*}$$

Điều kiện $x \ge -1$; $y \ge 0$.

Đặt $u = \sqrt{x + 1}$, $v = \sqrt{y}$ ($u \ge 0$, $v \ge 0$). Hệ đã cho trở thành:
$$\begin{cases} u + v = 4 \\ u^2 + v^2 = 8 \end{cases} \Leftrightarrow \begin{cases} u + v = 4 \\ uv = 4 \end{cases} \Leftrightarrow u = v = 2.$$

Từ đó hệ $(*)$ có nghiệm duy nhất $(x, y) = (3, 4)$.

### Bài 2

**a)** Áp dụng BĐT Cô-si cho hai số dương ta có:
$$\frac{x^2 + y^2}{x - y} = \frac{(x - y)^2 + 2xy}{x - y} = (x - y) + \frac{2}{x - y} \ge 2\sqrt{2}.$$

**b)** Từ giả thiết $a, b, c$ là 3 cạnh của tam giác và $a + b + c = 2$ nên $a < 1$, $b < 1$, $c < 1$, do đó:
$$(1 - a)(1 - b)(1 - c) > 0$$
$$\Rightarrow 1 + ab + bc + ca - (a + b + c) - abc > 0$$
$$\Rightarrow ab + bc + ca - abc > 1$$
$$\Rightarrow (a + b + c)^2 - (a^2 + b^2 + c^2 + 2abc) > 2$$
$$\Rightarrow a^2 + b^2 + c^2 + 2abc < 2 \quad (\text{đpcm}).$$

### Bài 3

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/325/figures/hsg-hcm-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bài 3 đề thi HSG Toán THCS TP Hồ Chí Minh 2003–2004">
  <figcaption>Hình 1</figcaption>
</figure>

*(Hình 1)* Gọi $H$ là trung điểm của $BE$ thì $KH$ là đường trung bình của hình thang vuông $OEBI$, suy ra $HK \parallel OE \parallel BI$, mà $OE \perp AB \Rightarrow KH \perp BE$. Từ đó $\triangle KBE$ cân tại $K$ $\Rightarrow \widehat{KEB} = \widehat{KBE}$. Mặt khác $\widehat{KBE} = \widehat{KCA}$. Vậy $\widehat{KEB} = \widehat{KCA}$. Do đó tứ giác $AEKC$ nội tiếp được một đường tròn (đpcm).

### Bài 4

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/325/figures/hsg-hcm-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài 4 đề thi HSG Toán THCS TP Hồ Chí Minh 2003–2004">
  <figcaption>Hình 2</figcaption>
</figure>

*(Hình 2)* Ta có:
$$S_{ABDC} = \frac{(AC + BD) \cdot AB}{2} = \frac{CD \cdot AB}{2} \ge \frac{AB^2}{2} = 2R^2. \tag{1}$$

Dựng $MH \perp AB$ thì:
$$S_{AMB} = \frac{1}{2} MH \cdot AB \le \frac{1}{2} MO \cdot AB = R^2. \tag{2}$$

Từ $(1), (2)$ suy ra:
$$S_{ACM} + S_{BDM} = S_{ABDC} - S_{AMB} \ge 2R^2 - R^2 = R^2.$$

Từ đó giá trị nhỏ nhất của tổng diện tích hai tam giác $ACM$ và $BDM$ là $R^2$, đạt được khi $M$ là trung điểm của cung $\widehat{AB}$.

## II. Phần chọn

### Bài 5a

**a)** Đáp số: $-2 \le m \le 2$.

**b)** Áp dụng định lí Vi-ét cho phương trình bậc 2: $2x^2 + 2mx + m^2 - 2 = 0$, ta có:
$$A = |2x_1 x_2 + x_1 + x_2 - 4| = |(m + 2)(m - 3)|.$$

Vì $m \in [-2, 2]$ nên $m + 2 \ge 0$ còn $m - 3 < 0$. Do đó:
$$A = (m + 2)(3 - m) = -m^2 + m + 6 = -\left(m - \frac{1}{2}\right)^2 + \frac{25}{4} \le \frac{25}{4}.$$

Vậy giá trị lớn nhất của $A$ là $\dfrac{25}{4}$, đạt được khi và chỉ khi $m = \dfrac{1}{2}$.

### Bài 5b

**a)** Ta có:
$$P = \left[1 - \frac{\sqrt{x}(\sqrt{x} - 3)}{(\sqrt{x} + 3)(\sqrt{x} - 3)}\right] : \left[\frac{(\sqrt{x} - 3)(3 + \sqrt{x}) + (\sqrt{x} - 2)(2 - \sqrt{x}) + 9 - x}{(2 - \sqrt{x})(3 + \sqrt{x})}\right]$$
$$= \left[\frac{3}{\sqrt{x} + 3}\right] : \left[\frac{4\sqrt{x} - x - 4}{(2 - \sqrt{x})(3 + \sqrt{x})}\right] = \left[\frac{3}{\sqrt{x} + 3}\right]\left[\frac{(2 - \sqrt{x})(3 + \sqrt{x})}{-(2 - \sqrt{x})^2}\right] = \frac{3}{\sqrt{x} - 2}.$$

**b)** Ta thấy $P = 1 \Leftrightarrow \dfrac{3}{\sqrt{x} - 2} = 1$. Giải ra được $x = 25$. Thử lại đúng.

*NGUYỄN ĐỨC TẤN (TP. Hồ Chí Minh)*
