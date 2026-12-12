---
layout: thtt_article
title: "Linh hoạt và sáng tạo trong giải toán"
slug: "07-linh-hoat-va-sang-tao-trong-giai-toan"
section: "Bạn đọc tìm tòi"
author: "Nguyễn Duy Liên (GV THPT chuyên Vĩnh Phúc)"
issue: 427
month: "01"
year: 2013
magazine_pages: "13–14"
pages: "13–14"
lang: vi
permalink: /thtt/427/07-linh-hoat-va-sang-tao-trong-giai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/427/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

Trong các kì thi chọn học sinh giỏi cấp THCS, THPT và kì thi vào Đại học, Cao đẳng ta thường gặp bài toán giải phương trình, hệ phương trình vô tỉ. Ngoài phương pháp giải chung, ở từng bài cụ thể ta có thể tìm ra cách giải riêng linh hoạt và sáng tạo phù hợp với nó. Ta hãy xét những bài toán sau đây.

**Bài toán 1.** *Giải hệ phương trình*

$$\begin{cases} \sqrt{x^2 + x + y + 1} + x + \sqrt{y^2 + x + y + 1} + y = 18 \\ \sqrt{x^2 + x + y + 1} - x + \sqrt{y^2 + x + y + 1} - y = 2. \end{cases}$$

*(Đại học An Ninh khối A, năm 2000)*

**Cách giải thông thường.** Cộng theo vế hai PT trên của hệ ta được

$$\sqrt{x^2 + x + y + 1} + \sqrt{y^2 + x + y + 1} = 10. \tag{1}$$

Thế vào PT đầu ta được

$$x + y = 8. \tag{2}$$

Thế (2) vào (1) được

$$\sqrt{x^2 + 9} + \sqrt{y^2 + 9} = 10. \tag{3}$$

Đặt $t = x - 4$ thì $x = 4 + t$ và $y = 4 - t$ thế vào PT (3) ta được

$$\sqrt{t^2 + 8t + 25} + \sqrt{t^2 - 8t + 25} = 10. \tag{4}$$

Bình phương hai vế của PT (4) và rút gọn được

$$\sqrt{(t^2 + 25)^2 - 64t^2} = 25 - t^2 \quad (\text{ĐK } t^2 \le 25)$$

$$\Leftrightarrow t^4 + 50t^2 + 625 - 64t^2 = 625 - 50t^2 + t^4 \Leftrightarrow 36t^2 = 0 \Leftrightarrow t = 0 \Rightarrow x = y = 4.$$

Vậy hệ có nghiệm duy nhất $(x; y) = (4; 4)$.

**Cách giải sáng tạo.** Hệ PT đã cho tương đương với

$$\begin{cases} \sqrt{x^2 + x + y + 1} + \sqrt{y^2 + x + y + 1} = 10 \\ x + y = 8 \end{cases} \Leftrightarrow \begin{cases} \sqrt{x^2 + 9} + \sqrt{y^2 + 9} = 10 & (*) \\ x + y = 8. \end{cases}$$

Đặt $\begin{cases} \vec{u} = (x; 3) \\ \vec{v} = (y; 3) \\ \vec{u} + \vec{v} = (8; 6) \end{cases} \Rightarrow \begin{cases} |\vec{u}| = \sqrt{x^2 + 9} \\ |\vec{v}| = \sqrt{y^2 + 9} \\ |\vec{u} + \vec{v}| = \sqrt{8^2 + 6^2} = 10. \end{cases}$

Áp dụng bất đẳng thức $|\vec{u}| + |\vec{v}| \ge |\vec{u} + \vec{v}| \Leftrightarrow \sqrt{x^2 + 9} + \sqrt{y^2 + 9} \ge 10$ $(**)$.

Từ $(*)$ và $(**)$ ta thấy đẳng thức xảy ra khi và chỉ khi hai vectơ $\vec{u}, \vec{v}$ cùng phương, tức là

$$\begin{cases} x = y \\ x + y = 8 \end{cases} \Leftrightarrow \begin{cases} x = 4 \\ y = 4. \end{cases} \quad \blacksquare$$

