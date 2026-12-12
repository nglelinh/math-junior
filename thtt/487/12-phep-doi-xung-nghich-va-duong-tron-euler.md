---
layout: thtt_article
title: "Phép đối xứng nghịch và đường tròn Euler"
slug: 12-phep-doi-xung-nghich-va-duong-tron-euler
section: "Bạn đọc tìm tòi"
author: "Lê Quang Chiều (Hà Nội)"
issue: 487
month: "01"
year: 2018
magazine_pages: "36–42"
pages: [38, 39, 40, 41, 42, 43, 44]
lang: vi
permalink: /thtt/487/12-phep-doi-xung-nghich-va-duong-tron-euler/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/487/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

## §1. Định lý Lebossé – Hémery

### 1. Bổ đề
*$M$ là một điểm thuộc miền trong của góc $\widehat{xAy}$. $Q$ và $R$ là những điểm đối xứng của $M$ qua $Ax$ và $Ay$ thì đường trung trực của $QR$ đối xứng với $AM$ qua đường phân giác của góc $\widehat{xAy}$.*

**Chứng minh.** Đặt $\widehat{MAy} = \alpha$ ta có $\widehat{RAQ} = 2\widehat{xAy}$,

$$\widehat{MAQ} = 2\widehat{xAy} - 2\alpha = 2(\widehat{xAy} - \alpha).$$

Kẻ đường phân giác $Az$ của $\widehat{xAy}$, đường trung trực $AH$ của $QR$ ta được $\widehat{HAR} = \widehat{HAQ} = \widehat{xAy}$,

$$\widehat{xAH} = \widehat{HAQ} - \widehat{xAQ} = \widehat{xAy} - \frac{1}{2}\widehat{MAQ} = \widehat{xAy} - (\widehat{xAy} - \alpha) = \alpha = \widehat{yAM} \Rightarrow Az \text{ cũng là phân giác của } \widehat{MAH}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/487/figures/hinh-15-euler-h1.svg' | relative_url }}" alt="Hình 1 — Bổ đề đường trung trực QR đối xứng với AM qua phân giác góc xAy">
  <figcaption>Hình 1</figcaption>
</figure>

### 2. Định lý Lebossé – Hémery
*Cho một điểm $M$ bất kì thuộc miền trong của tam giác $ABC$; $P$, $Q$ và $R$ lần lượt là những điểm đối xứng của $M$ qua $BC$, $CA$ và $AB$ thì các đường thẳng đối xứng với $AM$ và $BM$ qua các đường phân giác trong của góc $A$ và $B$ giao nhau tại $M'$ và $CM'$ đối xứng với $CM$ qua đường phân giác trong của góc $C$.*

**Chứng minh (h.2).** Theo Bổ đề, đường thẳng đối xứng với $AM$ qua phân giác $AI$ là đường trung trực $\Delta_a$ của $QR$. Tương tự, đường thẳng đối xứng với $BM$ qua đường phân giác $BI$ là đường trung trực $\Delta_b$ của $PR$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/487/figures/hinh-16-euler-h2.svg' | relative_url }}" alt="Hình 2 — Định lý Lebossé – Hémery và hai điểm đẳng giác M, M'">
  <figcaption>Hình 2</figcaption>
</figure>

$\Delta_a$ cắt $\Delta_b$ tại $M'$ nên $M'$ là tâm đường tròn ngoại tiếp $\triangle PQR$. Do đó $M'$ thuộc đường trung trực $\Delta_c$ của $PQ$, mà $P$ và $Q$ là những điểm đối xứng của $M$ qua $CB$ và $CA$ tương ứng nên theo bổ đề, $CM$ đối xứng với đường trung trực $CM'$ của $PQ$ qua phân giác $CI$. Ta gọi $M$ và $M'$ là **hai điểm đối xứng nghịch (đẳng giác)** trong $\triangle ABC$. Ta có:

