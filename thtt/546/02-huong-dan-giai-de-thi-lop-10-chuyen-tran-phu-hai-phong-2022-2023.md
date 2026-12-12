---
layout: thtt_article
title: "Hướng dẫn giải đề thi vào lớp 10 Trường THPT chuyên Trần Phú, Hải Phòng năm học 2022–2023"
slug: "02-huong-dan-giai-de-thi-lop-10-chuyen-tran-phu-hai-phong-2022-2023"
section: "Đề thi & Lời giải"
author: "Lê Đức Thịnh (GV THPT chuyên Trần Phú, Hải Phòng) — Giới thiệu"
issue: 546
month: 12
year: 2022
magazine_pages: "11–13"
pages: "11–13"
lang: vi
permalink: /thtt/546/huong-dan-giai-de-thi-lop-10-chuyen-tran-phu-hai-phong-2022-2023/
---

**Bài 1.** 1) *Cho biểu thức*
$$A = \frac{x + 4}{\sqrt{x} } + \frac{x\sqrt{x} - 8}{x - 2\sqrt{x} } + \frac{x^2 - 2x\sqrt{x} + 8\sqrt{x} - 16}{4\sqrt{x} - x\sqrt{x} } \quad (\text{với } x > 0, x \ne 4).$$
*Rút gọn biểu thức $A$ và chứng minh $A > 8$.*

2) *Cho phương trình $ax^2 + bx + c = 0$ ($a \ne 0$) có hai nghiệm $x_1, x_2$ thỏa mãn $0 \le x_1, x_2 \le 1$. Chứng minh $\dfrac{3}{4} \le \dfrac{(a - b)(2a - c)}{a(a - b + c)} \le 2$.*

**Lời giải.**

1) Ta có:
$$\begin{aligned}
A &= \frac{x + 4}{\sqrt{x} } + \frac{(\sqrt{x} - 2)(x + 2\sqrt{x} + 4)}{\sqrt{x}(\sqrt{x} - 2)} + \frac{(\sqrt{x} - 2)(\sqrt{x} + 2)(x - 2\sqrt{x} + 4)}{\sqrt{x}(2 + \sqrt{x})(2 - \sqrt{x})} \\
&= \frac{x + 4}{\sqrt{x} } + \frac{x + 2\sqrt{x} + 4}{\sqrt{x} } - \frac{x - 2\sqrt{x} + 4}{\sqrt{x} } = \frac{(\sqrt{x} + 2)^2}{\sqrt{x} }.
\end{aligned}$$

Do $x > 0, x \ne 4$ nên $(\sqrt{x} - 2)^2 > 0 \Rightarrow x + 4 > 4\sqrt{x} \Leftrightarrow (\sqrt{x} + 2)^2 > 8\sqrt{x} \Rightarrow A > 8$.

2) Từ hệ thức Viète, ta có $x_1 + x_2 = \dfrac{-b}{a}; x_1 x_2 = \dfrac{c}{a}$.
$$\Rightarrow M = \frac{(a - b)(2a - c)}{a(a - b + c)} = \frac{\left(1 - \dfrac{b}{a}\right)\left(2 - \dfrac{c}{a}\right)}{1 - \dfrac{b}{a} + \dfrac{c}{a} } = \frac{(1 + x_1 + x_2)(2 - x_1 x_2)}{1 + x_1 + x_2 + x_1 x_2}.$$

Do đó:
$$M - 2 = \frac{-(3 + x_1 + x_2)x_1 x_2}{1 + x_1 + x_2 + x_1 x_2} \le 0 \Rightarrow M \le 2.$$
Đẳng thức xảy ra $\Leftrightarrow c = 0; 0 \le \dfrac{-b}{a} \le 1$.

$$M - \frac{3}{4} = \frac{5(1 + x_1 + x_2) - (7 + 4x_1 + 4x_2)x_1 x_2}{4(1 + x_1 + x_2 + x_1 x_2)} = \frac{\left[5(1 + x_1 + x_2) - 15x_1 x_2\right] + (8 - 4x_1 - 4x_2)x_1 x_2}{4(1 + x_1 + x_2 + x_1 x_2)} \ge 0$$
$\Rightarrow M \ge \dfrac{3}{4}$. Đẳng thức xảy ra $\Leftrightarrow a = c; b = -2a$.

---

**Bài 2.** 1) *Giải phương trình $x^2 - 10x + 14 = 2\sqrt{2x + 1}$.*
2) *Giải hệ phương trình*
$$\begin{cases} x^2 + 4y^2 - 4y = 33 & (1) \\ x^2 + 2y^2 - 3xy + 4x - 5y + 3 = 0 & (2) \end{cases}$$

**Lời giải.**

