---
layout: thtt_article
title: "Lời giải các bài toán thi Olympic Toán Quốc tế lần thứ 36 tại Toronto (Canada)"
slug: "06-loi-giai-olympic-toan-quoc-te-lan-thu-36"
section: "Các kì thi toán"
author: "Nguyễn Văn Mậu"
issue: 224
month: "02"
year: 1996
magazine_pages: "12–14"
pages: "12–14"
lang: vi
permalink: /thtt/224/06-loi-giai-olympic-toan-quoc-te-lan-thu-36/
---

## Câu 1 (Bulgari)

**Đề bài.** Cho $A, B, C$ và $D$ là bốn điểm phân biệt trên một đường thẳng và được sắp theo thứ tự đó. Các đường tròn đường kính $AC$ và $BD$ cắt nhau tại các điểm $X$ và $Y$. Đường thẳng $XY$ cắt $BC$ tại $Z$. Cho $P$ là một điểm trên đường thẳng $XY$ khác $Z$. Đường thẳng $CP$ cắt đường tròn đường kính $AC$ tại $C$ và $M$, đường thẳng $BP$ cắt đường tròn đường kính $BD$ tại $B$ và $N$. Chứng minh rằng các đường thẳng $AM, DN$ và $XY$ đồng quy.

**Giải** *(Nguyễn Thế Phương)*.  
a) Xét trường hợp $P \ne X$, $P \ne Y$.  
Do $XY$ là trục đẳng phương của hai đường tròn đường kính $AC$ và $BD$ nên:
$$\overline{PM} \cdot \overline{PC} = \overline{PN} \cdot \overline{PB}. \tag{1}$$

Đồng thời $XY \perp AD$ kéo theo $\angle PZD = 90^\circ$. Giả sử $AM \cap XY = \{K\}$. Vì $M$ nằm trên đường tròn đường kính $AC$ nên $\angle AMC = 90^\circ$ và $\angle KMC = 90^\circ$. Vậy $\angle KMC = \angle KZC = 90^\circ$. Suy ra bốn điểm $K, M, C, Z$ cùng thuộc một đường tròn (gọi đường tròn đó là $(v)$). Ta có:
$$\mathcal{P}_{P/(v)} = \overline{PM} \cdot \overline{PC}, \qquad \mathcal{P}_{P/(v)} = \overline{PK} \cdot \overline{PZ}.$$
Suy ra:
$$\overline{PM} \cdot \overline{PC} = \overline{PK} \cdot \overline{PZ}. \tag{2}$$

Tương tự, nếu $DN \cap XY = \{K'\}$ thì:
$$\overline{PN} \cdot \overline{PB} = \overline{PK'} \cdot \overline{PZ}. \tag{3}$$

Từ $(1), (2)$ và $(3)$ ta có $\overline{PK} \cdot \overline{PZ} = \overline{PK'} \cdot \overline{PZ}$. Do $P \ne Z$ nên $K' = K$. Vậy $AM, DN, XY$ đồng quy.

b) Trường hợp $P = X$. Khi đó $M = X$ và $N = X$. Do vậy $AM, DN$ và $XY$ đồng quy.

c) Trường hợp $P = Y$ được xét tương tự b).

**Nhận xét.** Cả 6 bạn trong đội tuyển đều có lời giải đúng và đều đạt điểm tối đa (7 điểm).

## Câu 2 (Nga)

**Đề bài.** Giả sử $a, b$ và $c$ là các số thực dương thỏa mãn điều kiện $abc = 1$. Chứng minh rằng:
$$\frac{1}{a^3(b + c)} + \frac{1}{b^3(c + a)} + \frac{1}{c^3(a + b)} \ge \frac{3}{2}.$$