$$\begin{cases} (AB, AM) = -(AC, AM') \\ (BA, BM) = -(BC, BM') \end{cases} \Rightarrow (CA, CM) = -(CB, CM') \qquad (1)$$

## §2. Các tính chất của hai điểm $M$ và $M'$

### 1. Đường tròn 6 điểm Euler
*Gọi $D, E$ và $F$; $D', E'$ và $F'$ là các hình chiếu của $M$ và $M'$ lần lượt trên các cạnh $BC$, $CA$ và $AB$ của tam giác $ABC$; $\omega$ là trung điểm của $MM'$ thì*

$$\omega D = \omega E = \omega F = \omega D' = \omega E' = \omega F'.$$

**Chứng minh.** Ta có $\omega M = \omega M'$, $DM = DP$, $EM = EQ$, $FM = FR$ nên

$$\omega D = \frac{1}{2}M'P;\quad \omega E = \frac{1}{2}M'Q;\quad \omega F = \frac{1}{2}M'R.$$

Mà $M'$ là tâm đường tròn ngoại tiếp $\triangle PQR$, suy ra

$$M'P = M'Q = M'R = 2\rho \Rightarrow \omega D = \omega E = \omega F = \rho.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/487/figures/hinh-17-euler-h3.svg' | relative_url }}" alt="Hình 3 — Đường tròn 6 điểm Euler tâm ω đi qua D, D', E, E', F, F'">
  <figcaption>Hình 3</figcaption>
</figure>

Lại có $MM'D'D$, $MM'E'E$ và $MM'F'F$ là những hình thang vuông có chung cạnh bên $MM'$ nên $\omega$ thuộc trung trực của các đoạn $DD'$, $EE'$ và $FF'$:

$$\omega D = \omega D' = \omega E' = \omega E = \omega F' = \omega F = \rho.$$

Do đó $6$ điểm $D, D', E, E', F$ và $F'$ đều thuộc đường tròn tâm $\omega$. Ta tạm gọi là **đường tròn 6 điểm Euler** (viết tắt là ĐT6Đ (Euler) để phân biệt với đường tròn 9 điểm Euler mà ta đã biết) tại điểm $M$ thuộc miền trong của tam giác $ABC$. Điểm $M$ là tâm tạo, $\omega$ là tâm, $\rho$ là bán kính của đường tròn 6 điểm Euler, được kí hiệu là $(M, \omega, \rho)$.

### 2. Tính đối xứng giữa $M$ và $M'$
*Gọi $P', Q'$ và $R'$ là các điểm đối xứng của $M'$ lần lượt qua $BC$, $CA$ và $AB$ thì $M$ là tâm của đường tròn ngoại tiếp tam giác $P'Q'R'$.*

**Chứng minh.** Ta có $\omega D'$, $\omega E'$ và $\omega F'$ là các đường trung bình của các tam giác $MM'P'$, $MM'Q'$ và $MM'R'$ nên $MP' = MQ' = MR' = 2\rho$.

### 3. Cách dựng đường tròn 6 điểm Euler
Cách dựng ĐT6Đ (Euler) khác cách dựng đường tròn thông thường bởi vì ta chỉ mới biết tam giác $ABC$ và điểm $M$ thuộc miền trong của tam giác. Trước hết ta phải dựng $M'$ rồi tìm bán kính $\rho$.

#### a. Cách dựng điểm $M'$
- Dựng cung tròn tâm $A$ đi qua $M$ cho cắt các cạnh $AB$ và $AC$ tại $U$ và $V$. Lấy $L$ thuộc cung $\overparen{UV}$ sao cho $\overparen{VL} = -\overparen{UM}$ (h.4).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/487/figures/hinh-18-euler-h4.svg' | relative_url }}" alt="Hình 4 — Cách dựng điểm đẳng giác M' bằng cung tròn tâm A và tâm B">
  <figcaption>Hình 4</figcaption>
</figure>

- Dựng cung tròn tâm $B$ đi qua $M$ cho cắt các cạnh $AB$ và $BC$ tại $S$ và $T$. Lấy $N$ thuộc cung $\overparen{TS}$ sao cho $\overparen{TN} = -\overparen{SM}$. Nối $BN$ và $AL$ cho cắt nhau tại $M'$, ta có

