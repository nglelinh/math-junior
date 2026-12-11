---
layout: thtt_article
title: "Giải bài kỳ trước (Bài T1/497 – T12/497, L1/497 – L2/497)"
slug: "08-giai-bai-ky-truoc-497"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 501
month: 3
year: 2019
magazine_pages: "19–27"
lang: vi
permalink: /thtt/501/08-giai-bai-ky-truoc-497/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

### Bài T1/497
*Tìm tất cả các số nguyên dương $n$ thỏa mãn $1! + 2! + 3! + \dots + n! = p^2 + q^2 + 5895$, trong đó $p, q$ là hai số nguyên tố. Quy ước rằng $n! = 1 \cdot 2 \cdot 3 \dots n$.*

**Lời giải.** Từ giả thiết ta có ngay $n > 3$. Khi đó tổng $1! + 2! + 3! + \dots + n! = 3 + 3! + \dots + n!$ chia hết cho $3$ vì với bất kì số nguyên $m \ge 3$ thì $m! = 1 \cdot 2 \cdot 3 \dots m$ chia hết cho $3$. Mặt khác, $5895$ chia hết cho $3$ nên từ giả thiết suy ra $p^2 + q^2$ phải chia hết cho $3$.

*Nhận xét.* Mỗi số chính phương chia cho $3$ có dư là $0$ hoặc $1$. Thực vậy, với số nguyên $k$ nếu $a = 3k$ thì $a^2 = 9k^2$, nếu $a = 3k + r$ với $r \in \{1, 2\}$ thì $r^2 \in \{1, 4\}$ nên $a^2 = 9k^2 + 6kr + r^2$ chia cho $3$ dư $1$.

Theo nhận xét trên thì $p^2 + q^2$ chia hết cho $3$ chỉ khi $p^2$ và $q^2$ đều chia hết cho $3$, suy ra $p$ và $q$ đều chia hết cho $3$, nhưng theo giả thiết $p$ và $q$ đều là số nguyên tố nên $p = q = 3$. Từ đó:
$$1! + 2! + 3! + \dots + n! = 3^2 + 3^2 + 5895 = 5913,$$
mà ta có $1! + 2! + 3! + 4! + 5! + 6! + 7! = 5913$ nên $n = 7$. $\square$

*Nguyễn Việt Hải*

---

### Bài T2/497
*Cho tam giác nhọn $ABC$ có đường cao $AH$, trung tuyến $BM$, phân giác $CK$ thỏa mãn điều kiện $HMK$ là tam giác đều. Chứng minh rằng $ABC$ là tam giác đều.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/figures/fig-08-t2.svg' | relative_url }}" alt="Tam giác ABC với đường cao AH, trung tuyến BM, phân giác CK và tam giác đều HMK">
</figure>

**Lời giải.** Ta có 2 kết quả sau:
1. Trong tam giác vuông, trung tuyến tương ứng với cạnh huyền bằng một nửa cạnh huyền.
2. Trong tam giác có trung tuyến tương ứng với một cạnh dài bằng nửa cạnh đó thì tam giác đó là tam giác vuông.

Giả sử $HMK$ là tam giác đều. Xét $\triangle AHC$ vuông tại $H$ ta có $HM = \dfrac{1}{2}AC$ (theo (1)), mà $KM = HM$ nên $KM = \dfrac{1}{2}AC$, khi đó theo (2) ta có $\triangle AKC$ vuông tại $K$. Trong $\triangle ABC$ có $CK$ vừa là đường cao vừa là đường phân giác nên $\triangle ABC$ cân tại $C$, suy ra $AC = BC$ và $CK$ cũng là đường trung tuyến, tức $K$ là trung điểm của $AB$. Khi đó trong tam giác vuông $AHB$ có $HK$ là trung tuyến nên $HK = \dfrac{1}{2}AB$. Lại có $HK = HM = \dfrac{1}{2}AC$, suy ra $AC = AB$. Vậy $ABC$ là tam giác đều. $\square$

*Nguyễn Thị Trường*

---

### Bài T3/497
*Giả sử $n$ là một số nguyên dương sao cho $3^n + 7^n$ chia hết cho $11$. Tìm số dư của $2^n + 17^n + 2018^{n^2}$ khi chia cho $11$.*

