---
layout: thtt_article
title: "Phép chiếu vuông góc với việc xác định khoảng cách giữa hai đường thẳng"
slug: "05-phep-chieu-vuong-goc-khoang-cach-hai-duong-thang"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Thái Viết Thảo (Trường Phan Bội Châu, Nghệ An)"
issue: 222
month: "12"
year: 1995
magazine_pages: "11–12"
pages: "11–12"
lang: vi
permalink: /thtt/222/05-phep-chieu-vuong-goc-khoang-cach-hai-duong-thang/
---

Bài viết này giới thiệu cùng các bạn ứng dụng của phép chiếu vuông góc trong việc xác định khoảng cách giữa hai đường thẳng chéo nhau. Qua đó làm phong phú thêm cách giải loại toán này, đồng thời cho thấy một cách nhìn và sự vận dụng sáng tạo phần lí thuyết đã được học trong chương trình hình học.

Ta biết rằng phép chiếu vuông góc bảo tồn tỉ số các đoạn thẳng cùng phương và nếu $\overrightarrow{MA} = k\overrightarrow{MB}$ thì $\overrightarrow{M'A'} = k\overrightarrow{M'B'}$ với $M', A', B'$ tương ứng là ảnh của $M, A, B$ qua phép chiếu vuông góc.

Xét hai đường thẳng chéo nhau $AB$ và $CD$. Ta dựng một mặt phẳng $(P)$ vuông góc với $AB$ tại $O$ ($O \in AB$) *(xem hình 1)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/222/figures/fig-13-phep-chieu-h1.svg' | relative_url }}" alt="Hình 1 — Phép chiếu vuông góc hai đường thẳng chéo nhau lên mặt phẳng (P)">
  <figcaption>Hình 1</figcaption>
</figure>

Giả sử đoạn $MN$ là đoạn vuông góc chung của $AB, CD$; hình chiếu của $A, B, N$ trên $(P)$ là $A', B', N'$. Rõ ràng $MN = ON'$. Như vậy:
$$d(AB, CD) = d(O, A'B')$$
(ta kí hiệu $d(AB, CD)$ là khoảng cách giữa hai đường thẳng $AB$ và $CD$, $d(O, A'B')$ là khoảng cách giữa điểm $O$ và $A'B'$).

Trong từng bài toán, có thể chọn mặt phẳng $(P)$ qua $C$, hoặc $D$ hay một điểm đặc biệt nào đó trên đường thẳng $CD$. Cụ thể ta xét các bài toán sau:

---

### Bài toán 1

Hình tứ diện $ABCD$ có cạnh $CD$ vuông góc với mặt phẳng $(ABC)$, $M$ là trung điểm của $DB$, $N$ là trung điểm của $AB$, $K$ là điểm trên $CD$ sao cho $CK = \dfrac{1}{3}CD$. Chứng minh rằng khoảng cách giữa hai đường thẳng $BK$ và $CN$ bằng khoảng cách giữa hai đường thẳng $AM$ và $CN$ *(hình 2a)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/222/figures/fig-14-phep-chieu-h2a.svg' | relative_url }}" alt="Hình 2a — Tứ diện ABCD với CD vuông góc (ABC)">
  <figcaption>Hình 2a</figcaption>
</figure>

**Giải.** Ta chiếu tứ diện $ABCD$ lên mặt phẳng $(P)$ vuông góc với $CN$ tại $N$. Kí hiệu $A_1, B_1, D_1, M_1, K_1$ là hình chiếu của $A, B, D, M, K$ trên $(P)$; chú ý rằng hình chiếu của $CN$ và $N$ chính là $N$.

Theo giả thiết $CD \perp (ABC) \Rightarrow CD \perp CB,\; CD \perp CA$. Do đó $ND_1 \parallel CD$ và $ND_1 \perp A_1B_1$ tại $N$ *(xem hình 2b)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/222/figures/fig-15-phep-chieu-h2b.svg' | relative_url }}" alt="Hình 2b — Hình chiếu của tứ diện ABCD lên mặt phẳng (P)">
  <figcaption>Hình 2b</figcaption>
