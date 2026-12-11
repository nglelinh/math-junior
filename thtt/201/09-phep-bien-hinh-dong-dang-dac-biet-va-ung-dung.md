---
layout: thtt_article
title: "Phép biến hình đồng dạng đặc biệt và ứng dụng vào việc giải toán hình học"
slug: "09-phep-bien-hinh-dong-dang-dac-biet-va-ung-dung"
section: "Tìm hiểu sâu thêm Toán học phổ thông"
author: "Ngô Thế Phiệt"
issue: 201
month: "3"
year: 1994
magazine_pages: "13–14"
pages: "13–14"
lang: vi
permalink: /thtt/201/09-phep-bien-hinh-dong-dang-dac-biet-va-ung-dung/
---

Cho hai cặp điểm $A, A'$ và $B, B'$ với $A'B' = kAB$, trong đó $k > 0$ là một số thực dương. Có hai phép đồng dạng biến $A$ thành $A'$ và $B$ thành $B'$. Một phép giữ nguyên hướng của mặt phẳng gọi là *phép đồng dạng thuận*. Một phép đổi hướng của mặt phẳng gọi là *phép đồng dạng nghịch*. Sau đây là một phép đồng dạng thuận đặc biệt có tâm, đó là tích của một phép vị tự có tỉ số $k > 0$ và một phép quay cùng tâm với phép vị tự có góc quay $0^\circ \le \alpha \ne 180^\circ < 360^\circ$.

Gọi $H(O, k)$ là phép vị tự tâm $O$ tỉ số $k > 0$ và $R(O, \alpha)$ là phép quay tâm $O$ góc quay $\alpha$ với $0^\circ \le \alpha < 360^\circ$ thì:
$$\varphi(O, k, \alpha) = H(O, k) \cdot R(O, \alpha) = R(O, \alpha) \cdot H(O, k)$$
gọi là *phép đồng dạng tâm $O$ tỉ số $k$ góc quay $\alpha$*.

Vậy $\varphi(O, k, \alpha) : M \to M'$ sao cho:
$$\begin{cases} OM' = kOM \\ \left(\overrightarrow{OM}, \overrightarrow{OM'}\right) = \alpha \end{cases}$$

---

### Bài toán 1

Cho tứ giác $ABCD$ nội tiếp trong đường tròn tâm $O$; quay tứ giác quanh $O$ một góc $\alpha$ với $0^\circ \le \alpha < 360^\circ$ thành tứ giác $A_1B_1C_1D_1$. Chứng minh rằng giao điểm của các cặp đường thẳng $AB$ và $A_1B_1$; $BC$ và $B_1C_1$; $CD$ và $C_1D_1$; $DA$ và $D_1A_1$ là 4 đỉnh của một hình bình hành.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/201/figures/fig-09-dong-dang-bt1.svg' | relative_url }}" alt="Hình vẽ Bài toán 1">
  <figcaption>Hình vẽ Bài toán 1</figcaption>
</figure>

**Giải:** Gọi $E, F, G, H$ lần lượt là trung điểm các cạnh $AB, BC, CD, DA$. Gọi $M, N, P, Q$ lần lượt là giao điểm của $AB$ và $A_1B_1$, $BC$ và $B_1C_1$, $CD$ và $C_1D_1$, $DA$ và $D_1A_1$. Gọi $S$ là trung điểm $A_1B_1$. Ta có:
$$\begin{cases} \widehat{EOM} = \dfrac{\alpha}{2} \\[6pt] OM = \dfrac{OE}{\cos\frac{\alpha}{2}} \end{cases}$$

Vậy phép đồng dạng $\varphi\left(O, \dfrac{1}{\cos\frac{\alpha}{2}}, \dfrac{\alpha}{2}\right)$ biến $E \to M$. Tương tự: $F \to N$, $G \to P$, $H \to Q$.

Vậy $MNPQ \sim EFGH$. Mà $EFGH$ là hình bình hành. Suy ra $MNPQ$ là hình bình hành.

---

### Bài toán 2

Cho $\triangle ABC$ bất kì. Vẽ phía ngoài tam giác đó các tam giác $BCM$ và $ACN$ sao cho:
$$\begin{cases} \widehat{BMC} = \widehat{ANC} = 90^\circ \\[4pt] \dfrac{CM}{BM} = \dfrac{1}{3} \text{ và } \dfrac{CN}{AN} = \dfrac{1}{2} \end{cases}$$
Trên cạnh $AB$ lấy điểm $K$ sao cho $\dfrac{AK}{BK} = \dfrac{2}{3}$. Tính $\widehat{KMN}$ *(ý là $\widehat{MKN}$)* và tỉ số $\dfrac{KM}{KN}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/201/figures/fig-10-dong-dang-bt2.svg' | relative_url }}" alt="Hình vẽ Bài toán 2">
  <figcaption>Hình vẽ Bài toán 2</figcaption>