**Lời giải.** Ta đặt $n = 5k + r$ với $k, r \in \mathbb{N}, 0 \le r \le 4$. Đặt $s(n) = 3^n + 7^n$, ta có:
$$s(n) = 3^n + 7^n = (3^5)^k \cdot 3^r + (7^5)^k \cdot 7^r \equiv 3^r + 7^r \cdot (-1)^k \pmod{11}.$$
- Khi $k$ là số chẵn thì số dư của $s(n)$ trong phép chia cho $11$ là $2, 10, 3, 7, 7$ (tương ứng với $r = 0, 1, 2, 3, 4$), tức là $s(n)$ không chia hết cho $11$.
- Vậy $k$ phải là số lẻ. Trong trường hợp này số dư của $s(n)$ là $0, 7, 4, 3, 1$ tương ứng với $r = 0, 1, 2, 3, 4$. Như vậy $s(n)$ chia hết cho $11$ khi và chỉ khi $k$ là số lẻ và $r = 0$. Khi đó có:
$$2^n + 17^n + 2018^{n^2} \equiv 2^n + 6^n + 5^{n^2} = 2^{5k} + 6^{5k} + 5^{25k^2} \equiv (2^5)^k + (6^5)^k + (5^5)^{5k^2} \equiv (-1)^k + (-1)^k + 1^{5k^2} = -1 \pmod{11}.$$
Vậy số dư của $2^n + 17^n + 2018^{n^2}$ cho $11$ là $10$ khi $s(n)$ chia hết cho $11$. $\square$

*Vũ Đình Hoà*

---

### Bài T4/497
*Cho $(O)$ và một dây $BC$ cố định. $A$ di động trên cung lớn $BC$, $M, N$ lần lượt là trung điểm của $AB$ và $AC$. Chứng minh rằng hai đường cao $MM'$ và $NN'$ của $\triangle AMN$, mỗi đường đi qua một điểm cố định.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/figures/fig-08-t4.svg' | relative_url }}" alt="Đường tròn (O), dây BC cố định và hai đường cao MM', NN'">
</figure>

**Lời giải.** Kẻ đường kính $BK$ và $CQ$. Gọi $E$ là giao điểm của $MM'$ với $BQ$ và $I$ là giao điểm của $NN'$ với $CK$. Do $BK$ là đường kính của đường tròn $(O)$ nên $BA \perp KA$, suy ra $NN' \parallel AK$ (cùng vuông góc với $AB$).

Tam giác $ACK$ có $N$ là trung điểm $AC$ và $NI \parallel AK$ nên $NI$ là đường trung bình của $\triangle ACK$, do đó $I$ là trung điểm của $CK$. Vì các điểm $C, K$ cố định nên điểm $I$ cố định. Tương tự, $E$ là trung điểm của $BQ$ nên $E$ là điểm cố định. Vậy $MM'$ và $NN'$ lần lượt đi qua các điểm $E$ và $I$ cố định khi $A$ thay đổi trên cung lớn $BC$. $\square$

*Nguyễn Thanh Hồng*

---

### Bài T5/497
*Giải phương trình: $13x^2 - 5x - 13 = (16x - 11)\sqrt{2x^2 - 3}$.*

