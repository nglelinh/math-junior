---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Giải bài toán 55 & Đề bài toán 57"
slug: "11-nhieu-cach-giai-cho-mot-bai-toan-55"
section: "Nhiều cách giải cho một bài toán"
author: "Đoàn Cát Nhơn, Lê Mai & Nguyễn Anh Tuấn"
issue: 535
month: 1
year: 2022
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/535/11-nhieu-cach-giai-cho-mot-bai-toan-55/
---

**Bài toán 55.** *Giải phương trình $4x^2 - 6x - 1 + x\sqrt{2x^2 + 6x + 1} = 0\ (*)$.*

**Lời giải.** Điều kiện:
$$2x^2 + 6x + 1 \ge 0 \Rightarrow \left[\begin{array}{l} x \ge \dfrac{-3 + \sqrt{7}}{2} \\ x \le \dfrac{-3 - \sqrt{7}}{2} \end{array}\right..$$

**Cách 1.** *Đưa PT về dạng $A^2(x) = B^2(x)$.*

$$\text{PT}(*) \Leftrightarrow 2x^2 + 6x + 1 - x\sqrt{2x^2 + 6x + 1} + \frac{x^2}{4} = \frac{25x^2}{4} \Leftrightarrow \left(\sqrt{2x^2 + 6x + 1} - \frac{x}{2}\right)^2 = \left(\frac{5x}{2}\right)^2$$
$$\Leftrightarrow \left[\begin{array}{l} \sqrt{2x^2 + 6x + 1} - \dfrac{x}{2} = \dfrac{5x}{2} \\ \sqrt{2x^2 + 6x + 1} - \dfrac{x}{2} = \dfrac{-5x}{2} \end{array}\right. \Leftrightarrow \left[\begin{array}{l} \sqrt{2x^2 + 6x + 1} = 3x \\ \sqrt{2x^2 + 6x + 1} = -2x \end{array}\right..$$

- **TH1:** $\sqrt{2x^2 + 6x + 1} = 3x \Leftrightarrow \begin{cases} x \ge 0 \\ 7x^2 - 6x - 1 = 0 \end{cases} \Leftrightarrow x = 1$.
- **TH2:** $\sqrt{2x^2 + 6x + 1} = -2x \Leftrightarrow \begin{cases} x \le 0 \\ 2x^2 - 6x - 1 = 0 \end{cases} \Leftrightarrow x = \dfrac{3 - \sqrt{11}}{2}$.

Vậy PT $(*)$ có hai nghiệm $x = 1;\, x = \dfrac{3 - \sqrt{11}}{2}$.

**Cách 2.** *Đặt ẩn phụ không hoàn toàn.*

$$(*) \Leftrightarrow 6x^2 - (2x^2 + 6x + 1) + x\sqrt{2x^2 + 6x + 1} = 0.$$

Đặt $t = \sqrt{2x^2 + 6x + 1} \ge 0$, PT $(*)$ trở thành:
$$6x^2 + xt - t^2 = 0 \Leftrightarrow (2x + t)(3x - t) = 0 \Leftrightarrow \left[\begin{array}{l} t = -2x \\ t = 3x \end{array}\right..$$

- Với $t = -2x \Rightarrow \sqrt{2x^2 + 6x + 1} = -2x$. Giải như trên ta được nghiệm $x = \dfrac{3 - \sqrt{11}}{2}$.
- Với $t = 3x \Rightarrow \sqrt{2x^2 + 6x + 1} = 3x$. Giải như trên ta được nghiệm $x = 1$.

Vậy PT $(*)$ có hai nghiệm $x = 1;\, x = \dfrac{3 - \sqrt{11}}{2}$.

**Cách 3.** *Nhân biểu thức liên hợp.*

$$(*) \Leftrightarrow (2x^2 - 6x - 1) + (2x^2 + x\sqrt{2x^2 + 6x + 1}) = 0 \Leftrightarrow (2x^2 - 6x - 1) + x(2x + \sqrt{2x^2 + 6x + 1}) = 0$$
$$\Leftrightarrow (2x^2 - 6x - 1) + x \cdot \frac{2x^2 - 6x - 1}{2x - \sqrt{2x^2 + 6x + 1}} = 0 \Leftrightarrow (2x^2 - 6x - 1)\left[1 + \frac{x}{2x - \sqrt{2x^2 + 6x + 1}}\right] = 0$$
$$\Leftrightarrow \left[\begin{array}{l} 2x^2 - 6x - 1 = 0 \\ 1 + \dfrac{x}{2x - \sqrt{2x^2 + 6x + 1}} = 0 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} 2x^2 - 6x - 1 = 0 \\ 3x - \sqrt{2x^2 + 6x + 1} = 0 \end{array}\right..$$

Giải các phương trình này và kết hợp với điều kiện ta được nghiệm $x = 1;\, x = \dfrac{3 - \sqrt{11}}{2}$.

**Cách 4.** *Nhân biểu thức liên hợp.*

$$(*) \Leftrightarrow (7x^2 - 6x - 1) - (3x^2 - x\sqrt{2x^2 + 6x + 1}) = 0 \Leftrightarrow (7x^2 - 6x - 1) - x(3x - \sqrt{2x^2 + 6x + 1}) = 0$$
$$\Leftrightarrow (7x^2 - 6x - 1) - x \cdot \frac{7x^2 - 6x - 1}{3x + \sqrt{2x^2 + 6x + 1}} = 0 \Leftrightarrow (7x^2 - 6x - 1)\left[1 - \frac{x}{3x + \sqrt{2x^2 + 6x + 1}}\right] = 0$$
$$\Leftrightarrow \left[\begin{array}{l} 7x^2 - 6x - 1 = 0 \\ 2x + \sqrt{2x^2 + 6x + 1} = 0 \end{array}\right..$$

Giải các phương trình này và kết hợp với điều kiện ta được nghiệm $x = 1;\, x = \dfrac{3 - \sqrt{11}}{2}$.

**Cách 5.** *Đặt ẩn phụ.*

Vì $x = 0$ không là nghiệm của PT $(*)$ nên chia hai vế của PT $(*)$ cho $x^2 \ne 0$ ta được:

- Với $x > 0$ ta có: $4 - \dfrac{6}{x} - \dfrac{1}{x^2} + \sqrt{2 + \dfrac{6}{x} + \dfrac{1}{x^2}} = 0$. Đặt $t = \sqrt{2 + \dfrac{6}{x} + \dfrac{1}{x^2}} \ge 0$, PT trở thành: $t^2 - t - 6 = 0 \Leftrightarrow (t + 2)(t - 3) = 0 \Leftrightarrow t = 3$ (vì $t + 2 > 0$) $\Rightarrow \sqrt{2 + \dfrac{6}{x} + \dfrac{1}{x^2}} = 3 \Rightarrow 7x^2 - 6x - 1 = 0 \Rightarrow x = 1$.
- Với $x < 0$ ta có: $4 - \dfrac{6}{x} - \dfrac{1}{x^2} - \sqrt{2 + \dfrac{6}{x} + \dfrac{1}{x^2}} = 0$. Đặt $t = \sqrt{2 + \dfrac{6}{x} + \dfrac{1}{x^2}} \ge 0$, PT trở thành: $t^2 + t - 6 = 0 \Leftrightarrow (t - 2)(t + 3) = 0 \Leftrightarrow t = 2$ (vì $t + 3 > 0$) $\Rightarrow \sqrt{2 + \dfrac{6}{x} + \dfrac{1}{x^2}} = 2 \Rightarrow 2x^2 - 6x - 1 = 0 \Rightarrow x = \dfrac{3 - \sqrt{11}}{2}$.

Vậy PT $(*)$ có hai nghiệm $x = 1;\, x = \dfrac{3 - \sqrt{11}}{2}$.

**Cách 6.** *Đặt ẩn phụ.*

$$(*) \Leftrightarrow 6x^2 - (2x^2 + 6x + 1) + x\sqrt{2x^2 + 6x + 1} = 0 \quad (**).$$

- Nếu $x = 0$ thì PT $(*)$ vô nghiệm.
- Nếu $\sqrt{2x^2 + 6x + 1} = 0$ thì $(**) \Rightarrow 6x^2 = 0 \Rightarrow x = 0 \Rightarrow$ PT $(*)$ vô nghiệm.

Chia hai vế của PT $(**)$ cho $x\sqrt{2x^2 + 6x + 1} \ne 0$ ta được:
$$\frac{6x}{\sqrt{2x^2 + 6x + 1}} - \frac{\sqrt{2x^2 + 6x + 1}}{x} + 1 = 0.$$

Đặt $t = \dfrac{x}{\sqrt{2x^2 + 6x + 1}} \ne 0$, PT trở thành:
$$6t - \frac{1}{t} + 1 = 0 \Rightarrow 6t^2 + t - 1 = 0 \Leftrightarrow (2t + 1)(3t - 1) = 0 \Leftrightarrow \left[\begin{array}{l} t = -\dfrac{1}{2} \\ t = \dfrac{1}{3} \end{array}\right. \Rightarrow \left[\begin{array}{l} \sqrt{2x^2 + 6x + 1} = -2x \\ \sqrt{2x^2 + 6x + 1} = 3x \end{array}\right..$$

Giải các phương trình này và kết hợp với điều kiện ta được nghiệm $x = 1;\, x = \dfrac{3 - \sqrt{11}}{2}$.

*Đoàn Cát Nhơn (GV THCS P. Bình Định, TX. An Nhơn, Bình Định)*

*Nhận xét.* Tạp chí hoan nghênh các bạn ở Thừa Thiên Huế, Quảng Ngãi, Bình Định, Bắc Ninh, Nghệ An, Quảng Bình đã đóng góp nhiều cách giải đúng cho bài toán 55.

*Lê Mai (Hà Nội)*

## Bài toán đề nghị

Mời các bạn gửi lời giải **Bài toán 57** dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 28.2.2022.

**Bài toán 57.** *Cho tam giác $ABC$ có $\widehat{A} = 2\widehat{B} = 4\widehat{C}$. Chứng minh rằng*
$$\frac{1}{AB} = \frac{1}{BC} + \frac{1}{AC}.$$

*Nguyễn Anh Tuấn (GV THCS Hòa Hiếu 2, TX. Thái Hòa, Nghệ An)*
