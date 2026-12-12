---
layout: thtt_article
title: "Hướng dẫn giải đề thi chọn học sinh giỏi TP. Hà Nội lớp 9 cấp THCS, năm học 2024 – 2025"
slug: "huong-dan-giai-de-thi-hsg-toan-9-ha-noi-2024-2025"
section: "Chuẩn bị thi vào lớp 10 THPT"
author: "Trịnh Hoài Dương (GV THCS Giảng Võ, Q. Ba Đình, Hà Nội) giới thiệu"
issue: 574
month: 4
year: 2025
magazine_pages: "8–10"
pages: "8–10"
lang: vi
permalink: /thtt/574/huong-dan-giai-de-thi-hsg-toan-9-ha-noi-2024-2025/
---

**Bài 1.**
1) *Giải phương trình*
$$3x + 5 - (x + 4)\sqrt{x + 1} = 0.$$
2) *Cho $a, b$ và $c$ là các số thực khác $0$ thỏa mãn $\dfrac{a^2 + 1}{a} = \dfrac{b^2 + 1}{b} = \dfrac{c^2 + 1}{c}$. Tính giá trị của biểu thức $P = (a - b)(b - c)(c - a)$.*

**Lời giải.**
1) Điều kiện xác định: $x \ge -1$.
Đặt $\sqrt{x + 1} = t$ ($t \ge 0$).
Phương trình trở thành: $t^3 - 3t^2 + 3t - 2 = 0 \Rightarrow (t - 1)^3 = 1 \Rightarrow t = 2$.
Với $t = 2$ suy ra $x = 3$.
Kết hợp điều kiện xác định ta có nghiệm của phương trình là $x = 3$.

2) Từ giả thiết suy ra $\begin{cases} (ab - 1)(a - b) = 0 \\ (bc - 1)(b - c) = 0 \end{cases}$
- TH1: $a = b \Rightarrow P = 0$.
- TH2: $b = c \Rightarrow P = 0$.
- TH3: $\begin{cases} a \ne b \\ b \ne c \end{cases} \Rightarrow \begin{cases} ab = 1 \\ bc = 1 \end{cases} \Rightarrow a = c \Rightarrow P = 0$.

Vậy $P = 0$.

**Bài 2.**
1) *Một công ty cần thuê xe để vận chuyển 100 tấn hàng. Đơn vị cho thuê xe chỉ có hai loại xe. Loại xe thứ nhất mỗi xe chở được 18 tấn hàng, có giá thuê là 18 triệu đồng cho mỗi lượt vận chuyển. Loại xe thứ hai mỗi xe chở được 12 tấn hàng, có giá thuê là 12 triệu đồng cho mỗi lượt vận chuyển. Hỏi chi phí thuê xe nhỏ nhất mà công ty phải trả để vận chuyển 100 tấn hàng là bao nhiêu?*
2) *Tìm các số nguyên dương $x, y$ thỏa mãn*
$$4x^3 = y^3(x + y + 2).$$

**Lời giải.**
1) Gọi $x$ là số xe loại thứ nhất mà công ty dự định thuê ($x \in \mathbb{N}$). Gọi $y$ là số xe loại thứ hai mà công ty dự định thuê ($y \in \mathbb{N}$).
Theo giả thiết ta có: $18x + 12y \ge 100$.
Đặt $18x + 12y - 100 = a$, $a \in \mathbb{N}$. Suy ra:
$$18x + 12y = 100 + a.$$
Do $18x + 12y \,\vdots\, 6 \Rightarrow 100 + a \,\vdots\, 6 \Rightarrow a = 6k + 2, \; k \in \mathbb{N}$.
Suy ra: $18x + 12y = 100 + a = 102 + 6k \ge 102$.
Do đó, chi phí thuê xe: $S = 18x + 12y \ge 102$.
Đẳng thức xảy ra chẳng hạn khi $x = 5, y = 1$.
Vậy chi phí thuê xe nhỏ nhất mà công ty phải trả để vận chuyển hàng là 102 triệu đồng.

2) Gọi $d = \text{ƯCLN}(x; y)$. Suy ra $\begin{cases} x = ad \\ y = bd \end{cases}$ với $a, b \in \mathbb{N}^*, (a, b) = 1$. Suy ra $4a^3 = b^3(ad + bd + 2)$.
$\Rightarrow 4a^3 \,\vdots\, b^3$. Mà $(a, b) = 1$ nên $4 \,\vdots\, b^3$, do đó $b = 1$.
Do đó: $4a^3 = ad + d + 2$
$$\Rightarrow d = \frac{4a^3 - 2}{a + 1} = 4(a^2 - a + 1) - \frac{6}{a + 1}.$$
Do $a, d$ nguyên dương nên $a + 1$ là ước nguyên dương của $6$.
- TH1: $a = 1 \Rightarrow d = 1 \Rightarrow x = y = 1$. Thử lại thỏa mãn.
- TH2: $a = 2 \Rightarrow d = 10 \Rightarrow x = 20, y = 10$. Thử lại thỏa mãn.
- TH3: $a = 5 \Rightarrow d = 83 \Rightarrow x = 415, y = 83$. Thử lại thỏa mãn.