**Lời giải.** ĐK: $2x^2 - 3 \ge 0 \iff x \le -\dfrac{\sqrt{6}}{2}$ hoặc $x \ge \dfrac{\sqrt{6}}{2}$.
Phương trình đã cho tương đương với:
$$5(2x^2 - 3) - (16x - 11)\sqrt{2x^2 - 3} + 3x^2 - 5x + 2 = 0.$$
Đặt $t = \sqrt{2x^2 - 3}, t \ge 0$, ta được $5t^2 - (16x - 11)t + 3x^2 - 5x + 2 = 0$. Có $\Delta = (16x - 11)^2 - 20(3x^2 - 5x + 2) = (14x - 9)^2$, nên $t = \dfrac{x - 1}{5}$ hoặc $t = 3x - 2$.
- **TH1:** $t = \dfrac{x - 1}{5} \ge 0 \iff \begin{cases} x \ge 1 \\ \sqrt{2x^2 - 3} = \dfrac{x - 1}{5}. \end{cases}$ Với $x \ge 1$, phương trình cho $25(2x^2 - 3) = (x - 1)^2 \iff 49x^2 + 2x - 76 = 0 \iff x = \dfrac{-1 + 5\sqrt{149}}{49}$.
- **TH2:** $t = 3x - 2 \ge 0 \iff x \ge \dfrac{2}{3}$ và $2x^2 - 3 = (3x - 2)^2 \iff 7x^2 - 12x + 7 = 0$ (vô nghiệm vì $\Delta' = -13 < 0$).

Vậy phương trình có nghiệm duy nhất $x = \dfrac{-1 + 5\sqrt{149}}{49}$. $\square$

*Nguyễn Anh Dũng*

---

### Bài T6/497
*Giải hệ phương trình: $\begin{cases} \sqrt{4x^2 + 5} + \sqrt{4y^2 + 5} = 6|xy| \\ 2^{\frac{1}{x^8} + \frac{2}{y^4}} + 2^{\frac{1}{y^8} + \frac{2}{x^4}} = 16. \end{cases}$*

**Lời giải.** ĐK: $x \ne 0, y \ne 0$. Đặt $a = \dfrac{1}{x^2}, b = \dfrac{1}{y^2}$ ($a > 0, b > 0$), hệ trở thành:
$$\begin{cases} \sqrt{4a + 5ab} + \sqrt{4b + 5ab} = 6 & (1) \\ 2^{a^4 + 2b^2} + 2^{b^4 + 2a^2} = 16. & (2) \end{cases}$$
Áp dụng BĐT Cauchy vào (2): $16 \ge 2\sqrt{2^{a^4 + b^4 + 2(a^2 + b^2)}} \iff a^4 + b^4 + 2(a^2 + b^2) \le 6$. Theo BĐT Bunyakovsky, $2(a^4 + b^4) \ge (a^2 + b^2)^2$, suy ra $\dfrac{(a^2 + b^2)^2}{2} + 2(a^2 + b^2) \le 6 \Rightarrow (a^2 + b^2 - 2)(a^2 + b^2 + 6) \le 0 \Rightarrow a^2 + b^2 \le 2$. Từ đó $ab \le 1$ và $a + b \le 2$.
Áp dụng BĐT Bunyakovsky vào (1): $6^2 = (\sqrt{4a + 5ab} + \sqrt{4b + 5ab})^2 \le 2[4(a + b) + 10ab] \le 2(8 + 10) = 36$. Dấu bằng xảy ra khi $a = b = 1 \iff x = \pm 1; y = \pm 1$. Vậy hệ có $4$ nghiệm $(1; 1), (1; -1), (-1; 1), (-1; -1)$. $\square$

*Phạm Thị Bạch Ngọc*

---

### Bài T7/497
*Chứng minh bất đẳng thức sau đúng với mọi số thực dương $a, b, c$:*
$$a^2 + b^2 + c^2 \ge \frac{1}{2}(ab + bc + ca) + \sqrt{\frac{2(a + b + c)(a^3b^3 + b^3c^3 + c^3a^3)}{(a + b)(b + c)(c + a)}}.$$

**Lời giải.** Sử dụng đồng nhất thức $(x + y)w + (y + z)u + (z + x)v = (x + y + z)(u + v + w) - (xu + yv + zw)$ và bất đẳng thức Bunyakovsky cho $(x + y + z)^2$ và $(u + v + w)^2$, ta chứng minh được bổ đề:
$$(x + y)w + (y + z)u + (z + x)v \ge 2\sqrt{(xy + yz + zx)(uv + vw + wu)}. \quad (1)$$
Áp dụng (1) với $(x, y, z) = (a^3, b^3, c^3)$ và $(u, v, w) = \left(\dfrac{1}{b + c}, \dfrac{1}{c + a}, \dfrac{1}{a + b}\right)$, ta thu được:
$$\frac{b^3 + c^3}{b + c} + \frac{c^3 + a^3}{c + a} + \frac{a^3 + b^3}{a + b} \ge 2\sqrt{a^3b^3 + b^3c^3 + c^3a^3} \cdot \sqrt{\frac{1}{(a + b)(b + c)} + \frac{1}{(b + c)(c + a)} + \frac{1}{(c + a)(a + b)}}$$
hay $2(a^2 + b^2 + c^2) - (ab + bc + ca) \ge 2\sqrt{\dfrac{2(a + b + c)(a^3b^3 + b^3c^3 + c^3a^3)}{(a + b)(b + c)(c + a)}}$, suy ra điều phải chứng minh. $\square$

*Nguyễn Văn Mậu*

---

### Bài T8/497
*Cho tam giác $ABC$ có tâm đường tròn nội tiếp là $I$, trọng tâm là $G$. Kéo dài $AG, BG, CG$ lần lượt cắt đường tròn ngoại tiếp tam giác $ABC$ tại $A_2, B_2, C_2$. Chứng minh rằng $GA_2 + GB_2 + GC_2 \ge IA + IB + IC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/figures/fig-08-t8.svg' | relative_url }}" alt="Tam giác ABC với trọng tâm G và giao điểm A2, B2, C2 trên đường tròn ngoại tiếp">
</figure>

**Lời giải.** Đặt $BC = a, AC = b, AB = c$. Từ $a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC} = \vec{0}$, bình phương hai vế và dùng định lí hàm số côsin ta thu được $\dfrac{IA^2}{bc} + \dfrac{IB^2}{ca} + \dfrac{IC^2}{ab} = 1$. Theo BĐT Schwarz:
$$\frac{IA^2}{bc} + \frac{IB^2}{ca} + \frac{IC^2}{ab} \ge \frac{(IA + IB + IC)^2}{bc + ca + ab} \Rightarrow \sqrt{bc + ca + ab} \ge IA + IB + IC. \quad (1)$$
Gọi $M$ là trung điểm của $BC$, khi đó $MA \cdot MA_2 = MB \cdot MC = \dfrac{a^2}{4} \Rightarrow MA_2 = \dfrac{a^2}{4MA}$. Từ đó:
$$GA_2 = GM + MA_2 = \frac{MA}{3} + \frac{a^2}{4MA} \ge \frac{a}{\sqrt{3}}.$$
Tương tự $GB_2 \ge \dfrac{b}{\sqrt{3}}$, $GC_2 \ge \dfrac{c}{\sqrt{3}}$, suy ra $GA_2 + GB_2 + GC_2 \ge \dfrac{a + b + c}{\sqrt{3}} \ge \sqrt{bc + ca + ab} \ge IA + IB + IC$. Đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều. $\square$

