---
layout: thtt_article
title: "Hệ phương trình nửa đối xứng"
slug: "01-he-phuong-trinh-nua-doi-xung"
section: "Dành cho Trung học cơ sở"
author: "Kiều Đình Minh (GV THPT chuyên Hùng Vương, Phú Thọ)"
issue: 447
month: "09"
year: 2014
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/447/01-he-phuong-trinh-nua-doi-xung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/447/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Đối với các bạn THCS thì phương trình (PT) và hệ phương trình (HPT) là phần kiến thức hết sức quan trọng. Vì lẽ đó một lần nữa chúng tôi gửi đến các bạn bài viết về một loại hệ phương trình mà đôi khi gặp trong các kì thi học sinh giỏi hay kì thi tuyển sinh vào THPT chuyên. Đó là **hệ phương trình nửa đối xứng**.

Hệ phương trình nửa đối xứng (gồm hai phương trình hai ẩn) là hệ phương trình mà trong đó có một phương trình đối xứng và một phương trình không đối xứng. Để giải hệ này ta cần lưu ý đến tính đối xứng của ẩn.

- Nếu tính đối xứng không tham gia vào lời giải thì từ phương trình không đối xứng ta rút ẩn này theo ẩn kia và giải hệ bằng phương pháp thế hoặc phương pháp cộng đại số.
- Nếu tính đối xứng tham gia vào lời giải thì khi đó ta tìm cách đánh giá để so sánh hai ẩn.

## Một số thí dụ minh họa

**Thí dụ 1.** *Giải hệ phương trình:*

$$\begin{cases} 2x + x^2 - y^2 = 3 & (1) \\ x^2 + y^2 = 1. & (2) \end{cases}$$

**Lời giải.** Cộng theo từng vế PT(1) và PT(2) ta được