*Bài luyện tập.* Giải các hệ phương trình sau:

1) $\begin{cases} \sqrt{3x} + \sqrt{3y} = 6 \\ \sqrt{3x + 7} + \sqrt{3y + 7} = 8; \end{cases}$ &emsp;
2) $\begin{cases} \sqrt{x + 1} + \sqrt{y - 1} = 4 \\ \sqrt{x + 6} + \sqrt{y + 4} = 6; \end{cases}$ &emsp;
3) $\begin{cases} \sqrt{x} + \sqrt{y} = 10 \\ \sqrt{x + 24} + \sqrt{y + 24} = 14. \end{cases}$

**Bài toán 2.** *Giải hệ phương trình*

$$\begin{cases} x + y - \sqrt{xy} = 3 \\ \sqrt{x + 1} + \sqrt{y + 1} = 4. \end{cases}$$

*(Đại học, Cao đẳng khối A, năm 2006)*

**Cách giải thông thường.** ĐK $xy \ge 0$, $x \ge -1$, $y \ge -1$. Đặt $t = \sqrt{xy} \ge 0$ (với $t \ge 0$). Bình phương hai vế của PT thứ hai của hệ ta được PT tương đương

$$x + y + 2 + 2\sqrt{xy + x + y + 1} = 16. \tag{1}$$

Thay $xy = t^2$, $x + y = 3 + \sqrt{xy} = 3 + t$ vào (1) ta được $2\sqrt{t^2 + t + 4} = 11 - t$

$$\Leftrightarrow \begin{cases} 0 \le t \le 11 \\ 4(t^2 + t + 4) = 121 - 22t + t^2 \end{cases} \Leftrightarrow \begin{cases} 0 \le t \le 11 \\ 3t^2 + 26t - 105 = 0 \end{cases} \Leftrightarrow t = 3.$$

Suy ra $\begin{cases} x + y = 6 \\ xy = 9 \end{cases} \Leftrightarrow x = y = 3$. Vậy hệ có nghiệm duy nhất $(x; y) = (3; 3)$.

**Cách giải sáng tạo.** ĐK $xy \ge 0, x \ge -1, y \ge -1$. Từ PT thứ nhất kết hợp với điều kiện suy ra $x \ge 0, y \ge 0$. Áp dụng BĐT Cauchy, ta có

$$x + y = \sqrt{xy} + 3 \le \frac{x + y}{2} + 3 \Rightarrow x + y \le 6. \tag{*}$$

Từ PT thứ hai ta có

$$4 = \sqrt{x + 1} + \sqrt{y + 1} \le \sqrt{2\bigl((x + 1) + (y + 1)\bigr)} = \sqrt{2(x + y + 2)} \le \sqrt{2(6 + 2)} = 4 \quad (\text{do } (*)).$$

Suy ra $\begin{cases} x + y = 6 \\ \sqrt{x + 1} = \sqrt{y + 1} \end{cases} \Leftrightarrow \begin{cases} x + y = 6 \\ x = y \end{cases} \Leftrightarrow x = y = 3$. $\blacksquare$

*Bài luyện tập.* Giải các hệ phương trình sau:

1) $\begin{cases} 3(x + y) - 2\sqrt{xy} = 8 \\ \sqrt{x + 7} + \sqrt{y + 7} = 6; \end{cases}$ &emsp;
2) $\begin{cases} (2x + 3)\sqrt{4x - 1} + (2y + 3)\sqrt{4y - 1} = 2\sqrt{(2x + 3)(2y + 3)} \\ x + y = 4xy; \end{cases}$

3) $\begin{cases} x + 2y - 3z = 4 \\ \sqrt{4 - x^2} + \sqrt{1 - 4y^2} + \sqrt{25 - 9z^2} = 4\sqrt{3}; \end{cases}$ &emsp;
4) $\begin{cases} x = 2y^3 - 6y - 2 \\ y = -x^3 + 3x + 4. \end{cases}$

**Bài toán 3.** *Giải phương trình*