*Hồ Quang Vinh*

---

### Bài T9/497
*Cho các hàm số liên tục $f, g : [a; b] \to [a; b]$ thỏa mãn $f(g(x)) = g(f(x))$; $a, b$ là các số thực hữu hạn. Chứng minh rằng phương trình $f(x) = g(x)$ có nghiệm.*

**Lời giải.** Xét $h(x) = f(x) - g(x)$ liên tục trên $[a; b]$. Giả sử $h(x) = 0$ vô nghiệm, suy ra $h(x) > 0, \forall x \in [a; b]$ hoặc $h(x) < 0, \forall x \in [a; b]$.
- **TH1:** $h(x) > 0, \forall x \in [a; b]$. Khi đó $\exists \varepsilon > 0 : f(x) \ge g(x) + \varepsilon, \forall x \in [a; b]$. Bằng quy nạp theo $n$ (dùng $f(g(x)) = g(f(x))$), ta chứng minh được $f^n(x) \ge g^n(x) + n\varepsilon$, $\forall x \in [a; b], \forall n \in \mathbb{N}$. Suy ra $b \ge f^n(x) \ge g^n(x) + n\varepsilon \ge a + n\varepsilon$. Cho $n \to \infty$ thì $a + n\varepsilon \to \infty$, mâu thuẫn vì $b$ hữu hạn.
- **TH2:** $h(x) < 0, \forall x \in [a; b]$, tương tự dẫn đến $a \le b + n\varepsilon \to -\infty$, vô lí.

Vậy phương trình $f(x) = g(x)$ có nghiệm. $\square$

*Trần Hữu Nam*

---

### Bài T10/497
*Tìm tất cả các cặp số nguyên $(m, n)$ thỏa mãn $m^5n + 2019$ và $mn^5 + 2019$ là hai lũy thừa ba của các số nguyên.*