Vậy các cặp $(x; y)$ thỏa mãn là: $(1; 1), (20; 10), (415; 83)$.

**Bài 3.** *Cho $a, b$ và $c$ là các số thực không âm thỏa mãn $3(a^2 + b^2 + c^2) + 2abc = 12$.*
*a) Chứng minh $2a + bc \le 4$.*
*b) Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $P = 4a + 4b + c$.*

**Lời giải.**
a) Ta có:
$$2a + bc \le \frac{a^2 + 4}{2} + \frac{b^2 + c^2}{2}$$
$$\Rightarrow 2a + bc \le \frac{a^2 + b^2 + c^2 + 4}{2} \le \frac{3(a^2 + b^2 + c^2) + 2abc + 12}{6} = 4.$$

b) Ta có: $2a + bc \le 4 \Rightarrow 2a^2 + abc \le 4a$.
Tương tự: $2b^2 + abc \le 4b$; $2c^2 + abc \le 4c$.
Suy ra:
$$4(a + b + c) \ge 2(a^2 + b^2 + c^2) + 3abc = 8 + \frac{5}{3}abc \ge 8 \Rightarrow a + b + c \ge 2.$$
Suy ra: $P = 4a + 4b + c \ge a + b + c \ge 2$. Đẳng thức xảy ra khi $a = b = 0, c = 2$. Vậy $\min P = 2$.

Ta có:
$$4 = a^2 + b^2 + c^2 + \frac{2}{3}abc = (a + b)^2 + c^2 + \frac{2}{3}(c - 3)ab \ge (a + b)^2 + c^2 + \frac{1}{6}(c - 3)(a + b)^2 \quad (\text{do } 0 \le a, b, c \le 2).$$
Suy ra:
$$(a + b)^2 \le \frac{24 - 6c^2}{c + 3} \Rightarrow 4(a + b) + c \le 4\sqrt{\frac{24 - 6c^2}{c + 3}} + c.$$
Dễ chứng minh được: $4\sqrt{\dfrac{24 - 6c^2}{c + 3}} + c \le 8\sqrt{2}$.
Suy ra $P \le 8\sqrt{2}$. Đẳng thức xảy ra khi $a = b = \sqrt{2}, c = 0$. Vậy $\max P = 8\sqrt{2}$.

**Bài 4.** *Cho tam giác $ABC$ cân tại $A$ nội tiếp đường tròn $(O)$, $\widehat{BAC} < 60^\circ$. Gọi $H$ là trực tâm của tam giác $ABC$ và $D$ là điểm đối xứng với $H$ qua đường thẳng $BC$. Kẻ đường kính $CM$ của đường tròn $(O)$.*
*a) Chứng minh $MD$ là tia phân giác của góc $\widehat{BMC}$.*
*b) Gọi $N$ là giao điểm của hai đường thẳng $CH$ và $MB$. Đường thẳng qua $H$ và song song với đường thẳng $BC$ cắt đường thẳng $MD$ tại điểm $P$. Chứng minh $\widehat{ANP} = 90^\circ$.*
*c) Đường thẳng $AP$ cắt đường thẳng $BC$ tại điểm $E$, đường thẳng $BH$ cắt đường thẳng $MC$ tại điểm $F$. Chứng minh $EF$ là tiếp tuyến của đường tròn đường kính $AP$.*

**Hướng dẫn giải.**

a)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/figures/art02-fig01.svg' | relative_url }}" alt="Hình vẽ Bài 4a — Đề HSG Toán 9 Hà Nội 2024–2025">
</figure>

Chứng minh được $BHCD$ là hình thoi.
Chứng minh được $D$ thuộc đường tròn $(O)$.
Chứng minh được $MB \parallel AD$.
Suy ra $\widehat{BMD} = \widehat{MDA} = \widehat{CMD}$.
Suy ra $MD$ là phân giác của góc $\widehat{BMC}$.

b)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/figures/art02-fig02.svg' | relative_url }}" alt="Hình vẽ Bài 4b — Đề HSG Toán 9 Hà Nội 2024–2025">
</figure>

Ta có $\widehat{NBA} = \widehat{BAD} = \widehat{CAD} = \widehat{PDA}$.
Chứng minh được $BN = DH$, $AB = MD$.
Suy ra: $\dfrac{BN}{BA} = \dfrac{DH}{DM} = \dfrac{DP}{DA}$.
Suy ra $\triangle ANB \sim \triangle APD \Rightarrow \widehat{NAB} = \widehat{PAD}$.
Suy ra: $\widehat{NAP} = \widehat{BAD} \Rightarrow \triangle ANP \sim \triangle ABD$.
$\Rightarrow \widehat{ANP} = \widehat{ABD} = 90^\circ$.

c)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/figures/art02-fig03.svg' | relative_url }}" alt="Hình vẽ Bài 4c — Đề HSG Toán 9 Hà Nội 2024–2025">
</figure>