**Giải** *(Phạm Quang Tuấn)*.  
Đặt $\dfrac{1}{a} = x$, $\dfrac{1}{b} = y$, $\dfrac{1}{c} = z$, thì $x > 0, y > 0, z > 0$, $xyz = 1$. Theo bất đẳng thức giữa trung bình cộng và trung bình nhân (và bất đẳng thức Nesbitt) thì:
$$x + y + z \ge 3 \quad \text{và} \quad \frac{x}{y + z} + \frac{y}{z + x} + \frac{z}{x + y} \ge \frac{3}{2}.$$

Khi đó bất đẳng thức cần chứng minh có dạng:
$$\frac{x^2}{y + z} + \frac{y^2}{z + x} + \frac{z^2}{x + y} \ge \frac{3}{2}. \tag{1}$$

Không mất tính tổng quát có thể coi $x \ge y \ge z > 0$. Khi đó $\dfrac{x}{y + z} \ge \dfrac{y}{z + x} \ge \dfrac{z}{x + y} > 0$. Do vậy, theo bất đẳng thức Trêbưsép thì:
$$\frac{x^2}{y + z} + \frac{y^2}{z + x} + \frac{z^2}{x + y} \ge \left(\frac{x + y + z}{3}\right)\left(\frac{x}{y + z} + \frac{y}{z + x} + \frac{z}{x + y}\right) \ge \frac{3}{3} \cdot \frac{3}{2} = \frac{3}{2}.$$

Dấu đẳng thức xảy ra khi và chỉ khi $x = y = z = 1$ hay $a = b = c = 1$.

**Nhận xét.** Đa số các bạn trong đội tuyển đều áp dụng bất đẳng thức Côsi để giải bài này và đều đạt điểm tối đa. Một điều đáng ngạc nhiên là có rất nhiều học sinh của một số đội tuyển mạnh đã không giải được bài này.

## Câu 3 (Cộng hòa Séc)

**Đề bài.** Xác định tất cả các số nguyên $n > 3$ sao cho tồn tại $n$ điểm $A_1, A_2, \dots, A_n$ trong mặt phẳng và các số thực $r_1, r_2, \dots, r_n$ thỏa mãn hai điều kiện sau:
- (i) Không có $3$ điểm nào trong số $A_1, A_2, \dots, A_n$ thẳng hàng;
- (ii) Với mỗi bộ $i, j, k$ ($1 \le i < j < k \le n$), các tam giác $A_i A_j A_k$ có diện tích bằng $r_i + r_j + r_k$.

**Giải** *(Đào Hải Long)*.  
Ta thấy $n = 4$ thỏa mãn các tính chất (i) và (ii) của bài ra. Thật vậy, chỉ cần chọn $4$ điểm $A_1, A_2, A_3, A_4$ là $4$ đỉnh của hình vuông cạnh $1$ và bộ $4$ số $r_j = \dfrac{1}{6}$, $j = 1, 2, 3, 4$.

Ta chứng minh $n \ge 5$ không thỏa mãn các điều kiện của bài toán. Ta thấy ngay, chỉ cần xét trường hợp $n = 5$ là đủ. Ta có các nhận xét sau đây:

**Nhận xét 1.** Nếu $4$ điểm $A_i, A_j, A_k, A_l$ là $4$ đỉnh của tứ giác lồi $A_i A_j A_k A_l$ thì $r_i + r_k = r_j + r_l$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/224/figures/fig-09-imo36-c3.svg' | relative_url }}" alt="Tứ giác lồi A_i A_j A_k A_l — Minh họa Nhận xét 1 Câu 3 IMO 36">
  <figcaption>Minh họa Nhận xét 1 — Câu 3</figcaption>
</figure>

Thật vậy, theo giả thiết, từ hệ thức $s(A_i A_j A_k) + s(A_i A_k A_l) = s(A_i A_j A_l) + s(A_k A_j A_l)$, ta có:
$$r_i + r_j + r_k + r_i + r_k + r_l = r_i + r_j + r_l + r_k + r_j + r_l \Rightarrow r_i + r_k = r_j + r_l.$$

**Nhận xét 2.** Nếu $A_l$ nằm bên trong tam giác $A_i A_j A_k$ thì $3r_l + r_i + r_j + r_k = 0$.