$$\begin{cases} (AB, AM) = -(AC, AL) \\ (BA, BM) = -(BC, BN) \end{cases} \Rightarrow (CA, CM) = -(CB, CM').$$

Theo định lí Lebossé – Hémery, $M$ và $M'$ là hai điểm đẳng giác trong $\triangle ABC$.

#### b. Tìm bán kính $\rho$
Lấy trung điểm $\omega$ của $MM'$, theo cách dựng tại §2.1 ta có $\omega D = \rho$ là bán kính của ĐT6Đ (Euler) duy nhất đi qua $6$ điểm $D, D', E, E', F$ và $F'$ được gọi là **Đường tròn 6 điểm Euler chuẩn** tại điểm $M$ thuộc miền trong của tam giác $ABC$.

Tâm $\omega$ của ĐT6Đ (Euler) $(M, \omega, \rho)$ không thuộc bất kì đường phân giác nào của các góc $A$, $B$ và $C$. Bởi vì nếu $\omega$ thuộc một phân giác nào đó chẳng hạn $AI$ thì tam giác $AMM'$ có đường phân giác $AI$ cũng là trung tuyến $A\omega$. Điều này không thể xảy ra *(khi $AM \neq AM'$)*! Như vậy cho một tam giác $ABC$ ta dựng được vô số ĐT6Đ (Euler). Nhưng ngược lại không phải đường tròn nào cắt các cạnh của tam giác tại $6$ điểm cũng được gọi là ĐT6Đ (Euler). Ta hãy chứng minh bài toán sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/487/figures/hinh-23-euler-h5.svg' | relative_url }}" alt="Hình 5 — Đường tròn 6 điểm Euler chuẩn (M, ω, ρ) trong tam giác ABC">
  <figcaption>Hình 5</figcaption>
</figure>

### 4. Bài toán Olympic Toán học Hungarie năm 1914
*Một đường tròn tâm $E$ cắt các cạnh $BC$, $CA$ và $AB$ của tam giác $ABC$ tại các điểm $A_1, A_2, B_2, B_1, C_1$ và $C_2$. Chứng minh rằng nếu các đường thẳng vuông góc với các cạnh tam giác tại $A_1, B_1$ và $C_1$ đồng quy tại một điểm $M$ thì các đường vuông góc với các cạnh tại $A_2, B_2$ và $C_2$ cũng đồng quy tại một điểm $N$.* (Đề thi Olympic Toán học Hungarie năm 1914).

**Chứng minh.** Tâm $E$ của đường tròn thuộc đường trung trực của đoạn $A_1A_2$. Gọi $N$ là giao điểm của đường vuông góc với $BC$ tại $A_2$ và đường thẳng $ME$ kéo dài thì $E$ là trung điểm của đoạn $MN$ (h.6). Điều khẳng định tương tự cũng đúng với các đường thẳng vuông góc với các cạnh $CA$ và $AB$ tại $B_2$ và $C_2$ tương ứng. Ta được điều cần chứng minh.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/487/figures/hinh-19-euler-h6.svg' | relative_url }}" alt="Hình 6 — Minh họa bài toán Olympic Hungarie 1914 với hai điểm đồng quy M và N">
  <figcaption>Hình 6</figcaption>
</figure>

### 5. Tính bán kính $\rho$ của đường tròn 6 điểm Euler
$AM$ và $AM'$ lần lượt là các đường kính của các đường tròn ngoại tiếp các tứ giác $AEMF$ và $AE'M'F'$. Đặt $AM = d_a$, $AM' = d'_a$ ta có

$$EF = d_a \sin A;\quad E'F' = d'_a \sin A.$$

Đường tròn 6 điểm Euler bán kính $\rho$ ngoại tiếp cả hai tam giác $DEF$ và $D'E'F'$ nên