$$3x^2 + 6x - 3 = \sqrt{\frac{x + 7}{3}}.$$

*(Thi HSG lớp 10 Vĩnh Phúc năm 2012)*

**Cách giải thông thường.** ĐK $x \ge -7$. Đặt $t = \sqrt{\dfrac{x + 7}{3}} \ge 0$. Ta được hệ PT

$$\begin{cases} 3x^2 + 6x - 3 = t \\ 3t^2 - 7 = x. \end{cases} \tag{I}$$

Đặt $y = x + 1$, hệ (I) trở thành

$$\begin{cases} 3y^2 - 6 = t \\ 3t^2 - 6 = y \end{cases} \Leftrightarrow \begin{cases} 3y^2 - 6 = t & (*) \\ (y - t)(3y + 3t + 1) = 0. & (**) \end{cases}$$

Từ $(**)$ ta được $\left[\begin{array}{l} t = y \\ 3t = -1 - 3y. \end{array}\right.$

- Nếu $t = y$ thay vào PT $(*)$ được $y = \dfrac{-1 \pm \sqrt{73}}{6}$ (nguyên bản ghi mẫu $2$), kết hợp với ĐK $t \ge 0$ ta được nghiệm $x = \dfrac{-5 + \sqrt{73}}{6}$.
- Nếu $3t = -3y - 1$ thay vào PT $(*)$ được $y = \dfrac{-1 \pm \sqrt{69}}{6}$, kết hợp với ĐK $t \ge 0$ ta được nghiệm $x = \dfrac{-7 - \sqrt{69}}{6}$.

Vậy tập nghiệm của PT đã cho là $\left\{\dfrac{-5 + \sqrt{73}}{6}; \dfrac{-7 - \sqrt{69}}{6}\right\}$.

**Cách giải sáng tạo.** ĐK $x \ge -7$. Khi đó PT

$$\Leftrightarrow 3x^2 + 6x - 3 = \sqrt{\frac{3x + 21}{9}} \Leftrightarrow 9x^2 + 18x - 9 = \sqrt{3x + 21}$$

$$\Leftrightarrow 9x^2 + 21x + \frac{49}{4} = 3x + 21 + \sqrt{3x + 21} + \frac{1}{4} \Leftrightarrow \left(3x + \frac{7}{2}\right)^2 = \left(\sqrt{3x + 21} + \frac{1}{2}\right)^2$$

$$\Leftrightarrow \left[\begin{array}{l} \sqrt{3x + 21} + \dfrac{1}{2} = 3x + \dfrac{7}{2} \\ \sqrt{3x + 21} + \dfrac{1}{2} = -\left(3x + \dfrac{7}{2}\right) \end{array}\right. \Leftrightarrow \left[\begin{array}{l} \sqrt{3x + 21} = 3x + 3 & (*) \\ \sqrt{3x + 21} = -3x - 4. & (**) \end{array}\right.$$

$$(*) \Leftrightarrow \begin{cases} x \ge -1 \\ 3x^2 + 5x - 4 = 0 \end{cases} \Leftrightarrow x = \frac{-5 + \sqrt{73}}{6} \text{ (t/m ĐK)}.$$

$$(**) \Leftrightarrow \begin{cases} x \le -\dfrac{4}{3} \\ 9x^2 + 21x - 5 = 0 \end{cases} \Leftrightarrow x = \frac{-7 - \sqrt{69}}{6} \text{ (t/m ĐK)}.$$

Vậy tập nghiệm của PT đã cho là $\left\{\dfrac{-5 + \sqrt{73}}{6}; \dfrac{-7 - \sqrt{69}}{6}\right\}$. $\blacksquare$

*Bài luyện tập.* Giải các phương trình sau:

1) $7x^2 + 7x = \sqrt{\dfrac{4x + 9}{28}}$; &emsp;
2) $2x^2 + 4x = \sqrt{\dfrac{x + 3}{2}}$; &emsp;
3) $27x^2 + 18x = \sqrt{x + \dfrac{4}{3}}$.