</figure>

Ta có $d(BK, CN) = d(N, B_1K_1)$ và $d(AM, CN) = d(N, A_1M_1)$. Suy ra cần chứng minh $d(N, B_1K_1) = d(N, A_1M_1)$.

Từ giả thiết $M$ là trung điểm $BD \Rightarrow M_1$ là trung điểm $B_1D_1$; cũng như thế $N$ là trung điểm $A_1B_1$. Mặt khác $CK = \dfrac{1}{3}CD \Rightarrow NK_1 = \dfrac{1}{3}ND_1$ ($K_1 \in ND_1$). Từ các đẳng thức trên dễ dàng suy ra $K_1$ là trọng tâm $\triangle A_1B_1D_1$. Mặt khác $\triangle A_1K_1B_1$ cân tại $K_1$ nên suy ra $d(N, B_1K_1) = d(N, A_1M_1)$ (đpcm).

---

### Bài toán 2

Cho tứ diện đều $ABCD$ cạnh $a$. Gọi $M$ là trung điểm cạnh $AB$, $N$ là trung điểm cạnh $CD$. Hãy tìm khoảng cách giữa hai đường thẳng $BN$ và $CM$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/222/figures/fig-16-phep-chieu-h3a.svg' | relative_url }}" alt="Hình 3a — Tứ diện đều ABCD cạnh a">
  <figcaption>Hình 3a</figcaption>
</figure>

**Giải.** Vì $ABCD$ là tứ diện đều nên từ giả thiết ta suy ra $BN \perp CD$. Ta chiếu tứ diện $ABCD$ lên mặt phẳng $(P)$ vuông góc với $BN$ tại $N$. Rõ ràng $CD \subset (P)$.

Gọi $H$ là chân đường cao kẻ từ $A$ tới mặt $(BCD)$. Khi đó qua phép chiếu vuông góc lên $(P)$:
$$A \xrightarrow{P} A_1, \quad B \xrightarrow{P} N, \quad C \xrightarrow{P} C, \quad D \xrightarrow{P} D, \quad H \xrightarrow{P} N.$$

Từ giả thiết suy ra $A_1C = A_1D$, $A_1N \perp CD$. Ta có $NA_1 = HA = a\sqrt{\dfrac{2}{3}}$ và $d(MC, NB) = d(N, CM_1)$. Chú ý rằng $MA = MB \Rightarrow M_1A_1 = M_1N$ ($M_1 \in A_1N$) *(xem hình 3b)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/222/figures/fig-17-phep-chieu-h3b.svg' | relative_url }}" alt="Hình 3b — Hình chiếu lên mặt phẳng (P) vuông góc BN tại N">
  <figcaption>Hình 3b</figcaption>
</figure>

Và $d(N, CM_1) = NH$. Trong tam giác vuông $CNM_1$ ta có:
$$\frac{1}{NH^2} = \frac{1}{NC^2} + \frac{1}{NM_1^2} = \frac{4}{a^2} + \frac{6}{a^2} = \frac{16}{a^2} \Rightarrow NH = \frac{a\sqrt{10}}{10}.$$

Vậy $d(MC, NB) = \dfrac{a\sqrt{10}}{10}$. *(Lưu ý: $\frac{4}{a^2} + \frac{6}{a^2} = \frac{10}{a^2}$, nên $NH = \frac{a\sqrt{10}}{10}$ — bản in gốc ghi nhầm mẫu $16/a^2$ ở bước trung gian nhưng kết quả cuối $\frac{a\sqrt{10}}{10}$ hoàn toàn chính xác.)*

---

### Bài toán 3 *(Đề 128, Bộ đề thi Tuyển sinh ĐHCĐ)*