Ta có $s(A_i A_k A_l) + s(A_i A_j A_l) + s(A_k A_j A_l) = s(A_i A_j A_k)$, hay:
$$(r_i + r_k + r_l) + (r_i + r_j + r_l) + (r_k + r_j + r_l) = r_i + r_j + r_k.$$
Từ đây ta có ngay hệ thức cần chứng minh.

**Trở lại bài toán.** Xét bao lồi của $5$ điểm $A_1, \dots, A_5$. Có các trường hợp sau đây:

1) Bao lồi là tam giác $A_{i_3} A_{i_4} A_{i_5}$ còn $A_{i_1}, A_{i_2}$ nằm trong tam giác đó. Theo Nhận xét 2:
$$3r_{i_1} + r_{i_3} + r_{i_4} + r_{i_5} = 0, \tag{1}$$
$$3r_{i_2} + r_{i_3} + r_{i_4} + r_{i_5} = 0. \tag{2}$$
Từ $(1)$ và $(2)$ kéo theo $3r_{i_1} + 3r_{i_2} + 2r_{i_3} + 2r_{i_4} + 2r_{i_5} = 0$, dẫn đến điều vô lí sau:
$$s(A_{i_1} A_{i_2} A_{i_3}) + s(A_{i_1} A_{i_2} A_{i_4}) + s(A_{i_1} A_{i_2} A_{i_5}) + s(A_{i_3} A_{i_4} A_{i_5}) = 0.$$

2) Bao lồi là tứ giác $A_{i_2} A_{i_3} A_{i_4} A_{i_5}$ và $A_{i_1}$ nằm trong tứ giác đó. Không mất tính tổng quát, coi $A_{i_1}$ thuộc $\triangle A_{i_2} A_{i_3} A_{i_4}$. Khi đó theo Nhận xét 1:
$$\begin{cases} r_{i_3} + r_{i_5} = r_{i_2} + r_{i_4} \\ r_{i_1} + r_{i_5} = r_{i_2} + r_{i_4} \end{cases} \Rightarrow r_{i_1} = r_{i_3}.$$
(Mặt khác theo Nhận xét 2, $3r_{i_1} + r_{i_2} + r_{i_3} + r_{i_4} = 0$, suy ra mâu thuẫn với diện tích dương).

3) Bao lồi là ngũ giác $A_1 A_2 A_3 A_4 A_5$. Do các tứ giác $A_1 A_3 A_4 A_5$ và $A_2 A_3 A_4 A_5$ là tứ giác lồi, nên:
$$\begin{cases} r_1 + r_4 = r_3 + r_5 \\ r_2 + r_4 = r_3 + r_5 \end{cases} \Rightarrow r_1 = r_2.$$
Tương tự sẽ có $r_1 = r_2 = r_3 = r_4 = r_5$. Vậy $s(A_1 A_2 A_3) = s(A_1 A_2 A_4) = s(A_1 A_2 A_5)$ và do đó $A_3, A_4, A_5$ thẳng hàng (vô lí).

**Kết luận:** $n = 4$.

**Nhận xét.** Các bạn khác trong đội tuyển đều giải theo phương pháp tương tự. Bạn Cao Văn Hạnh đạt 5/7 (vì xét thiếu trường hợp), các bạn khác đều đạt điểm tối đa.

## Câu 4 (Ba Lan)

**Đề bài.** Tìm giá trị lớn nhất của $x_0$ để tồn tại dãy các số thực dương $x_0, x_1, \dots, x_{1995}$ thỏa mãn $2$ điều kiện:
- (i) $x_0 = x_{1995}$;
- (ii) $x_{i-1} + \dfrac{2}{x_{i-1}} = 2x_i + \dfrac{1}{x_i}$ với mọi $i = 1, 2, \dots, 1995$.

