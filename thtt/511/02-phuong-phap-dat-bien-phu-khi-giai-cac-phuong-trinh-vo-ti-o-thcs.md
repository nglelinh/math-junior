---
layout: thtt_article
title: "Phương pháp đặt biến phụ khi giải các phương trình vô tỷ ở Trung học cơ sở"
slug: 02-phuong-phap-dat-bien-phu-khi-giai-cac-phuong-trinh-vo-ti-o-thcs
section: "Dành cho Trung học Cơ sở"
author: "NGƯT Nguyễn Tam Sơn (Thường Tín, Hà Nội)"
issue: 511
month: "01"
year: 2020
magazine_pages: "9–11"
pages: [11, 12, 13]
lang: vi
permalink: /thtt/511/02-phuong-phap-dat-bien-phu-khi-giai-cac-phuong-trinh-vo-ti-o-thcs/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/photos/header-danh-cho-thcs.webp' | relative_url }}" alt="Mục Dành cho Trung học Cơ sở">
</figure>

Khi bồi dưỡng học sinh giỏi toán ở lớp 9 THCS ta thường gặp các bài phương trình vô tỷ mà việc giải nó phải sử dụng phương pháp đặt biến phụ. Các phương trình vô tỷ ấy thường có hoặc ta tạo ra được các biểu thức hoặc các biểu thức trong căn chứa biến giống nhau. Ta sẽ thay các biểu thức ấy bằng một hoặc nhiều biến phụ thích hợp để giải phương trình. Sau đây là một vài ví dụ.

**Thí dụ 1.** *Giải phương trình:*

$$\sqrt{8 + \sqrt{x - 5}} + \sqrt{5 - \sqrt{x - 5}} = 5 \quad (1)$$

**Lời giải.** ĐK: $5 \le x \le 30$. Đặt $\sqrt{x - 5} = y$, khi đó $y \ge 0$ và ta có:

$$\begin{aligned}
(1) &\Leftrightarrow \sqrt{8 + y} + \sqrt{5 - y} = 5 \\
&\Leftrightarrow 8 + y + 5 - y + 2\sqrt{(8 + y)(5 - y)} = 25 \\
&\Leftrightarrow \sqrt{(8 + y)(5 - y)} = 6 \\
&\Leftrightarrow 40 - 3y - y^2 = 36 \\
&\Leftrightarrow y^2 + 3y - 4 = 0 \Leftrightarrow \left[\begin{array}{l} y = 1 \\ y = -4 \end{array}\right.
\end{aligned}$$

Nghiệm $y = 1$ thỏa mãn ĐK. Khi đó, ta có $\sqrt{x - 5} = 1 \Leftrightarrow x = 6$. Vậy phương trình (1) có nghiệm là $x = 6$.

**Thí dụ 2.** *Giải phương trình:*

$$\sqrt{x^2 - 5x + 13} + x^2 + 1 = 5x \quad (1)$$

**Lời giải.** ĐK: $x \in \mathbb{R}$ vì $x^2 - 5x + 13 = \left(x - \dfrac{5}{2}\right)^2 + \dfrac{27}{4} \ge 0, \forall x$.

$$(1) \Leftrightarrow \sqrt{x^2 - 5x + 13} + x^2 - 5x + 13 = 12 \quad (2)$$

Đặt $\sqrt{x^2 - 5x + 13} = z$, khi đó $z \ge 0$ và

$$(2) \Leftrightarrow z^2 + z - 12 = 0 \Leftrightarrow \left[\begin{array}{l} z = -4 \\ z = 3 \end{array}\right.$$

Nghiệm $z = 3$ thỏa mãn $z \ge 0$. Khi đó ta có:

$$\sqrt{x^2 - 5x + 13} = 3 \Leftrightarrow \left[\begin{array}{l} x = 4 \\ x = 1 \end{array}\right.$$

Vậy PT (1) có hai nghiệm: $x = 1; x = 4$.

**Thí dụ 3.** *Giải phương trình:*

$$\sqrt{\frac{x}{x + 2} + 1} - \sqrt{\frac{1}{2} + \frac{1}{2(x + 1)}} = \frac{7}{12} \quad (1)$$

**Lời giải.** ĐK: $\left[\begin{array}{l} x > -1 \\ x < -2 \end{array}\right.$. Biến đổi:

$$(1) \Leftrightarrow \sqrt{\frac{2(x + 1)}{x + 2}} - \sqrt{\frac{x + 2}{2(x + 1)}} = \frac{7}{12} \quad (2)$$

Đặt $\sqrt{\dfrac{2(x + 1)}{x + 2}} = u > 0$. Khi đó $\sqrt{\dfrac{x + 2}{2(x + 1)}} = \dfrac{1}{u} > 0$ và (2) trở thành:

$$u - \frac{1}{u} = \frac{7}{12} \Leftrightarrow 12u^2 - 7u - 12 = 0 \Leftrightarrow (3u - 4)(4u + 3) = 0 \Leftrightarrow \left[\begin{array}{l} u = \dfrac{4}{3} \\ u = -\dfrac{3}{4} \end{array}\right.$$

Do $u > 0$ nên $\sqrt{\dfrac{2(x + 1)}{x + 2}} = \dfrac{4}{3} \Leftrightarrow 18x + 18 = 16x + 32 \Leftrightarrow 2x = 14 \Leftrightarrow x = 7$. Vậy phương trình (1) có nghiệm là $x = 7$.

**Thí dụ 4.** *Giải phương trình:*

$$\sqrt{x^2 + 6x + 12} + \sqrt{x^2 + 6x + 8} = \sqrt{2(x^2 + 6x + 10)} \quad (1)$$

**Lời giải.** ĐK: $x^2 + 6x + 8 = (x + 3)^2 - 1 \ge 0 \Leftrightarrow |x + 3| \ge 1 \Leftrightarrow \left[\begin{array}{l} x \ge -2 \\ x \le -4 \end{array}\right.$.

Đặt $x^2 + 6x + 10 = t$, với ĐK trên thì $t \ge 2$ và (1) trở thành:

$$\sqrt{t + 2} + \sqrt{t - 2} = \sqrt{2t} \Leftrightarrow t + 2 + t - 2 + 2\sqrt{t^2 - 4} = 2t \Leftrightarrow \sqrt{t^2 - 4} = 0 \Leftrightarrow \left[\begin{array}{l} t = -2 \\ t = 2 \end{array}\right.$$

Nghiệm $t = 2$ thỏa mãn ĐK. Khi đó ta có:

$$x^2 + 6x + 10 = 2 \Leftrightarrow \left[\begin{array}{l} x = -4 \\ x = -2 \end{array}\right.$$

Vậy PT (1) có hai nghiệm: $x = -2; x = -4$.

**Thí dụ 5.** *Giải phương trình:*

$$\sqrt{x + 4(1 - \sqrt{x - 1}) - 1} + \sqrt{x + 6(1 - \sqrt{x - 1}) + 2} = 1 \quad (1)$$

**Lời giải.** ĐK: $x \ge 1$. Đặt $\sqrt{x - 1} = y \ge 0$, khi đó $x - 1 = y^2$ và

$$(1) \Leftrightarrow \sqrt{x - 1 - 4\sqrt{x - 1} + 4} + \sqrt{x - 1 - 6\sqrt{x - 1} + 9} = 1$$

hay $\sqrt{y^2 - 4y + 4} + \sqrt{y^2 - 6y + 9} = 1 \Leftrightarrow \sqrt{(y - 2)^2} + \sqrt{(y - 3)^2} = 1 \Leftrightarrow |y - 2| + |y - 3| = 1 \quad (2)$.

Lập bảng xét giá trị tuyệt đối:

| $y$ | $0 \le y \le 2$ | $2 \le y \le 3$ | $y \ge 3$ |
| :--- | :---: | :---: | :---: |
| $\|y - 2\|$ | $2 - y$ | $y - 2$ | $y - 2$ |
| $\|y - 3\|$ | $3 - y$ | $3 - y$ | $y - 3$ |

- Với $0 \le y \le 2$ thì $(2) \Leftrightarrow 2 - y + 3 - y = 1 \Leftrightarrow y = 2$.
- Với $2 \le y \le 3$ thì $(2) \Leftrightarrow y - 2 + 3 - y = 1 \Leftrightarrow 0y = 0$, đúng $\forall y : 2 \le y \le 3$.
- Với $y \ge 3$ thì $(2) \Leftrightarrow y - 2 + y - 3 = 1 \Leftrightarrow y = 3$.

Vậy nghiệm của (2) là $2 \le y \le 3$ hay $2 \le \sqrt{x - 1} \le 3 \Leftrightarrow 5 \le x \le 10$. Vậy PT (1) có nghiệm: $5 \le x \le 10$.

**Thí dụ 6.** *Giải phương trình:*

$$(\sqrt{x + 2020} - \sqrt{x - 2019})\left(1 + \sqrt{x^2 + x - 2019 \cdot 2020}\right) = 4039 \quad (1)$$

**Lời giải.** ĐK: $x \ge 2019$. Khi đó (1) tương đương với:

$$(\sqrt{x + 2020} - \sqrt{x - 2019})\left[1 + \sqrt{(x + 2020)(x - 2019)}\right] = (x + 2020) - (x - 2019) \quad (2).$$

Đặt $\sqrt{x + 2020} = y; \sqrt{x - 2019} = z$ thì $y > 0$ và $z \ge 0$. Khi đó (2) trở thành:

$$(y - z)(1 + yz) = y^2 - z^2 \Leftrightarrow (y - z)(1 + yz - y - z) = 0 \Leftrightarrow (y - z)(y - 1)(z - 1) = 0$$

$$\Leftrightarrow \left[\begin{array}{l} y = z \\ (y - 1)(z - 1) = 0 \end{array}\right.$$

- Với $y = z$, ta có $\sqrt{x + 2020} = \sqrt{x - 2019}$. PT này vô nghiệm.
- Với $(y - 1)(z - 1) = 0 \Leftrightarrow \left[\begin{array}{l} y = 1 \\ z = 1 \end{array}\right. \Rightarrow \left[\begin{array}{l} \sqrt{x + 2020} = 1 \\ \sqrt{x - 2019} = 1 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = -2019 \\ x = 2020 \end{array}\right.$

$x = 2020$ thỏa mãn ĐK là nghiệm của PT (1).

**Thí dụ 7.** *Giải phương trình:*

$$\sqrt{10x - 1} + \sqrt{25x^2 - 1} = 10x - 25x^2 \quad (1)$$

**Lời giải.** ĐK: $x \ge \dfrac{1}{5}$. Đặt $\sqrt{10x - 1} = p; \sqrt{25x^2 - 1} = q$ thì $p > 0$ và $q \ge 0$. Ta có:

$$p^2 - q^2 = 10x - 1 - 25x^2 + 1 = 10x - 25x^2.$$

Khi đó (1) có dạng:

$$p + q = p^2 - q^2 \Leftrightarrow (p + q)(p - q - 1) = 0 \Leftrightarrow \left[\begin{array}{l} p + q = 0 \\ p = q + 1 \end{array}\right.$$

- Với $p + q = 0$: không xảy ra vì $p > 0$ và $q \ge 0$.
- Với $p = q + 1 \Rightarrow \sqrt{10x - 1} = \sqrt{25x^2 - 1} + 1 \Leftrightarrow 10x - 1 = 25x^2 - 1 + 2\sqrt{25x^2 - 1} + 1$

$$\Leftrightarrow 0 = (5x - 1)^2 + 2\sqrt{25x^2 - 1} \Leftrightarrow \begin{cases} 5x - 1 = 0 \\ 25x^2 - 1 = 0 \end{cases} \Leftrightarrow x = \frac{1}{5} \quad (\text{thỏa mãn ĐK}).$$

Vậy nghiệm của PT (1) là $x = \dfrac{1}{5}$.

**Thí dụ 8.** *Giải phương trình:*

$$(\sqrt{2 + x} + \sqrt{2 - x})\left(4 + 2\sqrt{4 - x^2}\right) = 8 \quad (1)$$

**Lời giải.** ĐK: $-2 \le x \le 2$. Đặt $\sqrt{2 + x} + \sqrt{2 - x} = y$ thì $y > 0$. Khi đó:

$$y^2 = 2 + x + 2 - x + 2\sqrt{4 - x^2} = 4 + 2\sqrt{4 - x^2}.$$

$$(1) \Rightarrow y^3 = 8 \Leftrightarrow y = 2 \Leftrightarrow y^2 = 4 \Rightarrow 4 + 2\sqrt{4 - x^2} = 4 \Leftrightarrow 2\sqrt{4 - x^2} = 0 \Leftrightarrow \left[\begin{array}{l} x = -2 \\ x = 2 \end{array}\right.$$

Vậy PT (1) có hai nghiệm: $x = -2; x = 2$.

**Thí dụ 9.** *Giải phương trình:*

$$\sqrt[3]{3x + 2} + \sqrt[3]{2x - 9} + \sqrt[3]{30 - 4x} - \sqrt[3]{x + 23} = 0 \quad (1)$$

**Lời giải.** ĐK: $x \in \mathbb{R}$. Đặt $\sqrt[3]{3x + 2} = y; \sqrt[3]{2x - 9} = z; \sqrt[3]{30 - 4x} = t$. Ta có $3x + 2 = y^3; 2x - 9 = z^3; 30 - 4x = t^3$, nên $y^3 + z^3 + t^3 = 3x + 2 + 2x - 9 + 30 - 4x = x + 23$. Từ (1) ta có:

$$y + z + t = \sqrt[3]{x + 23} \Leftrightarrow (y + z + t)^3 = x + 23 = y^3 + z^3 + t^3 \quad (2).$$

Ta biết rằng (bạn đọc tự chứng minh):

$$(y + z + t)^3 = y^3 + z^3 + t^3 + 3(y + z)(z + t)(t + y) \quad (3)$$

nên từ (2) và (3) suy ra $3(y + z)(z + t)(t + y) = 0$

$$\Leftrightarrow \left[\begin{array}{l} y + z = 0 \\ z + t = 0 \\ t + y = 0 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} y^3 + z^3 = 0 \\ z^3 + t^3 = 0 \\ t^3 + y^3 = 0 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} 3x + 2 + 2x - 9 = 0 \\ 2x - 9 + 30 - 4x = 0 \\ 30 - 4x + 3x + 2 = 0 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = 1{,}4 \\ x = 10{,}5 \\ x = 32 \end{array}\right.$$

Vậy tập nghiệm của phương trình (1) là $S = \{1{,}4;\; 10{,}5;\; 32\}$.

## II. Một số bài tập vận dụng

1. Giải phương trình: $\sqrt{6 - \sqrt{x - 2}} + \sqrt{14 + \sqrt{x - 2}} = 6$.

2. Giải phương trình:
   a) $\sqrt{4x^2 - 6x + 5} + 4x^2 = 6x + 7$;
   b) $x^2 - \sqrt{8(x^2 - 3x + 4)} = 3(x - 2)$.

3. Giải các phương trình:
   a) $\sqrt{\dfrac{5x + 1}{2x - 5}} + \sqrt{\dfrac{2x - 5}{5x + 1}} = \dfrac{17}{4}$;
   b) $\sqrt{\dfrac{x - 1}{x + 2}} + \dfrac{1}{4} = \dfrac{3}{x + 2}$.

4. Giải phương trình: $\sqrt{x^2 + 4x - 5} + \sqrt{x^2 + 4x + 15} = \sqrt{2(x^2 + 4x + 29)}$.

5. Giải phương trình: $\sqrt{x - 2 + \sqrt{2x - 5}} + \sqrt{x + 2 + 3\sqrt{2x - 5}} = 7\sqrt{2}$.

6. Giải phương trình:
   a) $(\sqrt{x + 6} - \sqrt{x - 2})\left(1 + \sqrt{x^2 + 4x - 12}\right) = 8$. *(Đề thi tuyển sinh vào lớp 10 THPT chuyên tỉnh Nam Định năm học 2014 – 2015).*
   b) $\sqrt{x + 5} + 2x\sqrt{x + 2} = 2x + \sqrt{x^2 + 7x + 10}$.

7. Giải phương trình:
   a) $\sqrt{6x - 1} + \sqrt{9x^2 - 1} = 6x - 9x^2$. *(Thi học sinh giỏi lớp 9, tỉnh Nghệ An năm học 2014 – 2015).*
   b) $x + 2\sqrt{2020 - x} = 2\sqrt{x - 2010} + \sqrt{(2020 - x)(x - 2010)} + 2010$.

8. Giải phương trình: $\left(\sqrt{1 + x^2} + \sqrt{1 - x^2}\right)\left(1 + \sqrt{1 - x^4}\right) = 4$.

9. Giải phương trình: $\sqrt[3]{x - 2} + \sqrt[3]{x - 9} - \sqrt[3]{x^2 - 11x + 18} = 1$.

> **Xuân Canh Tý (Bài thơ xướng)** — *Tâm tình với chuột và ngẫm về nghề nhà giáo*
>
> Trách chi em chuột chạy cùng sào
> Lòng đã say rồi, dạ chẳng nao
> Yêu nghiệp dạy người, tri thức mở
> Chuộng nghề tầm chữ kĩ năng cao
> Trí khôn xếp Tý đầu hàng giáp
> Cần mẫn bình chàng nhất tốp sao
> Sư phạm hướng vươn tầm hội nhập
> Cổng trường giang rộng đón ta vào.
>
> — *Đào Tam (Đại học Vinh), 8.12.2019*
