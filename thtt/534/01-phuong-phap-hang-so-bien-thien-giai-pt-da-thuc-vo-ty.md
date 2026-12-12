---
layout: thtt_article
title: "Sử dụng phương pháp hằng số biến thiên để giải phương trình đa thức và phương trình vô tỷ"
slug: phuong-phap-hang-so-bien-thien-giai-pt-da-thuc-vo-ty
section: "Dành cho Trung học Cơ sở"
author: "Trịnh Phong Quang (GV THCS Phú Lộc, Nho Quan, Ninh Bình)"
issue: 534
month: 12
year: 2021
magazine_pages: "1–4"
pages: "1–4"
lang: vi
permalink: /thtt/534/phuong-phap-hang-so-bien-thien-giai-pt-da-thuc-vo-ty/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/photos/sec-thcs.webp' | relative_url }}" alt="Dành cho Trung học Cơ sở">
</figure>

Trong quá trình giải toán về phương trình (PT) đa thức bậc cao hoặc PT vô tỉ, tùy thuộc đặc thù của bài toán mà ta có thể tráo đổi vai trò của ẩn với hệ số hoặc với tham số rồi chỉ dùng kiến thức giải phương trình bậc hai ta sẽ giải quyết được những bài toán một cách dễ dàng, mặc dù những bài toán này có những cách giải khác phải dùng kiến thức cao hơn. Sau đây là các thí dụ minh họa cho phương pháp.

**Thí dụ 1.** *Giải phương trình $x^4 - 8x^2 + x + 12 = 0\ (1)$.*