**Giải** *(Cao Văn Hạnh)*.  
Xét dãy $\{x_i\}_{i=0}^{1995}$ thỏa mãn cả hai điều kiện (i) và (ii). Từ giả thiết
$$x_{i-1} + \frac{2}{x_{i-1}} = 2x_i + \frac{1}{x_i} \quad \forall i = 1, 2, \dots, 1995$$
suy ra:
$$\left[\begin{aligned} x_i &= \frac{1}{2} x_{i-1} \\ x_i &= \frac{1}{x_{i-1}} \end{aligned}\right. \qquad \forall i = 1, 2, \dots, 1995.$$

Ta sẽ chứng minh công thức quy nạp:
$$x_i = 2^{n_i} x_0^{m_i}, \quad n_i \in \{-i, -i + 1, \dots, -1, 0, 1, \dots, i - 1\}, \quad m_i \in \{-1, 1\} \quad \forall i = 1, 2, \dots, 1995. \tag{*}$$

Thật vậy, từ $x_{i+1} = \dfrac{1}{2} x_i$ hoặc $x_{i+1} = \dfrac{1}{x_i}$ suy ra:
$$\left[\begin{aligned} x_{i+1} &= 2^{n_i - 1} x_0^{m_i} = 2^{n_{i+1}} x_0^{m_{i+1}} \\ x_{i+1} &= 2^{-n_i} x_0^{-m_i} = 2^{n_{i+1}} x_0^{m_{i+1}}. \end{aligned}\right.$$
Từ giả thiết quy nạp $n_i \in \{-i, -i + 1, \dots, i - 1\}$ và $m_i \in \{-1, 1\}$, suy ra $n_{i+1} \in \{-i - 1, -i, \dots, i\}$ và $m_{i+1} \in \{-1, 1\}$. Vậy khẳng định đúng với $i + 1$.

Đặt $j = \max\{i \mid i = 1, \dots, 1995; \; x_i = 2^{n_i} x_0^{-1}\}$. Để ý rằng chỉ số $j$ luôn tồn tại. Ta xét hai khả năng:

1) $j = 1995$: Khi đó $x_{1995} = 2^{n_{1995}} x_0^{-1} = x_0$. Vậy $x_0^2 = 2^{n_{1995}} \le 2^{1994}$ hay $x_0 \le 2^{997}$. Dấu đẳng thức xảy ra khi $x_i = 2^{-i} x_0$ với mọi $i = 1, 2, \dots, 1994$ và $x_{1995} = x_{1994}^{-1}$.

2) $j < 1995$: Khi đó $m_{1995} = 1$ và số lần đổi dấu của dãy $m_0, m_1, \dots, m_{1995}$ là một số chẵn (tức là tồn tại một số chẵn các cặp số $(x_{i-1}, x_i)$, $i = 1, \dots, 1995$, sao cho $x_i = x_{i-1}^{-1}$). Nếu $x_i = x_{i-1}^{-1}$ thì $n_{i-1}$ và $n_i$ cùng tính chẵn lẻ, còn nếu $x_i = \dfrac{1}{2} x_{i-1}$ thì $n_{i-1}$ và $n_i$ khác tính chẵn lẻ. Do $1995$ lẻ nên $n_0$ và $n_{1995}$ khác tính chẵn lẻ, điều đó mâu thuẫn với giả thiết $x_{1995} = 2^{n_{1995}} x_0$ ($n_{1995} = n_0 = 0$). Vậy khả năng 2 không xảy ra.

**Kết luận:** Giá trị lớn nhất của $x_0$ bằng $2^{997}$.

**Nhận xét.** Các bạn khác đều giải theo phương pháp tương tự và đều đạt điểm tối đa.

## Câu 5 (New Zealand)

**Đề bài.** Cho $ABCDEF$ là một lục giác lồi có $AB = BC = CD$, $DE = EF = FA$ và $\widehat{BCD} = \widehat{EFA} = 60^\circ$. Cho $G$ và $H$ là $2$ điểm nằm bên trong lục giác sao cho $\widehat{AGB} = \widehat{DHE} = 120^\circ$. Chứng minh rằng:
$$AG + GB + GH + DH + HE \ge CF.$$