Gọi $Q$ là giao $CN$ và $AB$, $K$ là trung điểm $BC$.
Chứng minh được $\triangle ANQ \sim \triangle AEK$.
$\Rightarrow \dfrac{AN}{AE} = \dfrac{AQ}{AK}, \; \widehat{NAQ} = \widehat{PAH}$
$\Rightarrow \widehat{NAE} = \widehat{QAK} \Rightarrow \triangle NAE \sim \triangle QAK$.
Suy ra $\widehat{ANE} = \widehat{AQK}$.
$\Rightarrow \widehat{ENP} = \widehat{KQC} = \widehat{QCK} = \widehat{BAK} = \widehat{NAP}$.
Từ đó chứng minh được $EN$ là tiếp tuyến đường tròn đường kính $AP$.

Gọi $T$ là giao $BH$ và $AC$. Chứng minh được $\triangle BQN = \triangle CTF$.
Chứng minh được $\triangle ANB = \triangle AFC$ và $AE$ là phân giác góc $\widehat{NAF}$.
Suy ra: $\triangle NAE = \triangle FAE$, $EN = EF$.
Suy ra $EF$ là tiếp tuyến đường tròn đường kính $AP$.

**Bài 5.**
1) *Tìm các số nguyên dương $x, y$ để $\dfrac{(x^2 y - 1)^2 + 9}{2y^2}$ là bình phương của một số nguyên tố.*
2) *Một số nguyên dương $n$ được gọi là có **tính chất T** nếu nó viết được dưới dạng tổng của $k$ số nguyên dương lẻ liên tiếp, với $k$ là số nguyên dương tùy ý lớn hơn $1$.*
*a) Chứng minh $2025$ là một số có tính chất T.*
*b) Tìm tất cả các số có tính chất T.*

**Lời giải.**
1) Đặt $\dfrac{(x^2 y - 1)^2 + 9}{2y^2} = p^2$ ($p$ là số nguyên tố) $\Rightarrow (x^2 y - 1)^2 + 9 = 2p^2 y^2$.

Nếu $py$ không chia hết cho $3 \Rightarrow 2p^2 y^2$ chia $3$ dư $2 \Rightarrow (x^2 y - 1)^2$ chia $3$ dư $2$ (vô lý) $\Rightarrow py \,\vdots\, 3$.
Nếu $y \,\vdots\, 3 \Rightarrow 2p^2 y^2 - 9 \,\vdots\, 3$ và $(x^2 y - 1)^2$ không chia hết cho $3$ (vô lý). Vậy $p \,\vdots\, 3 \Rightarrow p = 3$.

Ta có: $(x^2 y - 1)^2 = 18y^2 - 9 \Rightarrow y(x^4 y - 2x^2 - 18) = -10 \Rightarrow y$ là ước của $10$.
Nếu $y$ chẵn $\Rightarrow 18y^2 - 9$ chia $4$ dư $3 \Rightarrow (x^2 y - 1)^2$ chia $4$ dư $3$ (vô lý) $\Rightarrow y$ lẻ $\Rightarrow y = 1$ hoặc $y = 5$.
- Nếu $y = 1$ thì $(x^2 - 1)^2 = 9 \Rightarrow x = 2$.
- Nếu $y = 5$ thì $(5x^2 - 1)^2 = 441 \Rightarrow 5x^2 - 1 = 21$ (vô lý).

Vậy cặp số $(x; y)$ cần tìm là $(2; 1)$.

2)
a) Ta có: $2025 = 1 + 3 + 5 + \dots + 89$ nên $2025$ là số có tính chất T.

b)
- Trường hợp 1: $n$ chẵn.
Nếu $n$ có tính chất T thì $k$ phải chẵn nên trong tổng $n$ sẽ có các cặp số lẻ liên tiếp nên chia hết cho $4$. Do đó $n \,\vdots\, 4$.
Nếu $n \,\vdots\, 4$ thì $n = \left(\dfrac{n}{2} - 1\right) + \left(\dfrac{n}{2} + 1\right)$ là tổng hai số lẻ liên tiếp nên $n$ có tính chất T.

- Trường hợp 2: $n$ lẻ thì $k$ lẻ. Nếu $n$ có tính chất T thì tồn tại $m \in \mathbb{N}$ để
$$n = (2m + 1) + (2m + 3) + \dots + (2m + 2k - 1) = \frac{1}{2}(2m + 1 + 2m + 2k - 1)k = k(2m + k).$$
Để ý rằng $3 \le k \le 2m + k$ nên $n$ là hợp số lẻ.
Ngược lại, nếu $n$ là hợp số lẻ thì $n = ab$ ($a, b \in \mathbb{N}^*, 3 \le a \le b$), khi đó ta tìm được $k = a; 2m = b - a$ để $n$ có tính chất T.

Vậy tất cả các số có tính chất T là $n \,\vdots\, 4$ và $n$ là hợp số lẻ.
