---
layout: thtt_article
title: "Hướng dẫn giải đề thi tuyển sinh vào lớp 10 Trường THPT chuyên, tỉnh Hà Tĩnh, năm học 2023–2024"
slug: "huong-dan-giai-de-thi-lop-10-chuyen-ha-tinh-2023-2024"
section: "Hướng dẫn giải đề thi tuyển sinh vào lớp 10"
author: "Lê Bá Hoàng (Phòng GD&ĐT TX. Hồng Lĩnh, Hà Tĩnh — giới thiệu)"
issue: 556
month: 10
year: 2023
magazine_pages: "12–15, 17"
pages: "12–15, 17"
lang: vi
permalink: /thtt/556/huong-dan-giai-de-thi-lop-10-chuyen-ha-tinh-2023-2024/
---

**Câu 1.**
*a) Tìm các số nguyên $x, y$ thỏa mãn $4x^2 + 5y^2 - 4xy + 2(2x + 3y) + 4 \le 0$.*
*b) Cho $a, b, c \ne 0$ thỏa mãn $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = 0$. Chứng minh $\dfrac{1}{a^2 + 2bc} + \dfrac{1}{b^2 + 2ca} + \dfrac{1}{c^2 + 2ab} = 0$.*

**Lời giải.**

a) Viết lại bất phương trình thành $(2x - y + 1)^2 + 4(y + 1)^2 \le 1$. Vì $x, y \in \mathbb{Z}$ và $4(y + 1)^2$ chẵn nên $4(y + 1)^2 = 0 \Leftrightarrow y = -1$.
- Nếu $(2x - y + 1)^2 = 0 \Rightarrow x = -1$ (thỏa mãn).
- Nếu $(2x - y + 1)^2 = 1 \Rightarrow 2x + 2 = \pm 1 \Rightarrow x \notin \mathbb{Z}$ (loại).
Vậy $(x; y) = (-1; -1)$.

b) Từ $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = 0 \Leftrightarrow ab + bc + ca = 0$, nên $a^2 + 2bc = a^2 + bc - ab - ca = (a - b)(a - c)$; tương tự $b^2 + 2ca = (b - c)(b - a),\ c^2 + 2ab = (c - a)(c - b)$. Quy đồng tổng ba phân thức có tử bằng $(b - c) - (a - c) + (a - b) = 0$.

**Câu 2.**
*a) Giải hệ phương trình $\begin{cases} (x + 2)(2 - y) = 8 \\ \sqrt{11 - 4(x - y)} + x^2 y^2 + 1 = 3xy. \end{cases}$*
*b) Giải phương trình $\sqrt{x^2 + 3x + 11} - \sqrt{x + 2} = 2x - 2$.*

**Lời giải.**

a) ĐK: $11 - 4(x - y) \ge 0$. Từ PT (1) có $2(x - y) = 4 + xy$. Thế vào (2) (với $xy \le \dfrac{3}{2}$):
$$\sqrt{3 - 2xy} + x^2 y^2 - 3xy + 1 = 0 \Leftrightarrow (1 - xy)\left(\frac{2}{\sqrt{3 - 2xy} + 1} + 2 - xy\right) = 0 \Leftrightarrow xy = 1.$$
Kết hợp $2(x - y) = 5$ giải được $(x; y) = \left(\dfrac{5 + \sqrt{41} }{4}; \dfrac{-5 + \sqrt{41} }{4}\right)$ và $\left(\dfrac{5 - \sqrt{41} }{4}; \dfrac{-5 - \sqrt{41} }{4}\right)$.

b) ĐK: $x \ge -2$. Kiểm tra $x = -2$ không thỏa mãn. Với $x > -2$, viết $\sqrt{(x - 1)^2 + 5(x + 2)} - \sqrt{x + 2} = 2(x - 1)$, chia hai vế cho $\sqrt{x + 2}$ và đặt $t = \dfrac{x - 1}{\sqrt{x + 2} }$:
$$\sqrt{t^2 + 5} = 2t + 1 \Leftrightarrow \begin{cases} t \ge -\dfrac{1}{2} \\ 3t^2 + 4t - 4 = 0 \end{cases} \Leftrightarrow t = \frac{2}{3}.$$
Giải $\dfrac{x - 1}{\sqrt{x + 2} } = \dfrac{2}{3}$ với $x \ge 1$ thu được nghiệm duy nhất $x = \dfrac{11 + 4\sqrt{7} }{9}$.

**Câu 3.**
*a) Tìm tất cả số thực $x$ để $p = \dfrac{5}{x - \sqrt{x} + 2}$ là số nguyên.*
*b) Chứng minh với mọi số tự nhiên $n > 1$ thì $A = n^{2024} + n^{2023} + n^4 - n + 1$ không phải là số nguyên tố.*

**Lời giải.**

a) ĐK: $x \ge 0$. Ta có $x - \sqrt{x} + 2 = \left(\sqrt{x} - \dfrac{1}{2}\right)^2 + \dfrac{7}{4} \ge \dfrac{7}{4} \Rightarrow 0 < p \le \dfrac{20}{7} \Rightarrow p \in \{1; 2\}$.
- Với $p = 1$: $x - \sqrt{x} - 3 = 0 \Rightarrow \sqrt{x} = \dfrac{1 + \sqrt{13} }{2} \Rightarrow x = \dfrac{7 + \sqrt{13} }{2}$.
- Với $p = 2$: $2x - 2\sqrt{x} - 1 = 0 \Rightarrow \sqrt{x} = \dfrac{1 + \sqrt{3} }{2} \Rightarrow x = \dfrac{2 + \sqrt{3} }{2}$.