</figure>

**Giải:** Từ $K$ dựng về phía ngoài tam giác $KH \perp AB$ và $KH = \dfrac{1}{5}AB$. Ta có:
$$\tan\widehat{HBK} = \frac{1}{3} \quad \text{và} \quad \tan\widehat{HAK} = \frac{1}{2}$$
Suy ra:
$$\widehat{HBK} = \widehat{CBM} = \alpha_1 \text{ với } \tan\alpha_1 = \frac{1}{3}; \qquad \widehat{HAK} = \widehat{CAN} = \alpha_2 \text{ với } \tan\alpha_2 = \frac{1}{2}.$$

Ta có $\dfrac{BH}{BK} = \dfrac{BC}{BM} = \dfrac{1}{\cos\alpha_1}$ và $\left(\overrightarrow{BK}, \overrightarrow{BH}\right) = \left(\overrightarrow{BM}, \overrightarrow{BC}\right) = \alpha_1$. Suy ra phép đồng dạng $\varphi\left(B, \dfrac{1}{\cos\alpha_1}, \alpha_1\right)$ biến $K \to H$ và $M \to C$. Vậy:
$$\begin{cases} \dfrac{HC}{KM} = \dfrac{1}{\cos\alpha_1} \\[6pt] (\overrightarrow{KM}, \overrightarrow{HC}) = \alpha_1 \end{cases}$$

Tương tự, $\varphi(A, \cos\alpha_2, \alpha_2)$ biến $H \to K$ và $C \to N$. Suy ra:
$$\begin{cases} \dfrac{KN}{HC} = \cos\alpha_2 \\ (\overrightarrow{HC}, \overrightarrow{KN}) = \alpha_2 \end{cases}$$

Vậy:
$$\begin{cases} (\overrightarrow{KM}, \overrightarrow{KN}) = (\overrightarrow{KM}, \overrightarrow{HC}) + (\overrightarrow{HC}, \overrightarrow{KN}) = \alpha_1 + \alpha_2 \\[6pt] \dfrac{KM}{KN} = \dfrac{KM}{HC} \cdot \dfrac{HC}{KN} = \dfrac{\cos\alpha_1}{\cos\alpha_2} \end{cases}$$

Do đó:
$$\tan\widehat{MKN} = \tan(\alpha_1 + \alpha_2) = \frac{\tan\alpha_1 + \tan\alpha_2}{1 - \tan\alpha_1 \tan\alpha_2} = \frac{\frac{1}{3} + \frac{1}{2}}{1 - \frac{1}{6}} = 1 \implies \widehat{MKN} = 45^\circ.$$

Ta lại có $\cos^2\alpha_1 = \dfrac{1}{\tan^2\alpha_1 + 1}$ và $\cos^2\alpha_2 = \dfrac{1}{\tan^2\alpha_2 + 1}$, suy ra:
$$\left(\frac{KM}{KN}\right)^2 = \frac{\tan^2\alpha_2 + 1}{\tan^2\alpha_1 + 1} = \frac{9}{8} \implies \frac{KM}{KN} = \sqrt{\frac{9}{8}} = \frac{3\sqrt{2}}{4}.$$

---

### Bài toán 3

Trên các cạnh của $\triangle ABC$ bất kì dựng về phía ngoài của tam giác đã cho các tam giác $ABM$, $BCN$ và $CAP$ sao cho:
$$\widehat{CAP} = \widehat{CBN} = 45^\circ, \qquad \widehat{ACP} = \widehat{BCN} = 30^\circ, \qquad \widehat{ABM} = \widehat{BAM} = 15^\circ.$$
Chứng minh $\triangle PMN$ vuông cân tại $M$.
*(Đề thi Toán quốc tế lần thứ 17 năm 1975)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/201/figures/fig-11-dong-dang-bt3-a.svg' | relative_url }}" alt="Hình vẽ Bài toán 3 — Dựng tam giác trên các cạnh ABC">
  <figcaption>Hình vẽ Bài toán 3 (IMO 1975)</figcaption>
</figure>

