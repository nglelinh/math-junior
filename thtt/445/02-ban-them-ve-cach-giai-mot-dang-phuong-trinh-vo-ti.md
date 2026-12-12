---
layout: thtt_article
title: "Bàn thêm về cách giải một dạng phương trình vô tỉ"
slug: "02-ban-them-ve-cach-giai-mot-dang-phuong-trinh-vo-ti"
section: "Dành cho Trung học cơ sở"
author: "Lý Văn Công (GV THPT Thanh Bình, Thanh Hà, Hải Dương)"
issue: 445
month: "07"
year: 2014
magazine_pages: "1–2, tiếp tr. 6"
pages: "1–2, 6"
lang: vi
permalink: /thtt/445/02-ban-them-ve-cach-giai-mot-dang-phuong-trinh-vo-ti/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/445/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Trong tạp chí 442 tháng 4 năm 2014 của tác giả *Lưu Văn Biền – Trần Văn Tới* có giới thiệu cách giải cho phương trình

$$ax^2 + bx + c = k\sqrt{dx + e} \tag{1}$$

trong đó $b, c, k, d, e \in \mathbb{R}$, $a$ là số hữu tỉ khác không, có thể đưa được về dạng

$$(mx + n)^2 + k(mx + n) = (dx + e) + k\sqrt{dx + e} \tag{2}$$

thông qua việc giải hệ phương trình tham số (HTS) để thu được (2).

Bài viết này xin đưa ra một cách giải khác như sau:

- **Bước 1.** Đặt $y = \sqrt{dx + e}$.
- **Bước 2.** Thu được hệ phương trình

$$\begin{cases} ax^2 + bx + c = ky \\ dx + e = y^2. \end{cases}$$

- **Bước 3.** Từ hệ phương trình trên ta cộng hai vế để thu được phương trình dạng

$$u^2 + ku = v^2 + kv.$$

Để minh họa cho cách làm, xin lấy lại *Thí dụ* trong bài viết số 442.

**Thí dụ 1.** *Giải phương trình*

$$x^2 - 3x - 1 = 2\sqrt{x + 1}. \tag{3}$$

**Lời giải.** ĐK: $x \ge -1$.

Đặt $\sqrt{x + 1} = y, y \ge 0$ thì ta thu được hệ phương trình:

$$\begin{cases} x^2 - 3x - 1 = 2y \\ x + 1 = y^2. \end{cases}$$

