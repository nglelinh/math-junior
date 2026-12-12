---
layout: thtt_article
title: "Hướng dẫn giải đề thi chọn học sinh giỏi môn Toán lớp 9 tỉnh Bình Định, năm học 2020–2021"
slug: "02-huong-dan-giai-de-thi-hsg-lop-9-binh-dinh-2020-2021"
section: "Hướng dẫn giải đề thi"
author: "Bùi Văn Chi (21/2 Lê Hồng Phong, TP. Quy Nhơn, Bình Định) giới thiệu"
issue: 536
month: 2
year: 2022
magazine_pages: "5–7"
pages: "5–7"
lang: vi
permalink: /thtt/536/02-huong-dan-giai-de-thi-hsg-lop-9-binh-dinh-2020-2021/
---

**Bài 1.**

1) *Giải phương trình:* $\sqrt{x - \sqrt{x^2 - 1}} + \sqrt{x + \sqrt{x^2 - 1}} = 2\ (1)$.

2) *Cho các số thực $a, b, c$ thỏa mãn $\dfrac{2b - c}{a} \ge 4\ (2)$. Chứng minh rằng phương trình $ax^2 + bx + c = 0\ (3)$ luôn có nghiệm.*

**Lời giải.**

1) ĐK: $x \ge 1$. Ta có:
$$(1) \Leftrightarrow \left(x - \sqrt{x^2 - 1}\right) + \left(x + \sqrt{x^2 - 1}\right) + 2\sqrt{x^2 - (x^2 - 1)} = 4 \Leftrightarrow 2x + 2 = 4 \Leftrightarrow x = 1.$$

Vậy PT $(1)$ có một nghiệm $x = 1$.

2) Vì $a \ne 0$ nên có $3$ trường hợp:

- **TH1:** $a > 0;\, c \ge 0$. Khi đó: $(2) \Leftrightarrow 2b \ge 4a + c \ge 2\sqrt{4ac}$ (BĐT Cauchy) $\Rightarrow b^2 \ge 4ac \Leftrightarrow \Delta = b^2 - 4ac \ge 0 \Leftrightarrow$ PT $(3)$ có nghiệm.
- **TH2:** $a < 0;\, c \le 0$. Khi đó: $(2) \Leftrightarrow 2b \le 4a + c \Leftrightarrow -2b \ge (-4a) + (-c) \ge 2\sqrt{(-4a)(-c)} \Rightarrow b^2 \ge 4ac \Leftrightarrow \Delta = b^2 - 4ac \ge 0 \Leftrightarrow$ PT $(3)$ có nghiệm.
- **TH3:** $a > 0;\, c \le 0$ hoặc $a < 0;\, c \ge 0$. Khi đó: $\Delta = b^2 - 4ac \ge 0 \Leftrightarrow$ PT $(3)$ có nghiệm.

Vậy PT $(3)$ luôn có nghiệm.

**Bài 2.**

1) *Tìm nghiệm nguyên của phương trình: $(x^2 + y)(x + y^2) = (x - y)^3\ (1)$.*

2) *Cho $69$ số nguyên dương phân biệt không vượt quá $100$. Chứng minh rằng có thể chọn ra từ $69$ số đó $4$ số sao cho trong chúng có $1$ số bằng tổng của $3$ số còn lại.*

**Lời giải.**

1) Biến đổi:
$$(1) \Leftrightarrow x^3 + x^2 y^2 + xy + y^3 = x^3 - 3x^2 y + 3xy^2 - y^3 \Leftrightarrow 2y^3 + x^2 y^2 + 3x^2 y - 3xy^2 + xy = 0$$
$$\Leftrightarrow y[2y^2 + x^2 y + 3x^2 - 3xy + x] = 0 \Leftrightarrow y[2y^2 + y(x^2 - 3x) + (3x^2 + x)] = 0$$
$$\Leftrightarrow y = 0 \quad \text{hoặc} \quad 2y^2 + y(x^2 - 3x) + (3x^2 + x) = 0 \quad (2).$$