**Lời giải.** *(Của bạn Đỗ Nguyễn An Huy, 10 Toán, THPT chuyên Lê Quý Đôn, Quảng Trị).*
Với mọi số nguyên $a$ thì $a^3 \equiv 0, \pm 1 \pmod 9$ và $a^6 \equiv 0, 1 \pmod 9$.
Giả sử $m^5n + 2019 = a^3$ và $mn^5 + 2019 = b^3$.
- Nếu $a \,\vdots\, 3$: vì $2019 \,\vdots\, 3$ nên $m \,\vdots\, 3$ hoặc $n \,\vdots\, 3$. Nếu $m \,\vdots\, 3 \Rightarrow m^5n \,\vdots\, 27$, mà $a^3 \,\vdots\, 27 \Rightarrow 2019 \,\vdots\, 27$ (vô lí). Nếu $n \,\vdots\, 3 \Rightarrow mn^5 \,\vdots\, 27 \Rightarrow b^3 \,\vdots\, 27 \Rightarrow 2019 \,\vdots\, 27$ (vô lí).
- Vậy $a \not\vdots 3, b \not\vdots 3 \Rightarrow a^3, b^3 \equiv \pm 1 \pmod 9 \Rightarrow m^5n, mn^5 \equiv 5 \text{ hoặc } 7 \pmod 9$. Do đó $(mn)^6 = (m^5n)(mn^5) \equiv 25, 35, 49 \equiv 7, 8, 4 \pmod 9$, trái với nhận xét $c^6 \equiv 0, 1 \pmod 9$. Vậy không tồn tại cặp $(m, n)$ nào thỏa mãn. $\square$

*Đặng Hùng Thắng*

---

### Bài T11/497
*Cho tập hợp $S = \{1, 2, 3, \dots, 2019\}$ và $S_1, S_2, \dots, S_{410}$ là các tập con của $S$ sao cho với mọi phần tử $i \in S$, tồn tại đúng $40$ tập hợp chứa $i$. Chứng minh rằng tồn tại các chỉ số $j, k, l \in \{1, 2, \dots, 410\}$ đôi một phân biệt sao cho $|S_j \cap S_k \cap S_l| \le 1$.*

**Lời giải.** Phản chứng: giả sử với mọi $1 \le j < k < l \le 410$, $|S_j \cap S_k \cap S_l| \ge 2$.
Kí hiệu $a = \displaystyle\sum_{1 \le j < k < l \le 410} |S_j \cap S_k \cap S_l|$. Theo giả sử phản chứng thì $a \ge 2 C_{410}^3$. Mặt khác, đếm theo phần tử: mỗi phần tử của $S$ thuộc đúng $40$ tập hợp $S_i$, suy ra $a = 2019 \cdot C_{40}^3$. Do đó $2019 \cdot C_{40}^3 \ge 2 C_{410}^3$, điều này mâu thuẫn vì $2019 \cdot C_{40}^3 = 19947720 < 2 C_{410}^3 = 22805840$. Vậy tồn tại $j, k, l$ đôi một phân biệt sao cho $|S_j \cap S_k \cap S_l| \le 1$. $\square$

*Nguyễn Minh Đức*

---

### Bài T12/497
*Cho tứ giác nội tiếp $ABCD$ với $E$ là giao điểm của $AC$ và $BD$. Hai đường tròn $(EAD)$ và $(EBC)$ cắt nhau tại $F$ khác $E$. Trung trực của các đoạn thẳng $BD, AC$ lần lượt cắt $FB, FA$ theo thứ tự tại $K, L$. Chứng minh rằng $KL$ chia đôi đoạn thẳng $AB$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/figures/fig-08-t12.svg' | relative_url }}" alt="Tứ giác nội tiếp ABCD với hai đường tròn (EAD), (EBC) cắt nhau tại F">
</figure>

**Lời giải.** Gọi $M, P, Q$ theo thứ tự là trung điểm của $AB, AC, BD$; $X, Y$ theo thứ tự là hình chiếu của $F$ trên $AC, BD$. Dễ thấy $FX \parallel LP$ và $FY \parallel KQ$. (1)
Dễ thấy $(AC, AF) \equiv (AE, AF) \equiv (DE, DF) \equiv (DB, DF) \pmod\pi$ và $(CA, CF) \equiv (CE, CF) \equiv (BE, BF) \equiv (BD, BF) \pmod\pi$. Do đó $\triangle FAC \backsim \triangle FDB$ (cùng hướng). (2)
Từ (1) và (2), theo định lí Thales:
$$\frac{\overline{MA}}{\overline{MB}} \cdot \frac{\overline{KB}}{\overline{KF}} \cdot \frac{\overline{LF}}{\overline{LA}} = (-1) \cdot \frac{\overline{QB}}{\overline{QY}} \cdot \frac{\overline{PX}}{\overline{PA}} = (-1) \cdot \left(-\frac{\overline{QD}}{\overline{QY}}\right) \cdot \frac{\overline{QY}}{\overline{QD}} = 1.$$
Vậy theo định lí Menelaus, $M, K, L$ thẳng hàng. $\square$