$$2\rho = \frac{EF}{\sin\widehat{EDF}} = \frac{E'F'}{\sin\widehat{E'D'F'}}.$$

Mà $MDBF$ và $MDCE$ là những tứ giác nội tiếp, nên

$$\widehat{MDF} = \widehat{MBF} = \beta \text{ (cùng chắn cung } \overparen{MF}\text{)};$$

$$\widehat{MDE} = \widehat{MCE} = \gamma \text{ (cùng chắn cung } \overparen{ME}\text{)}.$$

Do đó $\widehat{EDF} = \beta + \gamma$ (h.7). Lại có $M'D'BF'$ và $M'D'CE'$ cũng là những tứ giác nội tiếp nên

$$\widehat{M'D'F'} = \widehat{M'BF'} = \widehat{B} - \beta \text{ (cùng chắn } \overparen{M'F'}\text{)};$$

$$\widehat{M'D'E'} = \widehat{M'CE'} = \widehat{C} - \gamma \text{ (cùng chắn } \overparen{M'E'}\text{)}.$$

Do đó $\widehat{E'D'F'} = \widehat{B} + \widehat{C} - (\beta + \gamma)$

$$\Rightarrow 2\rho = \frac{d_a \sin A}{\sin(\beta + \gamma)} = \frac{d'_a \sin A}{\sin\big[(B+C) - (\beta+\gamma)\big]} \qquad (2)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/487/figures/hinh-20-euler-h7.svg' | relative_url }}" alt="Hình 7 — Tính bán kính ρ của đường tròn 6 điểm Euler qua hai tam giác DEF và D'E'F'">
  <figcaption>Hình 7</figcaption>
</figure>

## §3. Đường tròn 6 điểm Euler thứ cấp

### 1. Quỹ tích của $M$ và $M'$ khi $AM = AM'$
Khi $\sin(\beta + \gamma) = \sin\big[(B+C) - (\beta+\gamma)\big]$ thì $AM = AM'$ (h.8). Ta có:

a) $\beta + \gamma = B + C - (\beta + \gamma)$; $2(\beta + \gamma) = 180^\circ - A$

$$\Rightarrow \beta + \gamma = 90^\circ - \frac{A}{2}. \qquad (3)$$

b) $\beta + \gamma = 180^\circ - \big[(B+C) - (\beta+\gamma)\big]$; $0 = 180^\circ - (B+C)$ (loại).

Giả sử $M_a$ và $M'_a$ là hai điểm đẳng giác trong tam giác $ABC$ thỏa mãn điều kiện $(3)$. Qua $M_a$ và $M'_a$ dựng các đường thẳng $M_a D_a$ và $M'_a D'_a$; $M_a E_a$ và $M'_a E'_a$; $M_a F_a$ và $M'_a F'_a$ lần lượt vuông góc với các cạnh $BC$, $CA$ và $AB$ của $\triangle ABC$ ta được $\widehat{M_a D_a F_a} = \beta$ và $\widehat{M_a D_a E_a} = \gamma$; $\widehat{M'_a D'_a F'_a} = \beta'$ và $\widehat{M'_a D'_a E'_a} = \gamma'$ trong đó $\beta + \gamma = \beta' + \gamma' = 90^\circ - \dfrac{A}{2}$.

Ta hãy tìm quỹ đạo do $M_a$ và $M'_a$ vẽ ra khi $\beta$ và $\gamma$ biến thiên nhưng tổng của chúng không thay đổi.

Xét tam giác $BM_aC$ ta có:

$$\widehat{BM_aC} = 180^\circ - \left(\widehat{M_aBC} + \widehat{M_aCB}\right) = 180^\circ - (\widehat{B} - \beta) - (\widehat{C} - \gamma) = \widehat{A} + \beta + \gamma.$$

Xét tam giác $BM'_aC$ ta có:

$$\widehat{BM'_aC} = 180^\circ - \left(\widehat{M'_aBC} + \widehat{M'_aCB}\right) = 180^\circ - (\widehat{B} - \beta') - (\widehat{C} - \gamma') = \widehat{A} + \beta' + \gamma'$$

$$\Rightarrow \widehat{BM_aC} = \widehat{BM'_aC} = A + \left(90^\circ - \frac{A}{2}\right) = 90^\circ + \frac{A}{2}.$$

Lại có $\widehat{BIC} = 90^\circ + \dfrac{A}{2}$, với $I$ là tâm đường tròn nội tiếp $\triangle ABC$ nên $M_a$ và $M'_a$ thuộc cung tròn $\overparen{BIC}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/487/figures/hinh-24-euler-h8.svg' | relative_url }}" alt="Hình 8 — Quỹ tích cung tròn BIC của hai điểm đẳng giác Ma và M'a khi AMa = AM'a">
  <figcaption>Hình 8</figcaption>
</figure>

Đường phân giác trong $AI$ của $\widehat{BAC}$ cắt đường tròn tâm $O$ ngoại tiếp $\triangle ABC$ tại $O_a$ nên

$$\overparen{O_aB} = \overparen{O_aC} \Rightarrow \widehat{O_aBC} = \widehat{O_aAC} = \frac{A}{2} \quad \text{và} \quad \widehat{O_aBI} = \frac{A}{2} + \frac{B}{2}.$$

Mặt khác $\widehat{O_aIB} = \widehat{BAI} + \widehat{ABI} \Rightarrow O_aBI$ là tam giác cân; $O_aB = O_aC = O_aI$.

Nhận thấy $AO_a$ là trục đối xứng của cung tròn $\overparen{BIC}$ tâm $O_a$, nên $\overparen{IM_a} = \overparen{IM'_a}$ và $BI$ và $CI$ cũng là các phân giác của góc $\widehat{M_aBM'_a}$ và $\widehat{M_aCM'_a}$; do đó $M_a$ và $M'_a$ vẫn thỏa mãn điều kiện $(1)$. Như vậy sau khi "co giãn" $AM$ và $AM'$ để được $AM_a = AM'_a$ thì $M_a$ và $M'_a$ vẫn là hai điểm đẳng giác thuộc cung $\overparen{BIC}$.

Đảo lại, lấy hai điểm $N_a$ và $N'_a$ bất kì thuộc cung tròn $\overparen{BIC}$ sao cho $AN_a = AN'_a$ thì các góc ngoài của các tam giác $N_aBC$ và $N'_aBC$ tại các đỉnh $N_a$ và $N'_a$ là những góc nội tiếp có đỉnh thuộc cung tròn và cùng chắn cung nhỏ $BC$ này nên chúng bằng nhau:

$$\widehat{N_a} = \widehat{N'_a} = 90^\circ - \frac{A}{2} \quad \text{và} \quad \beta + \gamma = \beta' + \gamma' = 90^\circ - \frac{A}{2}.$$

Vậy quỹ tích của các tâm tạo $M_a$ và $M'_a$ luôn cách đều điểm $A$ là cung tròn $\overparen{BIC}$, được ký hiệu là $\mathscr{C}_1$ thuộc đường tròn $\mathscr{C}$ tâm $O_a$.

### 2. Đường tròn 6 điểm Euler thứ cấp
Các đường tròn 6 điểm Euler có các tâm tạo là $M_a$ và $M'_a$ thì tâm $\omega_a$ là trung điểm của đoạn $M_aM'_a$; $\omega_a$ thuộc đường phân giác $AO_a$ và $M_aM'_a \perp AO_a$. Kẻ $M_aF_a \perp AB$ ta được tứ giác $A\omega_a M_a F_a$ nội tiếp đường tròn đường kính $AM_a$. Nối $\omega_a F_a$, theo cách dựng tại mục §2.3 thì $\omega_a F_a = \rho$, là bán kính của đường tròn $(M_a, \omega_a, \rho)$.

Theo định lý hàm số sin ta có

$$\frac{\omega_a F_a}{\sin\widehat{\omega_a A F_a}} = AM_a \Rightarrow d_a \sin\frac{A}{2} = \rho.$$

Hoán vị vòng quanh các góc $A$, $B$ và $C$ ta được

$$\rho = d_a \sin\frac{A}{2} = d_b \sin\frac{B}{2} = d_c \sin\frac{C}{2}. \qquad (3')$$

Như vậy sau khi dựng được ĐT6Đ (Euler) chuẩn $(M, \omega, \rho)$ ta dựng được $3$ ĐT6Đ (Euler) cùng bán kính $\rho$. Ta gọi những đường tròn này là **Đường tròn 6 điểm Euler thứ cấp** thuộc tam giác $ABC$.

### 3. Cách dựng đường tròn 6 điểm Euler thứ cấp
Dựng đường tròn 6 điểm Euler thứ cấp khác hẳn cách dựng đường tròn thông thường kể cả đường tròn 6 điểm Euler chuẩn. Bởi vì ta chỉ mới biết bán kính mà chưa xác định được vị trí của tâm đường tròn. Ví dụ cho $\triangle ABC$ và điểm $M$ (h.5). Ta tiến hành các bước như sau:

#### 3.1) Xác định các tâm tạo $M_a, M_b$ và $M_c$
- Sau khi dựng được ĐT6Đ (Euler) chuẩn tại điểm $M$ thuộc miền trong của $\triangle ABC$ (h.5) ta đo được chiều dài bán kính $\rho$.
- Dựng đường tròn tâm $O$ ngoại tiếp $\triangle ABC$. Dựng các điểm chính giữa $O_a, O_b$ và $O_c$ của các cung $\overparen{BC}$, $\overparen{CA}$ và $\overparen{AB}$ của đường tròn tâm $O$.
- Nối $AO_a, BO_b$ và $CO_c$ cho chúng cắt nhau tại $I$, tâm đường tròn nội tiếp $\triangle ABC$.
- Dựng các cung tròn $\overparen{BIC}$, $\overparen{CIA}$ và $\overparen{AIB}$ lần lượt với các tâm $O_a, O_b$ và $O_c$.
- Dựng các cung tròn tâm $A, B, C$ cùng bán kính $\rho$ cho cắt một phân giác và một cạnh của góc đó để xác định được các cung $\hat{a}, \hat{b}, \hat{c}$ của đường tròn bán kính $\rho$ ứng với các góc ở tâm là $\dfrac{\widehat{A}}{2}$, $\dfrac{\widehat{B}}{2}$ và $\dfrac{\widehat{C}}{2}$ (h.9a).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/487/figures/hinh-25-euler-h9a.svg' | relative_url }}" alt="Hình 9a — Dựng các cung BIC, CIA, AIB và đường tròn 6 điểm Euler thứ cấp tại Ma">
  <figcaption>Hình 9a</figcaption>
</figure>

#### 3.2) Dựng thước chỉnh tâm
- Dựng cung một phần tư đường tròn $XY$ tâm $\Omega$ bán kính $\rho$ và tiếp tuyến $YY' \parallel \Omega X$.
- Dựng các cung dương thuộc cung tròn $\overparen{XY}$ sao cho $\overparen{XA'} = \dfrac{\widehat{A}}{2}$; $\overparen{XB'} = \dfrac{\widehat{B}}{2}$ và $\overparen{XC'} = \dfrac{\widehat{C}}{2}$. Nối $\Omega A', \Omega B'$ và $\Omega C'$ rồi kéo dài cho cắt $YY'$ lần lượt tại $A'', B''$ và $C''$ thì ta được $\widehat{\Omega A'' Y} = \dfrac{\widehat{A}}{2}$; $\widehat{\Omega B'' Y} = \dfrac{\widehat{B}}{2}$ và $\widehat{\Omega C'' Y} = \dfrac{\widehat{C}}{2}$. Do đó:

$$\Omega A'' = \frac{\rho}{\sin\dfrac{A}{2}} = d_a;\quad \Omega B'' = \frac{\rho}{\sin\dfrac{B}{2}} = d_b;\quad \Omega C'' = \frac{\rho}{\sin\dfrac{C}{2}} = d_c.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/487/figures/hinh-21-euler-h9b.svg' | relative_url }}" alt="Hình 9b — Thước chỉnh tâm xác định các bán kính da, db, dc">
  <figcaption>Hình 9b</figcaption>
</figure>

#### 3.3) Dựng các tâm tạo và các tâm các đường tròn 6 điểm Euler thứ cấp
- Dựng các cung tròn tâm $A, B$ và $C$ bán kính $d_a, d_b$ và $d_c$ cho chúng cắt các cung $\overparen{BIC}$, $\overparen{CIA}$ và $\overparen{AIB}$ lần lượt tại $M_a, M_b$ và $M_c$ (h.9a, 10 và 11).
- Dựng các điểm $M'_a, M'_b$ và $M'_c$ đối xứng với $M_a, M_b$ và $M_c$ lần lượt qua các đường phân giác trong của các góc $\widehat{A}, \widehat{B}$ và $\widehat{C}$ của $\triangle ABC$.
- Các giao điểm $\omega_a, \omega_b$ và $\omega_c$ của các đoạn $M_a M'_a, M_b M'_b$ và $M_c M'_c$ và lần lượt các đường phân giác $AI_a, BI_b$ và $CI_c$ là các tâm của các ĐT6Đ (Euler) thứ cấp cần tìm.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/487/figures/hinh-26-euler-h10.svg' | relative_url }}" alt="Hình 10 — Đường tròn 6 điểm Euler thứ cấp tại Mb, M'b tâm ωb">
  <figcaption>Hình 10</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/487/figures/hinh-27-euler-h11.svg' | relative_url }}" alt="Hình 11 — Đường tròn 6 điểm Euler thứ cấp tại Mc, M'c tâm ωc">
  <figcaption>Hình 11</figcaption>
</figure>

### Ghi chú
1. Cho tam giác $ABC$ và điểm $M$ thuộc miền trong của tam giác bao giờ ta cũng dựng được điểm $M'$ độc nhất đẳng giác với $M$ nên ĐT6Đ (Euler) chuẩn dựng được cũng duy nhất.
2. Các đường tròn 6 điểm Euler thứ cấp và ĐT6Đ (Euler) chuẩn vừa dựng được tại phần 1 có cùng bán kính $\rho$ nhưng còn phụ thuộc vào hình dạng của tam giác $ABC$ nên số đường tròn thứ cấp dựng được không vượt quá con số $3$.
3. Thước chỉnh tâm đòi hỏi chính xác cho từng tam giác $ABC$ nên nó mà "sai một li" thì phép dựng hình sẽ "sai đi một dặm"! Thường thì $\Omega C''$ là đoạn dài nhất nên xác định giao điểm $C''$ rất khó chính xác do góc cắt giữa $\Omega C''$ và $YY'$ khá nhỏ, dẫn đến không tìm được trúng tâm $\omega_c$. Lúc này ta xê dịch $M_c$ một chút cho đến khi dựng được hình như ý muốn.
4. $\overparen{XA'} = \dfrac{\widehat{A}}{2}$: xin được hiểu là các số đo của cung và góc ở tâm tương ứng.

## §4. Dựng đường tròn 9 điểm Euler và 3 ĐT6Đ (Euler) thứ cấp

Cho tam giác $ABC$, $R = 10$.

- Đường tròn 9 điểm Euler: $(H, \omega, \rho = 5)$.
- Và ba đường tròn 6 điểm Euler: $(M_a, \omega_a, \rho = 5)$; $(M_b, \omega_b, \rho = 5)$ và $(M_c, \omega_c, \rho = 5)$.

Xin được dành cho độc giả.

## §5. Lời tự thuật

Tiếp nối ý tưởng về các điểm đảo nghịch trong tam giác (*points inverses*) do các Giáo sư C. Lebossé và C. Hémery phát hiện tại đề toán số 117, Sách giáo khoa *HÌNH HỌC PHẲNG* dùng cho các lớp đệ nhị trung học chuyên và phổ thông nước Pháp năm 1947, chúng tôi nghiên cứu đường tròn 6 điểm và nhận thấy đường tròn 9 điểm Euler chỉ là một trường hợp riêng.

Với lòng ngưỡng mộ sâu sắc các bậc tiền bối, chúng tôi đề nghị xin được gọi tên là **"Đường tròn 6 điểm Euler"** để phân biệt với **"Đường tròn 9 điểm Euler."**

Quan sát thấy đường tròn 6 điểm Euler (xin được viết tắt là ĐT6Đ (Euler)) ngoại tiếp cả hai tam giác $DEF$ và $D'E'F'$ ta tính được bán kính $\rho$ của nó:

$$2\rho = \frac{d_a \sin A}{\sin(\beta + \gamma)} = \frac{d'_a \sin A}{\sin\big[(B+C) - (\beta+\gamma)\big]}.$$

Nhận thấy $\rho$ phụ thuộc $4$ tham số $d_a, d'_a, \beta$ và $\gamma$ chúng tôi nảy ra ý nghĩ cho $AM = AM'$, thử xem có thể giảm bớt được số tham số chăng? Bất ngờ tìm được cung $\overparen{BIC}$ rất quen mà cũng thật là lạ!

Cung tròn này có ý nghĩa gì đây? Nó là một ĐT6Đ (Euler) ư? Thú thực ban đầu chúng tôi rất lúng túng. Trong lúc chưa đặt được tên, nhưng chúng tôi nhờ nó mà đã dựng được ba đường tròn 6 điểm Euler cùng bán kính!

Chúng tôi cứ "vờ" đi mà tiến! Mãi đến lúc nhìn lại thấy $AM = AM'$ thì mới nhận ra đây là cung tròn quỹ tích. Bởi nó không phải ĐT6Đ (Euler). Khi $M_a \equiv I$ thì $\rho = r$, khi $M_a$ tiến dần tới $B$ thì $\rho$ tăng dần nhưng $\rho \le c \cdot \sin\dfrac{A}{2} < O_a B$ bán kính của cung tròn $BIC$ tâm $O_a$.

Từ đó khẳng định $\overparen{BIC}$ là quỹ tích của các điểm đẳng giác $M_a$ và $M'_a$ khi chúng thay đổi nhưng luôn cách đều $A$.

Trong khi làm bài nhiều lúc gặp khó khăn tưởng chừng phải dừng bước. Nhưng với lòng tin và nhiệt huyết chúng tôi đã được đền đáp bằng biết bao điều thú vị, xin kể ra để chia vui cùng bạn đọc:

- **Thứ nhất** là Đường tròn 9 điểm chỉ là một trường hợp riêng nhưng chúng giống nhau ở chỗ trong tập hợp này có vô số "anh em sinh tư" tức là với mỗi đường tròn $\left(H, \omega_H, \dfrac{R}{2}\right)$ và $(M, \omega, \rho)$ ta còn dựng được thêm ba ĐT6Đ (Euler) thứ cấp khác nhau nhưng cùng bán kính với chúng. Chúng lại khác nhau ở chỗ ĐT9Đ (Euler) tiếp xúc với đường tròn nội tiếp và mỗi đường tròn bàng tiếp thuộc tam giác $ABC$ còn ĐT6Đ (Euler) thì không! (hoặc nói chính xác là chúng ta chưa biết đến).
- **Thứ hai** là chúng ta phát hiện ra ĐT6Đ (Euler) thứ cấp. Gọi là thứ cấp bởi vì tâm tạo của chúng chỉ thuộc một trong ba cung tròn như $\overparen{BIC}$ nhưng cùng bán kính $\rho$ với ĐT6Đ (Euler) chuẩn.
- **Thứ ba** là phép nghịch đảo có thước tạo hình Peaucelier. Trong công nghiệp có máy chỉnh tâm (*Centreur*) còn trong phép đối xứng nghịch ta có thước, giúp xác định và điều chỉnh thật chính xác tâm của ĐT6Đ (Euler) thứ cấp, chắc là "MADE IN VIET NAM"!

Mải vui kể lể dài dòng, cuối cùng phải công bằng mà nói rằng: *"Những lời động viên, khích lệ ân cần và những ý kiến phản biện xuất sắc đầy trách nhiệm của Ban biên tập Tòa soạn Tạp chí TH&TT có ý nghĩa quyết định trước thành công của bài viết này."*

Cho dù rất cố gắng về mọi mặt nhưng chắc chắn thiếu sót không thể tránh hết được, tác giả rất mong được bạn đọc chỉ giáo.

*Xin chân thành cảm ơn!*