**Giải:** Xét phép biến hình
$$F = \varphi\left(N, \frac{1}{k}, 105^\circ\right) \cdot \varphi(P, k, 105^\circ) \cdot R(M, 150^\circ)$$
với $k = \dfrac{\sin 45^\circ}{\sin 30^\circ} = \sqrt{2}$. Vì $\dfrac{PC}{PA} = \dfrac{\sin 45^\circ}{\sin 30^\circ} = k$ và $\dfrac{NB}{NC} = \dfrac{\sin 30^\circ}{\sin 45^\circ} = \dfrac{1}{k}$, suy ra:
$$B \xrightarrow{R(M, 150^\circ)} A \xrightarrow{\varphi(P, k, 105^\circ)} C \xrightarrow{\varphi(N, \frac{1}{k}, 105^\circ)} B.$$
Vậy $F(B) = B$. $F$ là một phép đồng dạng thuận có tỉ số $k \cdot \dfrac{1}{k} = 1$, góc quay $150^\circ + 105^\circ + 105^\circ = 360^\circ$ và giữ nguyên $B$. Vậy $F$ là phép đồng nhất. Suy ra $F(M) = M$.

Vậy:
$$M \xrightarrow{R(M, 150^\circ)} M \xrightarrow{\varphi(P, k, 105^\circ)} M' \xrightarrow{\varphi(N, \frac{1}{k}, 105^\circ)} M.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/201/figures/fig-12-dong-dang-bt3-b.svg' | relative_url }}" alt="Hình vẽ tam giác PMM' và NMM' đối xứng qua MM'">
  <figcaption>Hai tam giác $\triangle PMM'$ và $\triangle NMM'$ đối xứng qua $MM'$</figcaption>
</figure>

Suy ra $\triangle PMM' \sim \triangle PAC$ và $\triangle NMM' \sim \triangle NBC$. Đã biết $\triangle PAC \sim \triangle NBC$, từ đó $\triangle PMM' \sim \triangle NMM'$. Hai tam giác này có $MM'$ chung và có hướng ngược nên bằng nhau (đối xứng qua trục $MM'$). Vậy:
$$\widehat{PMM'} = \widehat{NMM'} = \widehat{PAC} = 45^\circ \implies \widehat{PMN} = 90^\circ, \qquad MP = MN.$$
Vậy $\triangle PMN$ vuông cân tại $M$.

---

### Các bài tập tương tự

1. Cho $\triangle ABC$ bất kì. Dựng trên các cạnh của tam giác và phía ngoài của tam giác các tam giác đều $ABM, BCN, ACK$. Gọi $P, Q$ lần lượt là tâm của các tam giác $BCN$ và $ACK$. Chứng minh: a) $CM \perp PQ$; b) $CM = PQ\sqrt{3}$.
2. Cho tứ giác lồi $ABCD$. Trên các cạnh và phía ngoài của tứ giác ta dựng các tam giác đều $ABM, CDN, BCI$ và $ADJ$. Gọi $P, Q$ là tâm của các tam giác $BCI$ và $ADJ$, chứng minh $MN \perp PQ$ và $MN = PQ\sqrt{3}$.
3. Cho $\triangle ABC$ bất kì. Dựng về phía ngoài của tam giác đã cho các tam giác $EBA, FAC$ sao cho $\widehat{AEB} = \widehat{AFC} = 90^\circ$ và $\tan\widehat{EBA} = \tan\widehat{FAC} = 2$. Trên $BC$ lấy điểm $H$ sao cho $BH = \dfrac{1}{5}BC$. Tính $\widehat{EHF}$ và tỉ số $\dfrac{HE}{HF}$.
4. Cho hai đường thẳng $m, n$ cắt nhau tại $S$ tạo với nhau một góc $\varphi$. Qua $S$ dựng hai đường thẳng bất kì $a, b$. Cho $M \in m$; $N \in n$; hạ $MA_1 \perp a$ và $MB_1 \perp b$; $NA_1 \perp a$ và $NB_1 \perp b$ *(tức hình chiếu tương ứng lên $a, b$)*. Tìm góc tạo bởi $A_1B_1$ và $AB$?
5. Cho $\triangle ABC$ bất kì. Dựng trên các cạnh của tam giác và về phía ngoài các tam giác $ABM, BCN, ACP$ thỏa mãn các điều kiện sau đây:
   - a) $\triangle ACP \sim \triangle BCN$ và có hướng ngược nhau.
   - b) $\triangle ABM$ cân có đáy $AB$ (hoặc $M$ là trung điểm của $AB$).
   - c) Tổng các góc có hướng $\widehat{BMA}, \widehat{APC}$ và $\widehat{CNB}$ (hoặc $\widehat{AMB}, \widehat{BNC}$ và $\widehat{CPA}$) bằng $360^\circ$.
   
   Chứng minh $\widehat{PMN} = 2\widehat{PAC}$ và $PM = MN$.