**Lời giải.** PT $(1) \Leftrightarrow 4^2 - (2x^2 + 1) \cdot 4 + x^4 + x = 0\ (2)$. Coi $(2)$ là PT bậc hai với ẩn là $4$. Ta có:
$$\Delta = (2x^2 + 1)^2 - 4(x^4 + x) = 4x^2 - 4x + 1 = (2x - 1)^2.$$
PT có hai nghiệm:
$$\left[\begin{array}{l} 4 = \dfrac{2x^2 + 1 - 2x + 1}{2} \\[6pt] 4 = \dfrac{2x^2 + 1 + 2x - 1}{2} \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x^2 - x - 3 = 0 \\ x^2 + x - 4 = 0 \end{array}\right. \Rightarrow \left[\begin{array}{l} x = \dfrac{1 \pm \sqrt{13}}{2} \\[6pt] x = \dfrac{-1 \pm \sqrt{17}}{2} \end{array}\right.$$
Vậy PT đã cho có tập nghiệm là $S = \left\{\dfrac{-1 - \sqrt{17}}{2};\ \dfrac{-1 + \sqrt{17}}{2};\ \dfrac{1 - \sqrt{13}}{2};\ \dfrac{1 + \sqrt{13}}{2}\right\}$.

**Thí dụ 2.** *Giải phương trình $x^4 - 22x^2 - x - 110 = 0\ (1)$.*

**Lời giải.** Ta có $(1) \Leftrightarrow x^4 - 22x^2 - x + 11^2 - 11 = 0 \Leftrightarrow 11^2 - (2x^2 + 1) \cdot 11 + x^4 - x = 0\ (2)$.
PT $(2)$ là PT bậc hai với ẩn là $11$. Ta có $\Delta = (2x^2 + 1)^2 - 4(x^4 - x) = 4x^2 + 4x + 1 = (2x + 1)^2$.
Khi đó PT có hai nghiệm:
$$\left[\begin{array}{l} 11 = \dfrac{2x^2 + 1 + 2x + 1}{2} \\[6pt] 11 = \dfrac{2x^2 + 1 - 2x - 1}{2} \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x^2 + x - 10 = 0 \\ x^2 - x - 11 = 0 \end{array}\right. \Rightarrow \left[\begin{array}{l} x = \dfrac{-1 \pm \sqrt{41}}{2} \\[6pt] x = \dfrac{1 \pm 3\sqrt{5}}{2} \end{array}\right.$$
Vậy $S = \left\{\dfrac{-1 - \sqrt{41}}{2};\ \dfrac{-1 + \sqrt{41}}{2};\ \dfrac{1 - 3\sqrt{5}}{2};\ \dfrac{1 + 3\sqrt{5}}{2}\right\}$.

**Thí dụ 3** *(Trích đề thi ĐH Công Đoàn 1996)*. *Giải phương trình $x = 5 - (5 - x^2)^2\ (1)$.*

**Lời giải.** $(1) \Leftrightarrow x = 5 - (5^2 - 10x^2 + x^4) \Leftrightarrow 5^2 - (2x^2 + 1) \cdot 5 + x^4 + x = 0\ (2)$.
Coi $(2)$ là PT bậc hai có ẩn là $5$, ta có $\Delta = (2x^2 + 1)^2 - 4(x^4 + x) = (2x - 1)^2$.
PT $(2)$ có hai nghiệm:
$$\left[\begin{array}{l} 5 = \dfrac{2x^2 + 1 - 2x + 1}{2} \\[6pt] 5 = \dfrac{2x^2 + 1 + 2x - 1}{2} \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x^2 - x - 4 = 0 \\ x^2 + x - 5 = 0 \end{array}\right. \Rightarrow \left[\begin{array}{l} x = \dfrac{1 \pm \sqrt{17}}{2} \\[6pt] x = \dfrac{-1 \pm \sqrt{21}}{2} \end{array}\right.$$
Vậy $S = \left\{\dfrac{1 - \sqrt{17}}{2};\ \dfrac{1 + \sqrt{17}}{2};\ \dfrac{-1 - \sqrt{21}}{2};\ \dfrac{-1 + \sqrt{21}}{2}\right\}$.

**Thí dụ 4.** *Giải phương trình $x + 3(2 - 3x^2)^2 = 2\ (1)$.*

**Lời giải.** PT $(1) \Leftrightarrow x + 3 \cdot 2^2 - 36x^2 + 27x^4 = 2 \Leftrightarrow 3 \cdot 2^2 - (18x^2 + 1) \cdot 2 + 27x^4 + x = 0\ (2)$.
Coi $(2)$ là PT bậc hai có ẩn là $2$, ta có $\Delta = (18x^2 + 1)^2 - 4 \cdot 3 \cdot (27x^4 + x) = 36x^2 - 12x + 1 = (6x - 1)^2$.
PT $(2)$ có hai nghiệm:
$$\left[\begin{array}{l} 2 = \dfrac{18x^2 + 1 + 6x - 1}{6} \\[6pt] 2 = \dfrac{18x^2 + 1 - 6x + 1}{6} \end{array}\right. \Leftrightarrow \left[\begin{array}{l} 3x^2 + x - 2 = 0 \\ 9x^2 - 3x - 5 = 0 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = -1;\ x = \dfrac{2}{3} \\[6pt] x = \dfrac{1 \pm \sqrt{21}}{6} \end{array}\right.$$
Vậy $S = \left\{\dfrac{1 - \sqrt{21}}{6};\ \dfrac{1 + \sqrt{21}}{6};\ -1;\ \dfrac{2}{3}\right\}$.

**Thí dụ 5.** *Giải phương trình $x^6 - 7x^2 + \sqrt{6} = 0\ (1)$.*

**Lời giải.** Đặt $a = \sqrt{6}$. Khi đó PT $(1)$ trở thành $x^6 - (a^2 + 1)x^2 + a = 0 \Leftrightarrow x^2 a^2 - a - x^6 + x^2 = 0\ (2)$.
Do $x = 0$ không là nghiệm của $(1)$ nên coi $(2)$ là PT bậc hai có ẩn là $a$, ta có:
$$\Delta = (-1)^2 - 4x^2(-x^6 + x^2) = 4x^8 - 4x^4 + 1 = (2x^4 - 1)^2.$$
PT $(2)$ có hai nghiệm:
$$\left[\begin{array}{l} a = x^2 \\ a = \dfrac{1 - x^4}{x^2} \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = \pm\sqrt{a} \\ x^4 + ax^2 - 1 = 0 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = \pm\sqrt[4]{6} \\[6pt] x = \pm\sqrt{\dfrac{\sqrt{10} - \sqrt{6}}{2}} \end{array}\right.$$
Vậy $S = \left\{\sqrt[4]{6};\ -\sqrt[4]{6};\ -\sqrt{\dfrac{\sqrt{10} - \sqrt{6}}{2}};\ \sqrt{\dfrac{\sqrt{10} - \sqrt{6}}{2}}\right\}$.

*Nhận xét.* Từ $(2)$ bằng phương pháp phân tích đa thức thành nhân tử ta có $(x^2 - a)(x^4 + ax^2 - 1) = 0$ từ đó ta tìm được các nghiệm như trên.

**Thí dụ 6.** *Giải phương trình $x^4 - 10x^3 - 2(m - 11)x^2 + 2(5m + 6)x + 2m + m^2 = 0\ (1)$ trong đó $m$ là tham số, $m > -6$.*

**Lời giải.** PT $(1)$ được viết lại dưới dạng:
$$m^2 - 2(x^2 - 5x - 1)m + x^4 - 10x^3 + 22x^2 + 12x = 0 \quad (2).$$
Coi PT $(2)$ là PT bậc hai có ẩn là $m$, ta có $\Delta' = (x^2 - 5x - 1)^2 - (x^4 - 10x^3 + 22x^2 + 12x) = (x - 1)^2$.
PT $(2)$ có hai nghiệm:
$$\left[\begin{array}{l} m = x^2 - 6x \\ m = x^2 - 4x - 2 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x^2 - 6x - m = 0 \quad (3) \\ x^2 - 4x - 2 - m = 0 \quad (4) \end{array}\right.$$
Giải $(3)$ được $x_1 = 3 + \sqrt{9 + m};\ x_2 = 3 - \sqrt{9 + m}$. Giải $(4)$ được $x_3 = 2 + \sqrt{6 + m};\ x_4 = 2 - \sqrt{6 + m}$.
Vậy PT $(1)$ có $4$ nghiệm $x_1, x_2, x_3, x_4$ như trên.

**Thí dụ 7.** *Giải phương trình $x^2 + x + 12\sqrt{x + 1} = 36\ (1)$.*

**Lời giải.** ĐK: $x \ge -1$. Khi đó $(1) \Leftrightarrow 6^2 - 2\sqrt{x + 1} \cdot 6 - x^2 - x = 0\ (2)$.
Coi PT $(2)$ là PT bậc hai có ẩn là $6$, ta có $\Delta' = (\sqrt{x + 1})^2 - (-x^2 - x) = (x + 1)^2$.
PT $(2)$ có hai nghiệm:
$$\left[\begin{array}{l} 6 = \sqrt{x + 1} + x + 1 \\ 6 = \sqrt{x + 1} - x - 1 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} \sqrt{x + 1} = 5 - x \quad (3) \\ \sqrt{x + 1} = 7 + x \quad (4) \end{array}\right.$$
- Giải $(3)$: $\begin{cases} x \le 5 \\ x^2 - 11x + 24 = 0 \end{cases} \Leftrightarrow x = 3$ (thỏa mãn ĐK).
- Giải $(4)$: $\begin{cases} x \ge -7 \\ x^2 + 13x + 48 = 0 \end{cases}$: vô nghiệm.

Vậy $S = \{3\}$.

**Thí dụ 8.** *Giải phương trình $12\sqrt{x + 1} + 9 = x^2\ (1)$.*

**Lời giải.** ĐK: $x \ge -1$. Ta có $(1) \Leftrightarrow 3^2 + 4\sqrt{x + 1} \cdot 3 - x^2 = 0\ (2)$.
Coi $(2)$ là PT bậc hai có ẩn là $3$: $\Delta' = 4(\sqrt{x + 1})^2 + x^2 = (x + 2)^2$.
PT $(2)$ có hai nghiệm:
$$\left[\begin{array}{l} 2\sqrt{x + 1} = x - 1 \quad (3) \\ 2\sqrt{x + 1} = -x - 5 \quad (4) \end{array}\right.$$
- Giải $(3)$: $\begin{cases} x \ge 1 \\ x^2 - 6x - 3 = 0 \end{cases} \Leftrightarrow x = 3 + 2\sqrt{3}$ (thỏa mãn ĐK).
- Giải $(4)$: $\begin{cases} x \le -5 \\ x^2 + 6x + 21 = 0 \end{cases}$: vô nghiệm.

Vậy $S = \{3 + 2\sqrt{3}\}$.

**Thí dụ 9.** *Giải phương trình $x^2 + \sqrt{x + 3} = 3\ (1)$.*

**Lời giải.** ĐK: $x \ge -3$. Ta có:
$$(1) \Leftrightarrow \sqrt{x + 3} = 3 - x^2 \Leftrightarrow \begin{cases} -\sqrt{3} \le x \le \sqrt{3} \\ 3^2 - (2x^2 + 1) \cdot 3 + x^4 - x = 0 \quad (2) \end{cases}.$$
Coi $(2)$ là PT bậc hai có ẩn là $3$: $\Delta = (2x^2 + 1)^2 - 4(x^4 - x) = (2x + 1)^2$.
PT $(2)$ có hai nghiệm: $\left[\begin{array}{l} x^2 + x - 2 = 0 \\ x^2 - x - 3 = 0 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = 1;\ x = -2 \\ x = \dfrac{1 \pm \sqrt{13}}{2} \end{array}\right.$
Đối chiếu với ĐK ta được tập nghiệm là $S = \left\{\dfrac{1 - \sqrt{13}}{2};\ 1\right\}$.

**Thí dụ 10.** *Giải phương trình $x + \sqrt{3 + \sqrt{x}} = 3\ (1)$.*

**Lời giải.** ĐK: $x \ge 0$. Khi đó:
$$(1) \Leftrightarrow \sqrt{3 + \sqrt{x}} = 3 - x \Leftrightarrow \begin{cases} 0 \le x \le 3 \\ 3^2 - (2x + 1) \cdot 3 + x^2 - \sqrt{x} = 0 \quad (2) \end{cases}.$$
Coi $(2)$ là PT bậc hai có ẩn là $3$: $\Delta = (2x + 1)^2 - 4(x^2 - \sqrt{x}) = (2\sqrt{x} + 1)^2$.
PT $(2)$ có nghiệm $\left[\begin{array}{l} x + \sqrt{x} - 2 = 0 \quad (3) \\ x - \sqrt{x} - 3 = 0 \quad (4) \end{array}\right.$
- Giải $(3)$: $\sqrt{x} = 1 \Rightarrow x = 1$ (thỏa mãn ĐK $0 \le x \le 3$).
- Giải $(4)$: $\sqrt{x} = \dfrac{1 + \sqrt{13}}{2} \Leftrightarrow x = \dfrac{7 + \sqrt{13}}{2}$ (loại).

Vậy $S = \{1\}$.

**Thí dụ 11.** *Giải phương trình $729x^4 + 8\sqrt{1 - x^2} = 36\ (1)$.*

**Lời giải.** ĐK: $-1 \le x \le 1$. Đặt $t = \sqrt{1 - x^2},\ 0 \le t \le 1$. PT $(1)$ trở thành:
$$729(1 - t^2)^2 + 8t = 36 \Leftrightarrow 9 \cdot 9^2 - 2(2 + 81t^2) \cdot 9 + 729t^4 + 8t = 0 \quad (2).$$
Coi PT $(2)$ là PT bậc hai có ẩn là $9$:
$$\Delta' = (2 + 81t^2)^2 - 9(729t^4 + 8t) = 324t^2 - 72t + 4 = 4(9t - 1)^2.$$
Khi đó PT $(2)$ có nghiệm: $\left[\begin{array}{l} 9t^2 + 2t - 9 = 0 \quad (3) \\ 81t^2 - 18t - 77 = 0 \quad (4) \end{array}\right.$
- Giải $(3)$: $t = \dfrac{-1 + \sqrt{82}}{9}$ (nhận), suy ra $\sqrt{1 - x^2} = \dfrac{-1 + \sqrt{82}}{9} \Leftrightarrow x = \pm\dfrac{1}{9}\sqrt{-2 + 2\sqrt{82}}$.
- Giải $(4)$: $t = \dfrac{1 \pm \sqrt{78}}{9}$ (đều loại).

Vậy $S = \left\{\dfrac{1}{9}\sqrt{-2 + 2\sqrt{82}};\ -\dfrac{1}{9}\sqrt{-2 + 2\sqrt{82}}\right\}$.

## Bài tập áp dụng

Giải các phương trình sau:
1. $x^4 + 2x^3 + 8x^2 - 16 = 0$.
2. $x^4 - 10x^2 - x + 20 = 0$.
3. $x = 4 - (4 - x^2)^2$.
4. $x^2 + \sqrt{x + 5} = 5$.
5. $x^2 = 2 + \sqrt{2 - x}$.
6. $\sqrt{3 + \sqrt{3 + x}} = x$.
7. Với mỗi số thực $a$, gọi $x_a$ là nghiệm của phương trình $x^4 + 2x^2 + 2ax + a^2 + 2a + 1 = 0$. Tìm $a$ để $x_a$ nhận giá trị bé nhất.