*Nguyễn Minh Hà*

---

### Bài L1/497
*Tại $O$ trên mặt nước có một nguồn phát sóng với tần số $f = 80\text{ Hz}$, tốc độ truyền sóng là $1{,}6\text{ m/s}$. Ba điểm $A, B, O$ nằm trên mặt nước tạo thành tam giác vuông tại $O$. Biết $OA = 9\text{ cm}; OB = 12\text{ cm}$. Xác định số điểm dao động cùng pha với $A$ trên đoạn $BA$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/figures/fig-08-l1.svg' | relative_url }}" alt="Tam giác vuông OAB với đường cao OH và điểm P trên AB">
</figure>

**Lời giải.** Gọi $OH$ là đường cao của tam giác $OAB$. Ta tính được $OH = 7{,}2\text{ cm}$, bước sóng $\lambda = \dfrac{v}{f} = 2\text{ cm}$. Vì $OA = 9\text{ cm} = 4{,}5\lambda$ nên dao động tại $A$ ngược pha với tại $O$. Điểm $P \in AB$ dao động cùng pha với $A$ (tức ngược pha với $O$) khi $OP = \left(k + \dfrac{1}{2}\right)\lambda$ ($k \in \mathbb{Z}$).
- Khi $P \in AH$: $7{,}2 < OP < 9 \iff 3{,}1 < k < 4$, không có giá trị nguyên $k$ nào.
- Khi $P \in BH$: $7{,}2 < OP \le 12 \iff 3{,}1 < k \le 5{,}5$, có $2$ điểm ($k = 4, 5$).

Vậy trên đoạn $BH$ có $2$ điểm dao động cùng pha với $A$. $\square$

*Nguyễn Xuân Quang*

---

### Bài L2/497
*Đoạn mạch điện $AB$ gồm hai đoạn mạch $AM$ và $MB$ nối tiếp nhau. Trên đoạn $AM$ chứa biến trở và cuộn cảm thuần, trên đoạn $MB$ chỉ chứa tụ điện. Đặt vào hai đầu $A, B$ điện áp $u_{AB} = U\sqrt{2}\cos\left(100\pi t - \dfrac{\pi}{3}\right)\text{ (V)}$ và điều chỉnh biến trở sao cho công suất tiêu thụ trên $AB$ đạt cực đại $P_{\max} = 45\text{ W}$. Biết khi đó $u_{AM} = 120\sqrt{2}\cos\left(100\pi t + \dfrac{\pi}{4}\right)\text{ (V)}$. Xác định điện dung của tụ điện?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/figures/fig-08-l2a.svg' | relative_url }}" alt="Sơ đồ mạch điện AB gồm biến trở R, cuộn cảm L và tụ điện C">
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/figures/fig-08-l2b.svg' | relative_url }}" alt="Giản đồ vectơ điện áp mạch AB">
</figure>

**Lời giải.** Khi công suất tiêu thụ trên $AB$ cực đại thì $R = |Z_L - Z_C|$, suy ra $\widehat{NAB} = 45^\circ$. Theo đề bài $\widehat{MAB} = 105^\circ$, suy ra $\widehat{MAN} = 60^\circ$.
Ta có:
- $U_R = U_{AM}\cos\widehat{MAN} = 120\cos 60^\circ = 60\text{ (V)}$;
- $R = \dfrac{U_R^2}{P_{\max}} = 80\text{ (}\Omega\text{)}$;
- $U_L = U_{AM}\sin\widehat{MAN} = 60\sqrt{3}\text{ (V)}$;
- $U_C = U_L + U_R = 60(\sqrt{3} + 1)\text{ (V)}$;
- $\dfrac{Z_C}{R} = \dfrac{U_C}{U_R} = \sqrt{3} + 1$.

Suy ra $Z_C = 218{,}6\text{ (}\Omega\text{)}$ và $C = 15\text{ (}\mu\text{F)}$. $\square$

*Đinh Thị Thái Quỳnh*