b) Viết $A = (n^2 + n)(n^{2022} - 1) + (n^4 + n^2 + 1)$. Vì $n^{2022} - 1 = (n^3)^{674} - 1$ chia hết cho $n^3 - 1 = (n - 1)(n^2 + n + 1)$ và $n^4 + n^2 + 1 = (n^2 + n + 1)(n^2 - n + 1)$ nên $A \ \vdots\ (n^2 + n + 1)$. Mặt khác với $n > 1$ dễ thấy $A > n^2 + n + 1 > 1$, suy ra $A$ là hợp số.

**Câu 4.** *Cho đường tròn $(O)$ đường kính $AB$ cố định, $C \in (O)$ ($C \ne A, B$). Tiếp tuyến tại $A, C$ cắt nhau tại $M$. $MB$ cắt $AC$ tại $F$ và $(O)$ tại $E$.*
*a) $H$ là trung điểm $AC$. Chứng minh $\triangle OEM \sim \triangle BHM$.*
*b) $K$ là hình chiếu của $C$ trên $AB$; $I = MB \cap CK$. Tính $\dfrac{FI}{AB}$ khi $S_{IAC} + S_{IBC}$ lớn nhất.*
*c) Chứng minh $\dfrac{1}{BM} + \dfrac{1}{BF} = \dfrac{2}{BE}$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-02-1.svg' | relative_url }}" alt="Hình vẽ Câu 4 đề thi chuyên Hà Tĩnh 2023–2024">
</figure>

a) $MO$ là trung trực $AC$ nên $M, H, O$ thẳng hàng. Trong $\triangle MAO$ vuông tại $A$ có $MH \cdot MO = MA^2$; trong $\triangle MAB$ vuông tại $A$ có đường cao $AE$ nên $ME \cdot MB = MA^2$. Suy ra $ME \cdot MB = MH \cdot MO \Rightarrow \triangle OME \sim \triangle BMH$ (c.g.c).

b) Từ $\triangle MAO \sim \triangle CKB$ suy ra $\dfrac{CK}{BK} = \dfrac{MA}{AO}$. Do $IK \parallel MA$ nên $\dfrac{IK}{BK} = \dfrac{MA}{AB} = \dfrac{CK}{2BK} \Rightarrow IK = \dfrac{CK}{2}$, tức $I$ là trung điểm $CK$. Do đó $S_{IAC} + S_{IBC} = \dfrac{1}{2}S_{ABC} = \dfrac{1}{4}CK \cdot AB$ lớn nhất khi $C$ là điểm chính giữa cung $AB$ ($K \equiv O$). Khi đó $AOCM$ là hình vuông, $BM = \dfrac{AB\sqrt{5} }{2}$ và $FI = \dfrac{1}{6}BM$, nên $\dfrac{FI}{AB} = \dfrac{\sqrt{5} }{12}$.

c) Từ $\triangle MEC \sim \triangle MCB$ và $\triangle MEA \sim \triangle MAB$ suy ra $\dfrac{ME}{MB} = \dfrac{CE}{CB}\cdot\dfrac{AE}{AB}$ (1). Tương tự từ $\triangle FEC \sim \triangle FAB$ và $\triangle FAE \sim \triangle FBC$ suy ra $\dfrac{FE}{FB} = \dfrac{CE}{CB}\cdot\dfrac{AE}{AB}$ (2). Từ (1) và (2) có $\dfrac{ME}{MB} = \dfrac{FE}{FB} \Rightarrow 1 - \dfrac{EB}{MB} = \dfrac{EB}{FB} - 1 \Rightarrow \dfrac{1}{BM} + \dfrac{1}{BF} = \dfrac{2}{BE}$.

**Câu 5.** *Cho $a > b > c;\ ab + bc + ca > 0;\ a + b + c = 1$. Tìm GTNN của $P = \dfrac{1}{a - b} + \dfrac{1}{b - c} + \dfrac{1}{a - c} + \dfrac{5}{2\sqrt{ab + bc + ca} }$.*

**Lời giải.** Ta có $\dfrac{1}{a - b} + \dfrac{1}{b - c} \ge \dfrac{4}{a - c}$, suy ra:
$$P \ge \frac{5}{a - c} + \frac{5}{2\sqrt{ab + bc + ca} } \ge \frac{10\sqrt{2} }{\sqrt{(a - c)^2 + 4(ab + bc + ca)} } = \frac{10\sqrt{2} }{\sqrt{(1 - b)(1 + 3b)} } = \frac{10\sqrt{6} }{\sqrt{(3 - 3b)(1 + 3b)} } \ge \frac{10\sqrt{6} }{2} = 5\sqrt{6}.$$
GTNN bằng $5\sqrt{6}$ đạt khi $a = \dfrac{2 + \sqrt{6} }{6},\ b = \dfrac{1}{3},\ c = \dfrac{2 - \sqrt{6} }{6}$.

**Câu 6.** *Cho $x, y, z$ là các số chính phương. Chứng minh $(x + 1)(y + 1)(z + 1)$ luôn viết được dưới dạng tổng hai số chính phương.*

**Lời giải.** Đặt $x = a^2,\ y = b^2,\ z = c^2\ (a, b, c \in \mathbb{Z})$. Ta có:
$$(a^2 + 1)(b^2 + 1)(c^2 + 1) = [(a + b)^2 + (ab - 1)^2](c^2 + 1) = (m^2 + n^2)(c^2 + 1) = (mc + n)^2 + (nc - m)^2,$$
với $m = a + b,\ n = ab - 1 \in \mathbb{Z}$ (đpcm).