Xem $(2)$ là phương trình bậc hai ẩn $y$ ($x$ là tham số), ta có:
$$\Delta = (x^2 - 3x)^2 - 8(3x^2 + x) = x^4 - 6x^3 + 9x^2 - 24x^2 - 8x = x^4 - 6x^3 - 15x^2 - 8x = x(x^3 - 6x^2 - 15x - 8)$$
$$= x(x^3 + x^2 - 7x^2 - 7x - 8x - 8) = x[x^2(x + 1) - 7x(x + 1) - 8(x + 1)] = x(x + 1)(x^2 - 7x - 8) = x(x + 1)^2(x - 8).$$

Điều kiện để phương trình $(1)$ có nghiệm nguyên là $\Delta$ là số chính phương. Do đó:
$$x(x - 8) = a^2\ (a \in \mathbb{Z}) \Leftrightarrow x^2 - 8x - a^2 = 0 \Leftrightarrow (x - 4)^2 - a^2 = 16 \Leftrightarrow (x - 4 - a)(x - 4 + a) = 16.$$

Vì hai thừa số ở vế trái có tổng là số chẵn và tích là số chẵn nên chúng đều là số chẵn. Xét các trường hợp:

- $\begin{cases} x - 4 - a = 2 \\ x - 4 + a = 8 \end{cases} \Leftrightarrow \begin{cases} x = 9 \\ a = 3 \end{cases}$ (tương tự với $8$ và $2$ cho $x = 9,\, a = -3$). Thay $x = 9$ vào PT $(2)$ ta được: $2y^2 + 54y + 252 = 0 \Leftrightarrow y_1 = -6;\, y_2 = -21$. Khi đó $(x; y) \in \{(9; -6),\, (9; -21)\}$.
- $\begin{cases} x - 4 - a = 4 \\ x - 4 + a = 4 \end{cases} \Leftrightarrow \begin{cases} x = 8 \\ a = 0 \end{cases}$. Thay $x = 8$ vào PT $(2)$ ta được: $2y^2 - 40y + 200 = 0 \Leftrightarrow (y - 10)^2 = 0 \Leftrightarrow y = 10$. Khi đó $(x; y) = (8; 10)$.
- $\begin{cases} x - 4 - a = -2 \\ x - 4 + a = -8 \end{cases} \Leftrightarrow \begin{cases} x = -1 \\ a = -5 \end{cases}$ (tương tự với $-8$ và $-2$ cho $x = -1,\, a = 3$). Thay $x = -1$ vào PT $(2)$ ta được: $2y^2 + 4y + 2 = 0 \Leftrightarrow (y + 1)^2 = 0 \Leftrightarrow y = -1$. Khi đó $(x; y) = (-1; -1)$.
- $\begin{cases} x - 4 - a = -4 \\ x - 4 + a = -4 \end{cases} \Leftrightarrow \begin{cases} x = 0 \\ a = 0 \end{cases}$. Thay $x = 0$ vào PT $(2)$ ta được: $y = 0$. Khi đó $(x; y) = (0; 0)$.

Vậy các nghiệm nguyên của phương trình $(1)$: $(x; y) \in \{(9; -6),\, (9; -21),\, (8; 10),\, (-1; -1),\, (k; 0)\},\, k \in \mathbb{Z}$.

2) Giả sử $69$ số nguyên dương phân biệt nhỏ hơn hoặc bằng $100$ là: $1 \le a_1 < a_2 < a_3 < \dots < a_{69} \le 100$. Dễ thấy: $a_2 \ge 2;\, a_3 \ge 3;\, \dots;\, a_{69} \ge 69;\, 1 \le a_1 \le 32$.

Xét $2$ dãy số:
$$1 \le a_3 - a_2 < a_4 - a_2 < \dots < a_{69} - a_2 \le 100 - 2 = 98 \quad (1);$$
$$4 \le a_3 + a_1 < a_4 + a_1 < \dots < a_{69} + a_1 \le 100 + 32 = 132 \quad (2).$$