**Giải** *(Nguyễn Thế Trung)*.  
Ta chứng minh bổ đề sau: *Cho tam giác đều $ABC$ nội tiếp trong đường tròn tâm $O$ và $M$ là một điểm trên cung nhỏ $\overparen{BC}$ thì $MA = MB + MC$.* Thật vậy, lấy $N$ trên $AM$ sao cho $MN = MB$ thì $BN = BM$ và $\angle ABN = \angle MBC$. Suy ra $\triangle ABN = \triangle CBN$ (tức $\triangle ABN = \triangle CBM$). Vậy $AN = CM$ và do đó $AM = AN + NM = CM + BM$.

Trở lại bài toán: từ $BC = CD$ và $\angle BCD = 60^\circ$ suy ra $BD = BC = AB$. Tương tự, từ $EF = FA$ và $\angle EFA = 60^\circ$ suy ra $AE = EF = DE$. Vậy $BE$ là trục đối xứng của tứ giác $ABDE$.

Lấy $K$ đối xứng với $C$, $L$ đối xứng với $F$ qua $BE$ thì hai lục giác $ABCDEF$ và $DBKAEL$ là ảnh của nhau qua phép đối xứng trên và vì vậy $KL = CF$.

Vì $\triangle AKB, \triangle DEL$ là các tam giác đều và $\angle AGB = \angle DHE = 120^\circ$ nên theo Bổ đề trên thì:
$$KG = AG + GB, \qquad HL = DH + HE.$$
Do đó:
$$AG + GB + GH + DH + EH = KG + GH + HL \ge KL,$$
hay $AG + GB + GH + DH + HE \ge CF$. Dấu đẳng thức xảy ra khi $K, G, H, L$ thẳng hàng.

**Nhận xét.** Tất cả các bạn trong đội tuyển đều giải đúng và bằng phương pháp tương tự.

## Câu 6 (Ba Lan)

**Đề bài.** Cho $p$ là một số nguyên tố lẻ. Tìm số các tập con $A$ của tập hợp $\{1, 2, \dots, 2p\}$, biết rằng:
- (i) $A$ chứa đúng $p$ phần tử;
- (ii) Tổng tất cả các phần tử của $A$ chia hết cho $p$.

**Giải** *(Ngô Đắc Tuấn)*.  
Với mỗi $i = 1, \dots, p$, đặt $A_i = \{(a_1, \dots, a_p)\}$ không có thứ tự với $a_j \in \{1, \dots, 2p\}$, $a_1 + \dots + a_p$ chia hết cho $p$ và trong bộ $(a_1, \dots, a_p)$ có đúng một số xuất hiện $i$ lần, các số còn lại xuất hiện đúng một lần. Khi đó $A_1$ chính là tập các tập con $A$ của $\{1, \dots, 2p\}$ thỏa mãn (i) và (ii).

Kí hiệu:
- $\overline{A}_i$ là tập nhận từ $A_i$ bằng cách trong mỗi bộ $(a_1, \dots, a_p)$ loại $i$ số giống nhau ($i = 1, \dots, p$);
- $\overline{\overline{A}}_i$ là tập nhận từ $A_i$ bằng cách trong mỗi bộ $(a_1, \dots, a_p)$ loại $i - 1$ số giống nhau ($i = 2, \dots, p$).

Khi đó:
$$\begin{cases} |A_i| + |A_{i+1}| = 2\dbinom{2p}{p - i}, & i = 2, \dots, p - 1 \\ p|A_1| + |A_2| = 2\dbinom{2p}{p - 1}, & i = 1. \end{cases} \tag{1}$$

