---
layout: thtt_article
title: "Một dấu hiệu về tứ giác ngoại tiếp"
slug: "02-mot-dau-hieu-ve-tu-giac-ngoai-tiep"
section: "Dành cho các bạn Trung học cơ sở"
author: "Nguyễn Khánh Nguyên (Hải Phòng)"
issue: 223
month: "01"
year: 1996
magazine_pages: "3, Bìa 4"
pages: "3, Bìa 4"
lang: vi
permalink: /thtt/223/02-mot-dau-hieu-ve-tu-giac-ngoai-tiep/
---

Chúng ta đã biết trong chương trình toán cấp 2 (cũ) có một dấu hiệu nhận biết tứ giác ngoại tiếp là: *"Tứ giác $ABCD$ ngoại tiếp đường tròn khi và chỉ khi $AB + CD = AD + BC$"*.

Việc chứng minh và vận dụng dấu hiệu này vào bài tập đối với chúng ta rất quen thuộc. Tuy nhiên có một số bài toán mà việc sử dụng dấu hiệu trên không đưa lại kết quả, chẳng hạn như bài toán sau:

### Bài toán 1

Cho $D$ là điểm trong của tam giác $ABC$. Nối $AD, BD, CD$ cắt các cạnh đối diện tương ứng tại $X, Y, Z$. Chứng minh rằng nếu hai trong ba tứ giác $DYAZ, DZBX, DXCY$ ngoại tiếp đường tròn thì tứ giác thứ ba cũng thế. *(Đề dự tuyển thi Toán Quốc tế năm 1986).*

Bài toán này đã được đưa lên báo THTT (bài 10/15) và kết quả là không học sinh nào giải được!!

Để giải được bài toán trên chúng ta phải biết dấu hiệu sau:

### I. Định lý 1

Cho tứ giác $ABCD$. Kéo dài các cặp cạnh đối $AB$ và $CD$ cắt nhau tại $K$, $BC$ và $AD$ cắt nhau tại $L$, hai đoạn $DK$ và $BL$ cắt nhau. Khi đó tứ giác $ABCD$ ngoại tiếp nếu và chỉ nếu thỏa mãn một trong 2 điều kiện sau:

a) $BK + BL = DK + DL \qquad (1)$

b) $CK + AL = AK + CD \qquad (2)$ *(như in trong bản gốc; theo hình vẽ và phần áp dụng tương đương $CK + AL = AK + CL$)*

**Chứng minh.** Ở đây ta chỉ chứng minh trường hợp a) còn trường hợp b) hoàn toàn tương tự.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/223/figures/fig-01-tu-giac-h1.svg' | relative_url }}" alt="Hình 1 — Tứ giác ABCD ngoại tiếp đường tròn (O) với K = AB ∩ CD và L = BC ∩ AD">
  <figcaption>Hình 1</figcaption>
</figure>

- Giả sử tứ giác $ABCD$ ngoại tiếp (h. 1), nếu ký hiệu như hình vẽ ta có:
$$BK + BL = (EK - BE) + (BF + FL) = (KG - BE) + (BF + HL) = KG + HD + DL = KG + GD + DL = DK + DL.$$

- Ngược lại, giả sử có $(1)$, ta sẽ chứng minh tứ giác $ABCD$ ngoại tiếp. Giả sử tứ giác $ABCD$ không ngoại tiếp. Vẽ đường tròn $(O)$ tiếp xúc với các cạnh của $\triangle KAD \Rightarrow (O)$ không tiếp xúc với $BC$ (h. 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/223/figures/fig-02-tu-giac-h2.svg' | relative_url }}" alt="Hình 2 — Chứng minh phản chứng định lý 1 bằng tiếp tuyến LB'">
  <figcaption>Hình 2</figcaption>
</figure>

Giả sử đường tròn $(O)$ cắt $BC$ (trường hợp $(O)$ không cắt $BC$ lý luận tương tự).

Từ $L$ vẽ tiếp tuyến với $(O)$ cắt $AK$ tại $B'$ ($B'$ nằm giữa $B$ và $K$). Ta có:
$$\begin{cases} BK + BL = DK + DL \\ B'K + B'L = DK + DL \quad \text{(theo chứng minh trên)} \end{cases}$$
$$\Rightarrow BK + BL = B'K + B'L \Rightarrow BK - B'K = B'L - BL \Rightarrow BB' = B'L - BL \quad \text{(vô lí!)}$$

Vậy $(O)$ phải tiếp xúc với $BC$. Định lý được chứng minh xong.

### Áp dụng Định lý 1 giải Bài toán 1

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/223/figures/fig-03-tu-giac-h3.svg' | relative_url }}" alt="Hình 3 — Tam giác ABC với điểm trong D và các đường cevian AX, BY, CZ">
  <figcaption>Hình 3</figcaption>