1) ĐK: $x \ge -\dfrac{1}{2}$. Đặt $\sqrt{2x + 1} = a$ ($a \ge 0$). Khi đó:
$$\text{PT} \Leftrightarrow x^2 - 10x + 14 = 2a \Leftrightarrow (x^2 - 8x + 16) - (a^2 + 2a + 1) = 0 \Leftrightarrow (x - 4)^2 - (a + 1)^2 = 0$$
$$\Leftrightarrow (x + a - 3)(x - a - 5) = 0 \Leftrightarrow \left[\begin{array}{l} x = 3 - a \\ x = a + 5 \end{array}\right.$$
- Với $x = 3 - a \Rightarrow x = 3 - \sqrt{2x + 1} \Leftrightarrow x = 4 - 2\sqrt{2}$ (thỏa mãn ĐK).
- Với $x = a + 5 \Rightarrow x = 5 + \sqrt{2x + 1} \Leftrightarrow x = 6 + 2\sqrt{3}$ (thỏa mãn ĐK).

Vậy PT có tập nghiệm là $S = \{4 - 2\sqrt{2}; 6 + 2\sqrt{3}\}$.

2) $(2) \Leftrightarrow (x - y)(x - 2y) + 3(x - y) + (x - 2y) + 3 = 0 \Leftrightarrow (x - y + 1)(x - 2y + 3) = 0$.
- Với $x - y + 1 = 0$, thay vào (1): $(y - 1)^2 + 4y^2 - 4y = 33 \Leftrightarrow 5y^2 - 6y - 32 = 0 \Rightarrow (x; y) \in \left\{(-3; -2), \left(\dfrac{11}{5}; \dfrac{16}{5}\right)\right\}$.
- Với $x - 2y + 3 = 0$, thay vào (1): $(2y - 3)^2 + 4y^2 - 4y = 33 \Leftrightarrow 8y^2 - 16y - 24 = 0 \Rightarrow (x; y) \in \{(-5; -1), (3; 3)\}$.

Vậy hệ phương trình có $4$ nghiệm $(x; y)$ là $(-3; -2), \left(\dfrac{11}{5}; \dfrac{16}{5}\right), (-5; -1), (3; 3)$.

---

**Bài 3.** *Cho tam giác cân $ABC$ ($AB = AC > BC$) nội tiếp đường tròn $(O)$. Các đường phân giác trong $BD, CE$ của tam giác $ABC$ cắt nhau tại $I$; $BI$ cắt đường tròn $(O)$ tại $F$ ($F \ne B$). Điểm $H$ đối xứng với $C$ qua $D$. Đường tròn ngoại tiếp tam giác $HBC$ cắt $BI$ tại $K$ ($K \ne B$).*
a) *Chứng minh $DC^2 = DI \cdot DB$ và $D$ là trung điểm của đoạn thẳng $IK$.*
b) *Kẻ $KM$ song song với $AC$ ($M \in FC$). Chứng minh $M$ là điểm đối xứng với $I$ qua $AC$.*
c) *Gọi $N$ là giao điểm của $FC$ và $AI$; gọi $J$ là tâm đường tròn ngoại tiếp tam giác $IBE$. Chứng minh bốn điểm $M, N, J, D$ cùng thuộc một đường tròn.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/546/figures/fig-02-1.svg' | relative_url }}" alt="Hình vẽ minh họa Bài 3 Đề thi chuyên Trần Phú, Hải Phòng">
</figure>

a) Ta có $\triangle DCI \sim \triangle DBC$ (g.g) $\Rightarrow DC^2 = DI \cdot DB$. Tứ giác $BCKH$ nội tiếp nên $DK \cdot DB = DC \cdot DH = DC^2 = DI \cdot DB \Rightarrow DK = DI$.

b) Từ $\widehat{MCA} = \widehat{FCA} = \widehat{FBA} = \widehat{FBC} = \widehat{KBC} = \widehat{KHC} \Rightarrow KHCM$ là tứ giác nội tiếp và là hình thang cân $\Rightarrow MC = KH = CI$; $\widehat{MCH} = \widehat{ICH} = \widehat{KHC}$. $\triangle CMI$ cân tại $C$; $CD$ là phân giác của $\widehat{MCI} \Rightarrow M, I$ đối xứng nhau qua $AC$.

c) Ta có $\widehat{MIC} = 90^\circ - \widehat{ACI} = 90^\circ - \widehat{ABI} = \dfrac{1}{2}(180^\circ - \widehat{EJI}) = \widehat{EIJ} \Rightarrow M, I, J$ thẳng hàng.

$\widehat{JBI} = \widehat{JIB} = \widehat{DIM} = \widehat{DMI} \Rightarrow$ các điểm $D, M, B, J$ cùng thuộc một đường tròn.

$$\widehat{MDB} = 2\widehat{CDB} = 2(180^\circ - \widehat{DBC} - \widehat{DCB}) = 2(180^\circ - \widehat{ECA} - \widehat{DCB}) = 2\widehat{BCN} = 180^\circ - \widehat{BNC} = 180^\circ - \widehat{BNM}$$
$\Rightarrow B, D, M, N$ cùng thuộc một đường tròn $\Rightarrow$ điều phải chứng minh.