Cộng hai phương trình trong hệ theo vế ta được $x^2 - 2x = y^2 + 2y \Leftrightarrow (x + y)(x - y - 2) = 0 \Leftrightarrow \left[\begin{array}{l} y = -x \\ y = x - 2. \end{array}\right.$

- Với $y = -x$ ta có $\sqrt{x + 1} = -x$. Giải phương trình này ta thu được $x = \dfrac{1 - \sqrt{5}}{2}$.
- Với $y = x - 2$ ta có $\sqrt{x + 1} = x - 2$. Giải phương trình này ta thu được $x = \dfrac{5 + \sqrt{13}}{2}$.

Phương trình đã cho có hai nghiệm $x = \dfrac{5 + \sqrt{13}}{2}$; $x = \dfrac{1 - \sqrt{5}}{2}$. $\square$

**Thí dụ 2.** *Giải phương trình*

$$x^2 - x - 1 = \sqrt{8x + 1}. \tag{4}$$

**Lời giải.** ĐK: $x \ge -\dfrac{1}{8}$.

Đặt $\sqrt{8x + 1} = y, y \ge 0$ thì ta thu được hệ phương trình:

$$\begin{cases} x^2 - x - 1 = y \\ 8x + 1 = y^2 \end{cases} \Leftrightarrow \begin{cases} 4x^2 - 4x - 4 = 4y \\ 8x + 1 = y^2. \end{cases}$$

Cộng hai phương trình trong hệ theo vế ta được $4x^2 + 4x - 3 = y^2 + 4y \Leftrightarrow (2x + 1)^2 = (y + 2)^2 \Leftrightarrow \left[\begin{array}{l} y = 2x - 1 \\ y = -2x - 3. \end{array}\right.$

- Với $y = 2x - 1$ ta có $\sqrt{8x + 1} = 2x - 1$. Giải phương trình này ta thu được $x = 3$.
- Với $y = -2x - 3$ ta có $\sqrt{8x + 1} = -2x - 3$. Giải phương trình này ta thấy vô nghiệm.

Phương trình đã cho có nghiệm $x = 3$. $\square$

**Thí dụ 3.** *Giải phương trình*

$$27x^2 + 18x = \sqrt{x + \frac{4}{3}}. \tag{5}$$

**Lời giải.** ĐK: $x \ge -\dfrac{4}{3}$.

Đặt $\sqrt{x + \dfrac{4}{3}} = y, y \ge 0$, suy ra:

$$\begin{cases} 27x^2 + 18x = y \\ x + \dfrac{4}{3} = y^2 \end{cases} \Leftrightarrow \begin{cases} 81x^2 + 54x = 3y \\ 9x + 12 = 9y^2. \end{cases}$$

Cộng các phương trình trong hệ theo vế ta được:

$$81x^2 + 63x + 12 = 9y^2 + 3y$$
$$\Leftrightarrow (9x + 3)^2 + (9x + 3) = (3y)^2 + 3y$$
$$\Leftrightarrow (9x + 4 + 3y)(3x + 1 - y) = 0 \Leftrightarrow \left[\begin{array}{l} 9x + 4 + 3y = 0 \\ 3x + 1 - y = 0. \end{array}\right.$$

- Với $9x + 4 + 3y = 0$ ta có $9x + 4 + 3\sqrt{x + \dfrac{4}{3}} = 0$. Giải phương trình này ta thu được $x = -\dfrac{7 + \sqrt{33}}{18}$.
- Với $3x + 1 - y = 0$ ta có $3x + 1 - \sqrt{x + \dfrac{4}{3}} = 0$. Giải phương trình này ta thu được $x = \dfrac{-5 + \sqrt{37}}{18}$.

Phương trình đã cho có hai nghiệm $x = \dfrac{-5 + \sqrt{37}}{18}$; $x = \dfrac{-7 - \sqrt{33}}{18}$. $\square$

---

Tiếp theo chúng ta xét cách giải phương trình dạng:

$$ax^3 + bx^2 + cx + d = k\sqrt[3]{mx + n}. \tag{6}$$

- **Bước 1.** Đặt $y = \sqrt[3]{mx + n}$.
- **Bước 2.** Thu được hệ phương trình

$$\begin{cases} ax^3 + bx^2 + cx + d = ky \\ mx + n = y^3. \end{cases}$$

- **Bước 3.** Từ hệ phương trình trên ta cộng hai vế để thu được phương trình dạng

$$u^3 + ku = v^3 + kv.$$

**Thí dụ 4.** *Giải phương trình*

$$8x^3 - 36x^2 + 53x - 25 = \sqrt[3]{3x - 5}. \tag{7}$$

**Lời giải.** Đặt $\sqrt[3]{3x - 5} = y$, ta thu được hệ phương trình:

$$\begin{cases} 8x^3 - 36x^2 + 53x - 25 = y \\ 3x - 5 = y^3. \end{cases}$$

Cộng hai phương trình trong hệ theo vế, ta được:

$$8x^3 - 36x^2 + 56x - 30 = y^3 + y$$
$$\Leftrightarrow (2x - 3)^3 + (2x - 3) = y^3 + y$$
$$\Leftrightarrow (2x - 3 - y)(4x^2 + y^2 + 2xy - 12x - 3y + 10) = 0 \Leftrightarrow 2x - 3 - y = 0$$

(vì $4x^2 + y^2 + 2xy - 12x - 3y + 10 = 4x^2 + (2y - 12)x + y^2 - 3y + 10 > 0 \; \forall x, y \in \mathbb{R}$, do $\Delta_x = -16 - 12y^2 < 0 \; \forall y$). Do đó ta có:

$$2x - 3 = \sqrt[3]{3x - 5} \Leftrightarrow (2x - 3)^3 = 3x - 5 \Leftrightarrow (x - 2)(8x^2 - 20x + 11) = 0$$
$$\Leftrightarrow \left[\begin{array}{l} x - 2 = 0 \\ 8x^2 - 20x + 11 = 0 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = 2 \\ x = \dfrac{5 \pm \sqrt{3}}{4}. \end{array}\right.$$

**Thí dụ 5.** *Giải phương trình*

$$8x^3 - 4x - 1 = \sqrt[3]{6x + 1}. \tag{8}$$

**Lời giải.** Đặt $\sqrt[3]{6x + 1} = y$, ta thu được hệ phương trình:

$$\begin{cases} 8x^3 - 4x - 1 = y \\ 6x + 1 = y^3. \end{cases}$$

Cộng hai phương trình trong hệ theo vế, ta được:

$$8x^3 + 2x = y^3 + y \Leftrightarrow (2x - y)(4x^2 + 2xy + 1 + y^2) = 0$$
$$\Leftrightarrow \left[\begin{array}{l} 2x - y = 0 \\ 4x^2 + 2xy + 1 + y^2 = 0 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} 2x - y = 0 \\ 3x^2 + (x + y)^2 + 1 = 0 \end{array}\right. \Leftrightarrow y = 2x.$$

Do đó ta có: $2x = \sqrt[3]{6x + 1} \Leftrightarrow 8x^3 - 6x - 1 = 0 \Leftrightarrow 4x^3 - 3x = \cos\dfrac{\pi}{3}$.

Sử dụng công thức lượng giác góc nhân 3, ta thu được các nghiệm của phương trình là:

$$x = \cos\frac{\pi}{9}, \quad x = \cos\frac{5\pi}{9}, \quad x = \cos\frac{7\pi}{9}.$$

**Nhận xét.** Rõ ràng các phương trình (1), (6) có thể giải được bằng cách này nếu thực hiện được bước 3. Đặc biệt do độ phức tạp của phương trình (6), thì trong bước 3, sau khi phân tích $(u - v)(u^2 + v^2 + uv + k) = 0$ cần bảo đảm $u^2 + v^2 + uv + k = 0$ phải vô nghiệm.

## Một số bài tập luyện tập

Giải các phương trình sau:

1. $x^2 = 4 + 2\sqrt{2x + 4}$.
2. $5x^2 + 1 = 2\sqrt{\dfrac{2x}{5} + \dfrac{1}{5}}$.
3. $4x^2 + 4x + 1 = 2\sqrt{4x + 2}$.
4. $49x^2 - 65x + 17 = 3\sqrt{2x + 1}$.
5. $75x^2 - 79x + 28 = 2\sqrt{3x - 4}$.
6. $x^3 + 6x^2 + 10x + 13 = 2\sqrt[3]{4x - 1}$.
7. $8x^3 + 12x^2 + 7x + 5 = 2\sqrt[3]{3x - 2}$.
8. $128x^3 - 288x^2 + 218x - 61 = \sqrt[3]{x + 2}$.