Thật vậy, xét các bộ (không thứ tự) $(b_1, \dots, b_{p-i})$ với $b_u \ne b_v$ khi $u \ne v$. Đặt $S = b_1 + \dots + b_{p-i}$. Khi đó tồn tại duy nhất $0 \le r < p$ sao cho $S + ir \equiv 0 \pmod{p}$. Do vậy, nếu thêm vào bộ $(b_1, \dots, b_{p-i})$ $i$ số $r$ hoặc $i$ số $p + r$ (nếu $r = 0$ thì là $p$ hoặc $2p$) thì ta sẽ được một bộ gồm $p$ số mà: (i) mỗi số đều thuộc $\{1, 2, \dots, 2p\}$; (ii) tổng của $p$ số chia hết cho $p$; (iii) có đúng một số xuất hiện $i$ lần hoặc $i + 1$ lần, phụ thuộc vào việc tồn tại hay không tồn tại $j \in \{1, \dots, p - i\}$ để $b_j = r$ hay $b_j = p + r$, các số khác chỉ xuất hiện đúng một lần.

Sau phép toán $f$ như vậy thì các bộ đều sẽ thuộc $A_i \cup A_{i+1}$. Tính số lặp của các bộ sau phép toán $f$:
1) Với $i = 1$ thì mỗi bộ thuộc $A_1$ được lặp $p$ lần, các bộ thuộc $A_2$ chỉ lặp $1$ lần.
2) Với $i \in \{2, \dots, p - 1\}$ thì các bộ đều lặp đúng một lần.

Vì vậy số bộ sinh ra nhờ $f$ không vượt quá tổng số phần tử của nó nhân với số lặp:
$$\begin{cases} 2\dbinom{2p}{p - 1} \le p|A_1| + |A_2|, & i = 1 \\ 2\dbinom{2p}{p - i} \le |A_i| + |A_{i+1}|, & i = 2, \dots, p - 1. \end{cases} \tag{*}$$

Hơn nữa, các phần tử của $\overline{A}_i$ và $\overline{\overline{A}}_{i+1}$ đều gồm $p - i$ số đôi một khác nhau nên mỗi bộ số xuất hiện trong $\overline{A}_i$ và trong $\overline{\overline{A}}_{i+1}$ không quá $2$ lần. Vậy $|\overline{A}_i| + |\overline{\overline{A}}_{i+1}| \le 2\dbinom{2p}{p - i}$. Vì $|\overline{A}_1| = p|A_1|$, $|\overline{A}_i| = |A_i|$ ($i = 2, \dots, p$) và $|\overline{\overline{A}}_{i+1}| = |A_{i+1}|$ ($i = 1, \dots, p - 1$), nên:
$$\begin{cases} 2\dbinom{2p}{p - i} \ge |A_i| + |A_{i+1}|, & i = 2, \dots, p - 1 \\ 2\dbinom{2p}{p - 1} \ge p|A_1| + |A_2|, & i = 1. \end{cases} \tag{**}$$

$(*)$ và $(**)$ cho ta $(1)$. Vậy:
$$(p|A_1| + |A_2|) - (|A_2| + |A_3|) + \dots + (-1)^{p}(|A_{p-1}| + |A_p|) = \sum_{i=1}^{p-1} (-1)^{i+1} 2\binom{2p}{p - i}.$$

Do $p$ lẻ nên:
$$p|A_1| - |A_p| = \sum_{i=1}^{p-1} (-1)^{i+1} 2\binom{2p}{p - i}.$$
Do $|A_p| = 2p$ nên số tập con cần tính bằng:
$$|A_1| = \frac{1}{p}\left(2p + \sum_{i=1}^{p-1} (-1)^{i+1} 2\binom{2p}{p - i}\right).$$

Để ý rằng:
$$2\sum_{i=1}^{p-1} (-1)^{i+1} \binom{2p}{p - i} = \binom{2p}{p} - 2.$$
Do đó số tập con cần tính bằng:
$$|A_1| = \frac{1}{p}\left(2p + \binom{2p}{p} - 2\right) = 2 + \frac{\dbinom{2p}{p} - 2}{p}.$$

**Nhận xét.** Chỉ có hai bạn Ngô Đắc Tuấn và Đào Hải Long giải được bài 6.

*Nguyễn Văn Mậu*