</figure>

Bây giờ ta sẽ áp dụng định lý 1 để giải bài toán 1 (xem h. 3).

Giả sử hai tứ giác $DZBX$ và $DXCY$ ngoại tiếp. Theo định lý 1 ta có:
$$\begin{cases} AB + CD = BC + AD \\ BC + AD = AC + BD \end{cases}$$
$$\Rightarrow AB + CD = AC + BD \Rightarrow \text{tứ giác } DYAZ \text{ ngoại tiếp.}$$

Bây giờ ta sẽ vận dụng định lý 1 để giải các bài toán sau:

### Bài toán 2

Cho tứ giác $ABCD$. Kéo dài $AB$ và $DC$ cắt nhau tại $K$, kéo dài $BC$ và $AD$ cắt nhau tại $L$, các đoạn $BL$ và $DK$ cắt nhau. Qua $K$ và $L$ vẽ hai đường thẳng chia tứ giác $ABCD$ thành 4 tứ giác nhỏ. Chứng minh rằng nếu hai tứ giác nhỏ (không có cạnh chung) mà ngoại tiếp thì tứ giác $ABCD$ cũng ngoại tiếp.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/223/figures/fig-04-tu-giac-h4.svg' | relative_url }}" alt="Hình 4 — Tứ giác ABCD được chia thành bốn tứ giác nhỏ qua hai đường thẳng từ K và L">
  <figcaption>Hình 4</figcaption>
</figure>

**Chứng minh.** Ký hiệu như hình 4. Ta xét hai trường hợp:

**a) Hai tứ giác $AMOQ$ và $ONCP$ ngoại tiếp:**

Khi đó theo định lý 1, ta có:
$$\begin{cases} AK + OL = AL + OK \\ OK + CL = OL + CK \end{cases}$$

Cộng vế với vế hai đẳng thức trên ta được:
$$AK + CL = AL + CK,$$
do đó theo định lý 1 ta có tứ giác $ABCD$ ngoại tiếp.

**b) Hai tứ giác $MBNO$ và $OPDQ$ ngoại tiếp:**

Khi đó theo định lý 1 ta có:
$$\begin{cases} BK + BL = OK + OL \\ OK + OL = DK + DL \end{cases}$$
$$\Rightarrow BK + BL = DK + DL,$$
do đó lại theo định lý 1 ta có tứ giác $ABCD$ ngoại tiếp.

### Bài toán 3

Cho tứ giác $ABCD$ ngoại tiếp. Qua $C$ vẽ đường thẳng song song với $AD$ cắt đường thẳng $AB$ tại $B_1$, qua $A$ vẽ đường thẳng song song với $BC$ cắt đường thẳng $CD$ tại $D_1$. Chứng minh rằng tứ giác $AB_1CD_1$ ngoại tiếp.

**Chứng minh.**

- Nếu $ABCD$ là hình thang thì hiển nhiên.
- Giả sử tứ giác $ABCD$ không có hai cạnh nào song song. Ta xét hai trường hợp:

**a)** Kéo dài các cạnh đối của hai tứ giác $ABCD$ và $AB_1CD_1$ cắt nhau tại $E, F, K$ (h. 5).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/223/figures/fig-05-tu-giac-h5.svg' | relative_url }}" alt="Hình 5 — Trường hợp (a) của Bài toán 3 với hình bình hành AECF">
  <figcaption>Hình 5</figcaption>
</figure>

Vì $ABCD$ ngoại tiếp nên theo định lý 1 ta có:
$$CF + CK = AF + AK \Rightarrow AE + CK = CE + AK$$
(vì tứ giác $AECF$ là hình bình hành). Do đó theo định lý 1 ta có tứ giác $AB_1CD_1$ ngoại tiếp.

**b)** Kéo dài các cạnh đối của hai tứ giác $ABCD$ và $AB_1CD_1$ cắt nhau tại $E, F, K$ (h. 6).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/223/figures/fig-06-tu-giac-h6.svg' | relative_url }}" alt="Hình 6 — Trường hợp (b) của Bài toán 3">
  <figcaption>Hình 6</figcaption>
</figure>

Vì $ABCD$ ngoại tiếp nên theo định lý 1 ta có:
$$AK + CF = AF + CK \Rightarrow AK + AE = CE + CK.$$
Theo định lý 1 ta có tứ giác $AB_1CD_1$ ngoại tiếp.

---

Trên đây chúng ta đã vận dụng định lý 1 để chứng minh các tứ giác ngoại tiếp và cách chứng minh rất đẹp (như với bài toán 1). Để khẳng định hiệu quả của định lý 1, các bạn hãy thử sử dụng dấu hiệu trong chương trình toán cấp 2 để giải các bài toán 2 và 3 xem! Chắc chắn các bạn sẽ gặp khó khăn.