---

**Bài 4.** *Xét $x, y, z$ là các số thực dương thỏa mãn $3x^2 \le 2(y^2 + 4yz + z^2)$. Tìm giá trị nhỏ nhất của biểu thức*
$$P = \frac{y^2}{\sqrt{3x^2 + 20xy + 12y^2} } + \frac{z^2}{\sqrt{3x^2 + 20xz + 12z^2} } + \frac{4}{(y + z)^2}.$$

**Lời giải.** Vì $2(y^2 + 4yz + z^2) \le 3(y + z)^2 \Rightarrow x^2 \le (y + z)^2 \Rightarrow x \le y + z$.

Ta có $3x^2 + 20xy + 12y^2 = 4(x + 2y)^2 - (x - 2y)^2 \le 4(x + 2y)^2$. Tương tự $3x^2 + 20xz + 12z^2 \le 4(x + 2z)^2$. Suy ra:
$$P \ge \frac{y^2}{2(x + 2y)} + \frac{z^2}{2(x + 2z)} + \frac{4}{(y + z)^2} \ge \frac{y^2}{2(3y + z)} + \frac{z^2}{2(3z + y)} + \frac{4}{(y + z)^2}.$$

Theo BĐT Schwarz, ta có $\dfrac{y^2}{3y + z} + \dfrac{z^2}{3z + y} \ge \dfrac{(y + z)^2}{4y + 4z} = \dfrac{y + z}{4} \Rightarrow P \ge \dfrac{y + z}{8} + \dfrac{4}{(y + z)^2}$.
$$\frac{y + z}{8} + \frac{4}{(y + z)^2} = \frac{y + z}{16} + \frac{y + z}{16} + \frac{4}{(y + z)^2} \ge 3\sqrt[3]{\frac{y + z}{16} \cdot \frac{y + z}{16} \cdot \frac{4}{(y + z)^2} } = \frac{3}{4} \Rightarrow P \ge \frac{3}{4}.$$

Vậy $\min P = \dfrac{3}{4} \Leftrightarrow x = 4; y = z = 2$.

---

**Bài 5.** 1) *Chứng minh rằng nếu $2^n = 10a + b$ với $a, b, n$ là các số tự nhiên thỏa mãn $0 < b < 10$ và $n \ge 1$ thì $ab$ chia hết cho $6$.*

2) *Viết lên bảng $229$ số tự nhiên liên tiếp: $1; 2; 3; \ldots; 229$. Từ các số đã viết xóa đi $4$ số bất kì $x; y; z; t$ rồi viết lên bảng số $\dfrac{x + y + z + t}{2}$ (các số còn lại trên bảng giữ nguyên). Tiếp tục thực hiện thao tác trên cho đến khi trên bảng chỉ còn lại đúng một số; gọi số đó là $a$. Chứng minh $a < 2022$.*

**Lời giải.**

1) Ta có $2^n = 10a + b \ \vdots\ 2 \Rightarrow b \ \vdots\ 2$. Đặt $n = 4k + r$ ($k \in \mathbb{N}; r \in \{0; 1; 2; 3\}$).
- TH1: $r = 0 \Rightarrow 2^n - 1 = 16^k - 1 \ \vdots\ 5 \Rightarrow 2^n - 6 \ \vdots\ 5 \Rightarrow 2^n - 6 \ \vdots\ 10 \Rightarrow b = 6 \Rightarrow ab \ \vdots\ 6$.
- TH2: $r \in \{1; 2; 3\} \Rightarrow 2^n - 2^r = 2^r(16^k - 1) \ \vdots\ 5 \Rightarrow 2^n - 2^r \ \vdots\ 10$. Mà $2^r \in \{2; 4; 8\} \Rightarrow b = 2^r \Rightarrow 10a = 2^n - 2^r = 2^r(16^k - 1) \ \vdots\ 3 \Rightarrow a \ \vdots\ 3 \Rightarrow ab \ \vdots\ 6$ (vì $b \ \vdots\ 2$).

2) Với mỗi tập hợp $\{x_1; x_2; \ldots; x_n\}$ xét biểu thức $P(x_1; x_2; \ldots; x_n) = x_1^2 + x_2^2 + \cdots + x_n^2$. Chú ý rằng $x^2 + y^2 + z^2 + t^2 \ge \left(\dfrac{x + y + z + t}{2}\right)^2$; suy ra mỗi lần xóa đi $4$ số bất kì $x; y; z; t$ rồi viết lên bảng số $\dfrac{x + y + z + t}{2}$ thì giá trị biểu thức $P$ của các số trên bảng không tăng lên (1).

Biểu thức $P$ ban đầu: $P(1; 2; \ldots; 229) = 1^2 + 2^2 + \cdots + 229^2 < 2022^2$ (2). Từ (1) và (2) suy ra $P(a) = a^2 \le P(1; 2; \ldots; 229) < 2022^2 \Rightarrow a < 2022$.