Trong mặt phẳng $(P)$ cho hình vuông $ABCD$ cạnh $a$. Gọi $O$ là giao điểm của hai đường chéo. Trên đường thẳng $Ox$ vuông góc với mặt phẳng $(ABC)$ tại $O$ lấy một điểm $S$. Gọi $\alpha$ là góc do mặt bên hình chóp $S.ABCD$ tạo với đáy. Hãy xác định đường vuông góc chung của $SA$ và $CD$ và tính độ dài đường vuông góc chung đó.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/222/figures/fig-18-phep-chieu-h4.svg' | relative_url }}" alt="Hình 4 — Hình chóp đều S.ABCD và đoạn vuông góc chung EF của CD và SA">
  <figcaption>Hình 4</figcaption>
</figure>

**Giải.** Gọi $M, N$ là trung điểm của $AB$ và $CD$ *(xem hình 4)*, khi đó $O$ là trung điểm $MN$ và mặt phẳng $(SMN)$ vuông góc với $CD$ tại $N$. Hình chiếu của $SA$ trên mặt phẳng này là $SM$ (vì $AB \perp (SMN)$). Do đó:
$$d(CD, SA) = d(N, SM) = NK \quad (NK \perp SM).$$

Do đó $NK = NM \cdot \sin\alpha = a\sin\alpha$.

Để vẽ đường vuông góc chung của $CD$ và $SA$, từ $K$ kẻ $KE \parallel AB$ ($E \in SA$). Trong mặt phẳng $(DNKE)$, từ $E$ kẻ $EF \parallel NK$, cắt $DC$ tại $F$. Thì $EF$ là đường vuông góc chung của $CD$ và $SA$.

---

### Bài toán 4

Cho hình lập phương $ABCD.A_1B_1C_1D_1$ cạnh $a$; $M, N$ là trung điểm của $AB$ và $B_1C_1$. Tìm khoảng cách giữa hai đường thẳng $AN$ và $DM$ và vẽ đoạn vuông góc chung của chúng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/222/figures/fig-19-phep-chieu-h5.svg' | relative_url }}" alt="Hình 5 — Hình lập phương ABCD.A1B1C1D1 và đoạn vuông góc chung IL">
  <figcaption>Hình 5</figcaption>
</figure>

**Giải** *(xem hình 5)*. Gọi $K$ là trung điểm của $BC$. $AK$ cắt $DM$ tại $I$. Vì $ABCD$ là hình vuông nên $DM \perp AK$ tại $I$. Mặt khác $AA_1 \perp (ABCD) \Rightarrow AA_1 \perp DM$. Do đó $DM \perp (AKNA_1)$.

Hình chiếu của $AN$ lên mặt phẳng này là chính nó. Vì vậy:
$$d(DM, AN) = d(I, AN) = IL \quad (IL \perp AN).$$

$IL$ chính là đoạn vuông góc chung của $DM$ và $AN$. Ta tính $IL$:
$$IL = AI \cdot \sin\widehat{LAI} = AI \cdot \frac{NK}{AN} = \frac{a\sqrt{5}}{5} \cdot a \cdot \frac{2}{3a} = \frac{2a\sqrt{5}}{15}.$$

Vậy khoảng cách giữa $MD$ và $AN$ bằng $\dfrac{2a\sqrt{5}}{15}$.

---

### Bài toán 5

Lăng trụ tam giác đều $ABC.A_1B_1C_1$ có $9$ cạnh đều bằng $a$. Tính khoảng cách giữa hai đường thẳng $A_1B$ và $B_1C$, và chỉ ra đoạn vuông góc chung của chúng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/222/figures/fig-20-phep-chieu-h6.svg' | relative_url }}" alt="Hình 6 — Lăng trụ tam giác đều ABC.A1B1C1 và đoạn vuông góc chung EK">
  <figcaption>Hình 6</figcaption>
</figure>