$$2x^2 + 2x = 4 \Leftrightarrow x^2 + x - 2 = 0 \Leftrightarrow \left[\begin{aligned} x &= -2 \\ x &= 1. \end{aligned}\right.$$

- Với $x = -2$, thay vào PT(2) không thỏa mãn.
- Với $x = 1$, thay vào PT(2) được $y = 0$.

Vậy HPT đã cho có nghiệm là $(x; y) = (1; 0)$.

---

**Thí dụ 2.** *Giải hệ phương trình:*

$$\begin{cases} \sqrt{x - 1} + \sqrt{y - 1} = 3 & (1) \\ xy + x + y = x^2 - 2y^2. & (2) \end{cases}$$

**Lời giải.** Điều kiện: $x \ge 1, y \ge 1$ $(*)$.

Ta nhận thấy nếu bình phương hai vế của PT(1) thì không thu được kết quả khả quan. Vì thế, rất tự nhiên ta xét PT(2). Ta có:

$$\text{PT}(2) \Leftrightarrow (x^2 - y^2) - (x + y) - (xy + y^2) = 0 \Leftrightarrow (x + y)(x - 2y - 1) = 0 \Leftrightarrow x = 2y + 1 \quad (\text{do } (*)).$$

Thay $x = 2y + 1$ vào PT(1), ta được

$$\begin{aligned} \sqrt{2y} + \sqrt{y - 1} &= 3 \\ \Leftrightarrow (\sqrt{2y} - 2) + (\sqrt{y - 1} - 1) &= 0 \\ \Leftrightarrow \frac{2y - 4}{\sqrt{2y} + 2} + \frac{y - 2}{\sqrt{y - 1} + 1} &= 0 \\ \Leftrightarrow (y - 2)\left[\frac{2}{\sqrt{2y} + 2} + \frac{1}{\sqrt{y - 1} + 1}\right] &= 0 \\ \Leftrightarrow y &= 2. \end{aligned}$$

Suy ra $x = 5$ (thỏa mãn $(*)$).

Vậy HPT đã cho có nghiệm là $(x; y) = (5; 2)$.

---

**Thí dụ 3.** *Giải hệ phương trình:*

$$\begin{cases} x^3 + y^3 + 7(x + y)xy = 8xy\sqrt{2(x^2 + y^2)} & (1) \\ \sqrt{y} - \sqrt{2x - 3} = 6 - 2x. & (2) \end{cases}$$

**Lời giải.** Điều kiện: $x \ge \dfrac{3}{2}, y \ge 0$ $(*)$.

PT(1) là PT đối xứng của hai ẩn $x$ và $y$. Ở thí dụ này, ta không thể biến đổi PT(2) như thí dụ trên. Với điều kiện $(*)$, ta tìm cách đánh giá PT(1) bằng BĐT Cauchy.

PT(1) tương đương với

$$(x + y)(x^2 + y^2 + 6xy) = 8\sqrt{xy}\sqrt{2xy(x^2 + y^2)}.$$

Theo BĐT Cauchy, ta có:

$$0 < \sqrt{2xy(x^2 + y^2)} \le \frac{2xy + x^2 + y^2}{2} = \frac{(x + y)^2}{2};$$

$$x^2 + y^2 + 6xy = 4xy + (x + y)^2 \ge 2\sqrt{4xy(x + y)^2} = 4(x + y)\sqrt{xy}.$$

Suy ra

$$\frac{(x + y)^2}{2}(x^2 + y^2 + 6xy) \ge \sqrt{2xy(x^2 + y^2)}\cdot 4(x + y)\sqrt{xy}$$

$$\Leftrightarrow (x + y)(x^2 + y^2 + 6xy) \ge 8\sqrt{xy}\sqrt{2xy(x^2 + y^2)}.$$

Đẳng thức xảy ra khi và chỉ khi $x = y$.

HPT đã cho

$$\Leftrightarrow \begin{cases} x = y \\ \sqrt{2x - 3} - \sqrt{y} = 2x - 6 \end{cases} \Leftrightarrow \begin{cases} x = y \\ (x - 3)\left[\dfrac{1}{\sqrt{2x - 3} + \sqrt{x}} - 2\right] = 0 \end{cases} \Leftrightarrow \begin{cases} x = 3 \\ y = 3 \end{cases}$$

(do $x \ge \dfrac{3}{2} \Rightarrow \sqrt{x} \ge \sqrt{\dfrac{3}{2}} = \dfrac{\sqrt{6}}{2} > \dfrac{1}{2} \Rightarrow \sqrt{2x - 3} + \sqrt{x} > \dfrac{1}{2} \Rightarrow \dfrac{1}{\sqrt{2x - 3} + \sqrt{x}} - 2 < 0$).

Vậy HPT đã cho có nghiệm là $(x; y) = (3; 3)$.

---

**Thí dụ 4.** *Giải hệ phương trình:*

$$\begin{cases} x^3 + y^3 = xy\sqrt{2(x^2 + y^2)} & (1) \\ 4\sqrt{x} + \sqrt{x^2 - 1} = 9(y - 1)\sqrt{2x - 2}. & (2) \end{cases}$$

**Lời giải.** Điều kiện: $x \ge 1$. Từ PT(2) suy ra $y \ge 1$.

Ta có $0 < \sqrt{xy} \le \dfrac{x + y}{2}$; $0 < \sqrt{2xy(x^2 + y^2)} \le \dfrac{2xy + x^2 + y^2}{2} \le x^2 + y^2 \le 2(x^2 + y^2 - xy)$.

Suy ra $xy\sqrt{2(x^2 + y^2)} \le (x + y)(x^2 + y^2 - xy)$.

Do đó PT(1) tương đương với

$$(x + y)(x^2 + y^2 - xy) = xy\sqrt{2(x^2 + y^2)} \Leftrightarrow x = y.$$

Từ đó HPT đã cho tương đương với

$$\begin{cases} x = y \\ 2\sqrt{x + 1} + 2\sqrt{x^2 - 1} + x - 1 = 9(x - 1)\sqrt{x - 1} \end{cases} \Leftrightarrow \begin{cases} x = y \\ 2\sqrt{x + 1} = (9x - 11)\sqrt{x - 1} \end{cases}$$

$$\Leftrightarrow \begin{cases} x = y \ge \dfrac{11}{9} \\ 81x^3 - 279x^2 + 315x - 125 = 0 \end{cases} \Leftrightarrow \begin{cases} x = y \ge \dfrac{11}{9} \\ (3x - 5)(27x^2 - 48x + 25) = 0 \end{cases} \Leftrightarrow \begin{cases} x = \dfrac{5}{3} \\ y = \dfrac{5}{3}. \end{cases}$$

Vậy HPT đã cho có nghiệm là $(x; y) = \left(\dfrac{5}{3}; \dfrac{5}{3}\right)$.

---

**Thí dụ 5.** *Giải hệ phương trình:*

$$\begin{cases} \dfrac{1}{\sqrt{1 + 2x^2}} + \dfrac{1}{\sqrt{1 + 2y^2}} = \dfrac{2}{\sqrt{1 + 2xy}} & (1) \\ \sqrt{x} + 2\sqrt{y} + 2\sqrt{1 - 2x} + \sqrt{1 - 2y} = \dfrac{3(\sqrt{2} + 1)}{2}. & (2) \end{cases}$$

**Lời giải.** Điều kiện: $x, y \in \left[0; \dfrac{1}{2}\right]$ $(*)$.

Với điều kiện $(*)$ thì $x^2 \le \dfrac{1}{4}, y^2 \le \dfrac{1}{4}$, suy ra:

$$\frac{2}{\sqrt{1 + 2xy}} = \frac{1}{\sqrt{1 + 2x^2}} + \frac{1}{\sqrt{1 + 2y^2}} \ge 2\sqrt{\frac{2}{3}} > \sqrt{2} \Rightarrow 2xy < 1.$$

Mặt khác, với mọi $a, b \in \left[0; \dfrac{1}{\sqrt{2}}\right]$ thì $ab < 1$ $(**)$ và ta luôn có

$$\frac{1}{\sqrt{1 + a^2}} + \frac{1}{\sqrt{1 + b^2}} \le \frac{2}{\sqrt{1 + ab}}. \tag{3}$$

Thật vậy, BĐT(3) tương đương với

$$\left(\frac{1}{\sqrt{1 + a^2}} + \frac{1}{\sqrt{1 + b^2}}\right)^2 \le \frac{4}{1 + ab} \Leftrightarrow \frac{2}{\sqrt{1 + a^2}\sqrt{1 + b^2}} + \frac{1}{1 + a^2} + \frac{1}{1 + b^2} - \frac{4}{1 + ab} \le 0.$$

Theo bất đẳng thức Bunyakovsky ta có

$$\sqrt{(1 + a^2)(1 + b^2)} \ge 1 + ab \Rightarrow \frac{2}{\sqrt{(1 + a^2)(1 + b^2)}} \le \frac{2}{1 + ab}. \tag{4}$$

Ta lại có

$$\frac{1}{1 + a^2} + \frac{1}{1 + b^2} - \frac{2}{1 + ab} = \frac{(a - b)^2(ab - 1)}{(1 + ab)(1 + a^2)(1 + b^2)} \le 0 \tag{5}$$

(theo ĐK $(**)$). Từ BĐT(4) và BĐT(5) ta suy ra BĐT(3).

Với $a = \sqrt{2}x, b = \sqrt{2}y$, áp dụng BĐT(3) ta có:

$$\frac{1}{\sqrt{1 + 2x^2}} + \frac{1}{\sqrt{1 + 2y^2}} \le \frac{2}{\sqrt{1 + 2xy}}.$$

Đẳng thức xảy ra khi và chỉ khi $x = y$. Do đó PT(1) $\Leftrightarrow x = y$, thay vào PT(2) ta có:

$$\sqrt{x} + \sqrt{1 - 2x} = \frac{\sqrt{2} + 1}{2} \Leftrightarrow 2\sqrt{x} + 2\sqrt{1 - 2x} = \sqrt{2} + 1.$$

Đặt $u = \sqrt{x}, v = \sqrt{1 - 2x}$ ($u, v \ge 0$) ta được HPT

$$\begin{cases} 2u + 2v = \sqrt{2} + 1 \\ 2u^2 + v^2 = 1. \end{cases}$$

Bằng phương pháp thế (rút $u$ theo $v$ ở PT đầu, thay vào PT sau, giải PT bậc hai theo $v$, ...) ta tìm được nghiệm $(u; v)$ của HPT trên là:

$$\left(\frac{1}{2}; \frac{\sqrt{2}}{2}\right), \quad \left(\frac{2\sqrt{2} - 1}{6}; \frac{\sqrt{2} + 4}{6}\right).$$

Từ đó suy ra nghiệm $(x; y)$ của HPT đã cho là:

$$\left(\frac{1}{4}; \frac{1}{4}\right), \quad \left(\frac{9 - 4\sqrt{2}}{36}; \frac{9 - 4\sqrt{2}}{36}\right).$$

## Bài tập áp dụng

*Giải các hệ phương trình sau:*

1. $\begin{cases} x^2 + y^2 = \dfrac{1}{2} \\ 2x^3 + 6xy^2 = 1. \end{cases}$

2. $\begin{cases} (x + y)^2 y = 2 \\ x^3 + y^3 = 1. \end{cases}$

3. $\begin{cases} x^2 + y = y^2 + x \\ 2y = x^3 - 1. \end{cases}$ *(Đề thi vào THPT chuyên Quang Trung, Bình Phước năm học 2010 – 2011)*

4. $\begin{cases} x^2 + y^2 + \dfrac{2xy}{x + y} = 1 \\ \sqrt{x + y} = x^2 - y. \end{cases}$ *(Đề thi vào THPT chuyên ĐHSP Hà Nội năm học 2011 – 2012)*

5. $\begin{cases} x^3 + y^3 = 91 \\ 4x^2 + 3y^2 = 16x + 9y. \end{cases}$

6. $\begin{cases} 3x^3 - y^3 = \dfrac{1}{x + y} \\ x^2 + y^2 = 1. \end{cases}$

7. $\begin{cases} x^2 + y^2 = 2xy + 1 \\ x^5 + y^3 + 1 = 0. \end{cases}$ *(Đề thi Học sinh giỏi lớp 12 TP. Hà Nội 2011)*

8. $\begin{cases} x - \dfrac{1}{x^3} = y - \dfrac{1}{y^3} \\ (x - 4y)(2x - y + 4) = -36. \end{cases}$

9. $\begin{cases} x^2 + y^2 + \dfrac{8xy}{x + y} = 16 \\ \dfrac{x^2}{8y} + \dfrac{2x}{3} = \sqrt{\dfrac{x^3}{3y} + \dfrac{x^2}{4}} - \dfrac{y}{2}. \end{cases}$ *(Đề thi chọn Đội tuyển tỉnh Nghệ An 2012)*

10. $\begin{cases} 8(x^2 + y^2) + 4xy + \dfrac{5}{(x + y)^2} = 13 \\ 2x + \dfrac{1}{x + y} = 1. \end{cases}$ *(Đề thi Học sinh giỏi lớp 12 tỉnh Thái Nguyên 2011)*

11. $\begin{cases} (2x^2 - 3x + 4)(2y^2 - 3y + 4) = 18 \\ x^2 + y^2 + xy - 7x - 6y + 14 = 0. \end{cases}$ *(Đề thi chọn Đội tuyển chuyên ĐHSP Hà Nội 2010)*

12. $\begin{cases} \sqrt{\dfrac{x^2 + y^2}{2}} + \sqrt{\dfrac{x^2 + xy + y^2}{3}} = x + y \\ x\sqrt{2xy + 5x + 3} = 4xy - 5x - 3. \end{cases}$ *(T6/407 TH&TT)*

13. $\begin{cases} (x + \sqrt{x^2 + 1})(y + \sqrt{y^2 + 1}) = 1 \\ y + \dfrac{y}{\sqrt{x^2 - 1}} + \dfrac{35}{12} = 0. \end{cases}$

14. $\begin{cases} (x + \sqrt{1 + x^2})(y + \sqrt{1 + y^2}) = 1 \\ 2(x^2 + y^2) + \dfrac{1}{2\sqrt{(1 + x)(1 + y)}} = 1 + \sqrt{x}(x + y). \end{cases}$ *(Đề thi chọn Đội tuyển tỉnh Phú Thọ 2011 – 2012)*