Dãy $(1)$ có $67$ số hạng khác nhau, dãy $(2)$ có $67$ số hạng khác nhau. Cả $2$ dãy có $134$ số hạng lấy giá trị từ $1$ đến $132$, nên theo nguyên lý Dirichlet tồn tại $2$ số hạng bằng nhau. Chẳng hạn:
$$a_m - a_2 = a_k + a_1\ (m \ne k,\, m, k \in \{3; 4; \dots; 69\}) \Leftrightarrow a_m = a_1 + a_2 + a_k \quad (\text{đpcm}).$$

**Bài 3.** *Cho nửa đường tròn tâm $O$ đường kính $AB$, trên nửa đường tròn $(O)$ lấy điểm $C$ sao cho cung $BC$ nhỏ hơn cung $AC$, qua $C$ dựng tiếp tuyến với đường tròn $(O)$, cắt $AB$ tại $D$. Kẻ $CH$ vuông góc với $AB\ (H \in AB)$, kẻ $BK$ vuông góc với $CD\ (K \in CD)$; $CH$ cắt $BK$ tại $E$.*
a) *Chứng minh $BK + BD < EC$.*
b) *Chứng minh $BH \cdot AD = AH \cdot BD$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-02-1.svg' | relative_url }}" alt="Hình vẽ Bài 3: Đường tròn (O) đường kính AB, tiếp tuyến CD và trực tâm B của tam giác CDE">
</figure>

a) Ta có: $\widehat{BCD} = \widehat{CAB}\left(= \dfrac{1}{2}\text{sđ}\stackrel{\frown}{BC}\right) = \widehat{ECD} \Rightarrow CB$ là tia phân giác của góc $\widehat{ECD} \Rightarrow BH = BK$.

Mặt khác, $B$ là giao điểm hai đường cao của $\triangle CDE$ nên là trực tâm, do đó $CB \perp ED$ tại $F$. Do đó $\triangle CDE$ cân tại $C$, suy ra $CD = CE$.

$\triangle CDH$ vuông nên $HD < CD \Leftrightarrow BH + BD < CD \Leftrightarrow BK + BD < CE$ (đpcm).

b) Vì $CA \perp CB$ nên $CA$ là phân giác ngoài của $\triangle CHD$ tại $C$. Theo tính chất đường phân giác ngoài của tam giác ta có:
$$\frac{AH}{AD} = \frac{BH}{BD} \Leftrightarrow BH \cdot AD = AH \cdot BD \quad (\text{đpcm}).$$

**Bài 4.** *Cho tam giác $ABC$ vuông cân tại $A$ và $M$ là điểm di động trên cạnh $BC$ ($M$ khác $B, C$). Hình chiếu của $M$ trên $AB, AC$ lần lượt là $H$ và $K$. Gọi $I$ là giao điểm của $BK$ và $CH$. Chứng minh rằng đường thẳng $IM$ luôn đi qua một điểm cố định.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-02-2.svg' | relative_url }}" alt="Hình vẽ Bài 4: Tam giác ABC vuông cân tại A và hình vuông ABEC">
</figure>

Gọi $O$ là trung điểm của $BC$. $E$ là điểm đối xứng của $A$ qua $O$. Ta có $ABEC$ là hình vuông. Gọi $P$ là giao điểm của $EK$ với $CH$, $Q$ là giao điểm của $EH$ với $BK$.

Ta có $BC$ là trung trực của $AE$ nên $MO \perp AE \Rightarrow \widehat{AOM} = 90^\circ$. Mặt khác, $AKMH$ là hình chữ nhật nên $5$ điểm $A, H, M, O, K$ cùng thuộc đường tròn tâm $F$ đường kính $KH$.

Vì $ABCE$ là hình vuông và $AHMK$ là hình chữ nhật nên suy ra: $\triangle CAH = \triangle ECK$ (c.g.c) $\Rightarrow \widehat{ACH} = \widehat{CEK}$. Vì $\widehat{ACH} + \widehat{HCE} = 90^\circ$ nên $\widehat{CEK} + \widehat{HCE} = 90^\circ \Rightarrow \triangle CEP$ vuông tại $P \Rightarrow CP \perp EK$ hay $HP \perp EK\ (1)$.