**Giải** *(xem hình 6)*. Gọi giao điểm của $AB_1$ và $A_1B$ là $O$. Vì $ABB_1A_1$ là hình vuông nên $AB_1 \perp A_1B$. Ta xác định mặt phẳng $(P)$ chứa $AB_1$ và vuông góc với $A_1B$. Khi đó hình chiếu của $B_1$ lên $(P)$ là $B_1$. Để xác định hình chiếu của $C$ trên $(P)$, từ $O$ trong mặt $(CBA_1)$ ta kẻ $Ox \perp A_1B$, rồi từ $C$ kẻ tia $Cy \parallel A_1B$; chúng cắt nhau tại $C'$ thì $C'$ là hình chiếu của $C$ trên $(P)$.

Ta có $d(A_1B, B_1C) = d(O, B_1C')$, tức là bằng đường cao của $\triangle OB_1C'$ kẻ từ $O$. Tam giác này có $OB_1 = \dfrac{a\sqrt{2}}{2}$, $OC'$ là đường cao kẻ từ $C$ của $\triangle CBA_1$ (có $A_1B = A_1C = a\sqrt{2}$, $BC = a$), từ đó tính được:
$$OC' = \frac{a\sqrt{14}}{4}.$$

Còn cạnh $B_1C'$:
$$B_1C' = \sqrt{CB_1^2 - CC'^2} = \sqrt{CB_1^2 - (CO^2 - OC'^2)} = \sqrt{2a^2 - a^2 + \frac{14a^2}{16}} = \sqrt{\frac{15a^2}{8}} = \frac{a\sqrt{30}}{4}.$$

Từ đó tính được $d(O, B_1C') = \dfrac{a\sqrt{5}}{5}$.

Để chỉ ra đường vuông góc chung của $A_1B$ và $CB_1$, từ $O$ kẻ $OH \perp B_1C'$ ($H \in B_1C'$). Trong mặt phẳng $(B_1C'C)$, kẻ $HK \parallel CC'$, cắt $B_1C$ tại $K$. Trong mặt phẳng $(OHK)$, kẻ $KE \parallel HO$, cắt $A_1B$ tại $E$; khi đó $EK$ là đoạn vuông góc chung.

*Chú ý:* Trong bài này có thể vẽ $EK$ theo cách trình bày trên rồi tính độ dài của $EK$, đó là khoảng cách giữa hai đường thẳng $A_1B$ và $B_1C$. Tuy nhiên, thoạt đầu để nghĩ ra cách vẽ này cũng không phải là dễ dàng!

---

### Bài tập tự luyện

Bằng phương pháp trên, bạn đọc có thể giải được các bài tập cùng loại sau:

1. Cho hình chóp $S.ABC$, đáy $ABC$ là một tam giác vuông cân tại $C$ ($\widehat{C} = 90^\circ$, $CA = CB = 4$). Cạnh bên $SC$ vuông góc với đáy, $SC = 3$; $M$ và $N$ là trung điểm của $AB$ và $BC$. Hãy tìm khoảng cách giữa hai đường thẳng $CM$ và $SN$.
2. Cho hình vuông $ABCD$ cạnh $a$. Từ trung điểm $I$ của $AD$ dựng đường thẳng vuông góc với mặt phẳng $(ABCD)$ và trên đó lấy điểm $S$ để $\triangle SAD$ là tam giác đều.
   a) Dựng và tính độ dài đoạn vuông góc chung của hai đường thẳng $SD$ và $AB$.
   b) Gọi $M$ là trung điểm của $AB$, tính khoảng cách giữa hai đường thẳng $SA$ và $CM$.
3. Cho lăng trụ tam giác đều $ABC.A_1B_1C_1$ có $9$ cạnh bằng $a$. Gọi $M$ và $N$ là trung điểm của $AB$ và $BB_1$. Hãy xác định khoảng cách giữa hai đường thẳng $CM$ và $ON$ với $O$ là tâm của $\triangle A_1B_1C_1$.