Chứng minh tương tự ta có: $KQ \perp EH\ (2)$. Từ $(1), (2)$ suy ra $I$ là trực tâm $\triangle EHK$. Do đó $EI \perp KH\ (3)$.

Ta lại có: $\widehat{KAO} = \widehat{HAO}\ (= 45^\circ) \Rightarrow \stackrel{\frown}{OK} = \stackrel{\frown}{OH} \Rightarrow OK = OH \Rightarrow OF \perp KH\ (4)$. Từ $(3), (4)$ suy ra $OF \parallel EI\ (5)$. Vì $OF$ là đường trung bình của $\triangle AME$ nên $OF \parallel EM\ (6)$.

Từ $(5), (6)$ suy ra hai đường thẳng $EI$ và $EM$ trùng nhau. Vậy đường thẳng $IM$ đi qua điểm cố định $E$ là đỉnh của hình vuông $ABEC$ khi $M$ di động trên cạnh $BC$.

**Bài 5.** *Tìm tất cả các giá trị của $x$ để:*
$$\sqrt[4]{(x - 2)(4 - x)} + \sqrt[4]{x - 2} + \sqrt[4]{4 - x} + 6x\sqrt{3x} - x^3 \le 30.$$

**Lời giải.** ĐK: $2 \le x \le 4$.

Đặt $\begin{cases} a = \sqrt[4]{x - 2} \\ b = \sqrt[4]{4 - x} \end{cases}\ (a \ge 0,\, b \ge 0) \Leftrightarrow \begin{cases} a^4 = x - 2 \\ b^4 = 4 - x \end{cases} \Rightarrow a^4 + b^4 = 2$. Khi đó:
$$\sqrt[4]{(x - 2)(4 - x)} + \sqrt[4]{x - 2} + \sqrt[4]{4 - x} = ab + a + b \quad (*).$$

Áp dụng BĐT Bunyakovsky cho $2$ bộ số $(a; b)$ và $(1; 1)$ ta có:
$$2 = a^4 + b^4 \Leftrightarrow 2^2 = 2(a^4 + b^4) \ge (a^2 + b^2)^2 \Leftrightarrow 2 \ge a^2 + b^2 \Leftrightarrow 2^2 \ge 2(a^2 + b^2) \ge (a + b)^2 \Leftrightarrow 2 \ge a + b \quad (1).$$

Lại áp dụng BĐT Cauchy cho $2$ số không âm: $2 \ge a + b \ge 2\sqrt{ab} \Leftrightarrow 1 \ge \sqrt{ab} \Leftrightarrow ab \le 1\ (2)$.

Từ $(1), (2)$ ta có: $ab + a + b \le 1 + 2 = 3\ (**)$. Từ $(*), (**)$ suy ra:
$$\sqrt[4]{(x - 2)(4 - x)} + \sqrt[4]{x - 2} + \sqrt[4]{4 - x} \le 3 \quad (4).$$
BĐT $(4)$ đúng khi $2 \le x \le 4$ **(a)**.

Ta có: $6x\sqrt{3x} - x^3 = x\sqrt{x}(6\sqrt{3} - x\sqrt{x})$. Áp dụng BĐT Cauchy cho $2$ số không âm:
$$x\sqrt{x}(6\sqrt{3} - x\sqrt{x}) \le \left(\frac{x\sqrt{x} + 6\sqrt{3} - x\sqrt{x}}{2}\right)^2 = 27 \quad (5).$$

BĐT $(5)$ đúng khi $\begin{cases} 6\sqrt{3} - x\sqrt{x} \ge 0 \\ x \ge 0 \end{cases} \Leftrightarrow 0 \le x \le 3\sqrt[3]{4}$ **(b)**.

Từ $(4), (5)$ suy ra: $\sqrt[4]{(x - 2)(4 - x)} + \sqrt[4]{x - 2} + \sqrt[4]{4 - x} + 6x\sqrt{3x} - x^3 \le 3 + 27 = 30$.

Từ **(a)**, **(b)** ta có nghiệm của bất phương trình đã cho là: $2 \le x \le 4$.
