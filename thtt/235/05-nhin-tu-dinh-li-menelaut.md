---
layout: thtt_article
title: "Nhìn từ định lí Menelaut"
slug: "05-nhin-tu-dinh-li-menelaut"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Hồ Công Dũng (Bình Thuận)"
issue: 235
month: "01"
year: 1997
magazine_pages: "13–14, Bìa 4"
pages: "13–14, Bìa 4"
lang: vi
permalink: /thtt/235/05-nhin-tu-dinh-li-menelaut/
---

Làm mạnh hơn một định lí và các áp dụng của nó luôn là công việc hấp dẫn các bạn trẻ học toán. Bài viết này tôi xin giới thiệu với các bạn một kết quả nhìn từ định lí Menelaut.

Trước hết tôi xin nhắc lại nội dung định lí và phương pháp chứng minh thường gặp:

**Định lí Menelaut.** *Nếu một đường thẳng cắt các cạnh $AB, BC, CA$ (hoặc phần kéo dài) của tam giác $ABC$ theo thứ tự tại các điểm $M, N, P$ thì ta có:*
$$\frac{MA}{MB}\cdot\frac{NB}{NC}\cdot\frac{PC}{PA} = 1.$$

**Chứng minh.** Gọi $(d)$ là đường thẳng cắt các cạnh $AB, BC, CA$ theo thứ tự tại các điểm $M, N, P$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/235/figures/fig-05-menelaut-1.svg' | relative_url }}" alt="Hình 1 — Chứng minh định lí Menelaut bằng đường song song Ax // BC">
  <figcaption>Hình 1</figcaption>
</figure>

Dựng $Ax \parallel BC$. Gọi $\{Q\} = Ax \cap (d)$.

Ta có $\triangle APQ$ đồng dạng với $\triangle CPN$:
$$\Rightarrow \frac{AP}{AQ} = \frac{CP}{CN} \Rightarrow \frac{AQ \cdot CP}{AP \cdot CN} = 1. \tag{1}$$

$\triangle AMQ$ đồng dạng với $\triangle BMN$:
$$\Rightarrow \frac{AM}{AQ} = \frac{BM}{BN} \Rightarrow \frac{AM \cdot BN}{AQ \cdot BM} = 1. \tag{2}$$

Từ $(1)$ và $(2)$ suy ra:
$$\frac{AM \cdot BN}{AQ \cdot BM}\cdot\frac{AQ \cdot CP}{AP \cdot CN} = 1 \Rightarrow \frac{MA \cdot NB \cdot PC}{MB \cdot NC \cdot PA} = 1 \quad (\text{đpcm}).$$

Bây giờ tôi xin giới thiệu một cách chứng minh khác.

Ta dựng đường thẳng $(d')$ bất kì cắt $(d)$ tại điểm $I$. Từ $A, B, C$ kẻ $Ax \parallel By \parallel Cz \parallel (d)$. $(d')$ cắt $Ax, By, Cz$ lần lượt tại $A', B', C'$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/235/figures/fig-05-menelaut-2.svg' | relative_url }}" alt="Hình 2 — Chứng minh định lí Menelaut bằng phép chiếu song song lên đường thẳng (d')">
  <figcaption>Hình 2</figcaption>
</figure>

Ta có:
$$\frac{\overline{IA'}}{\overline{IB'}}\cdot\frac{\overline{IB'}}{\overline{IC'}}\cdot\frac{\overline{IC'}}{\overline{IA'}} = 1.$$

Mà:
$$\begin{cases}
\dfrac{\overline{IA'}}{\overline{IB'}} = \dfrac{\overline{MA}}{\overline{MB}} \\
\dfrac{\overline{IB'}}{\overline{IC'}} = \dfrac{\overline{NB}}{\overline{NC}} \\
\dfrac{\overline{IC'}}{\overline{IA'}} = \dfrac{\overline{PC}}{\overline{PA}}
\end{cases} \Rightarrow \frac{\overline{MA}}{\overline{MB}}\cdot\frac{\overline{NB}}{\overline{NC}}\cdot\frac{\overline{PC}}{\overline{PA}} = 1 \Rightarrow \frac{MA \cdot NB \cdot PC}{MB \cdot NC \cdot PA} = 1 \quad (\text{đpcm}).$$

Nếu dừng lại ở hệ thức $\dfrac{\overline{MA}}{\overline{MB}}\cdot\dfrac{\overline{NB}}{\overline{NC}}\cdot\dfrac{\overline{PC}}{\overline{PA}} = 1$, ta có thể chứng minh điều ngược lại:

*"Nếu $M, N, P$ là điểm trên các cạnh (hoặc trên phần kéo dài) của tam giác $ABC$ thỏa $\dfrac{\overline{MA}}{\overline{MB}}\cdot\dfrac{\overline{NB}}{\overline{NC}}\cdot\dfrac{\overline{PC}}{\overline{PA}} = 1$ thì $M, N, P$ thẳng hàng."*

Thật vậy: gọi $\{P'\} = MN \cap AC$. Theo phần chứng minh trên ta có:
$$\frac{\overline{MA}}{\overline{MB}}\cdot\frac{\overline{NB}}{\overline{NC}}\cdot\frac{\overline{P'C}}{\overline{P'A}} = 1. \tag{1}$$

Theo giả thiết:
$$\frac{\overline{MA}}{\overline{MB}}\cdot\frac{\overline{NB}}{\overline{NC}}\cdot\frac{\overline{PC}}{\overline{PA}} = 1. \tag{2}$$

Từ $(1)$ và $(2)$ suy ra $\dfrac{\overline{P'C}}{\overline{P'A}} = \dfrac{\overline{PC}}{\overline{PA}} \Rightarrow P' \equiv P \Rightarrow M, N, P$ thẳng hàng.

Như vậy từ đây ta có thể phát biểu một kết quả mạnh hơn định lí Menelaut:

**Kết quả 1.** *Cho $M, N, P$ lần lượt là các điểm trên các cạnh tam giác $ABC$ (hoặc phần kéo dài). Ta có:*
$$M, N, P \text{ thẳng hàng} \iff \frac{\overline{MA}}{\overline{MB}}\cdot\frac{\overline{NB}}{\overline{NC}}\cdot\frac{\overline{PC}}{\overline{PA}} = 1.$$

Từ kết quả $1$ và phương pháp chứng minh tương tự ta có thể phát biểu một kết quả trong không gian ba chiều:

**Kết quả 2.** *Cho $M, N, P, Q$ lần lượt là các điểm trên các cạnh $AB, BC, CD, DA$ của tứ diện $ABCD$. Ta có:*
$$M, N, P, Q \text{ đồng phẳng} \iff \frac{\overline{MA}}{\overline{MB}}\cdot\frac{\overline{NB}}{\overline{NC}}\cdot\frac{\overline{PC}}{\overline{PD}}\cdot\frac{\overline{QD}}{\overline{QA}} = 1.$$

**Chứng minh.**

*Phần thuận:* Dựng đường thẳng $(d)$ bất kì cắt mặt phẳng $(MNPQ)$ tại $O$. Từ các đỉnh $A, B, C, D$ ta dựng các mặt phẳng song song với $(MNPQ)$ theo thứ tự cắt $(d)$ tại các điểm $A', B', C', D'$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/235/figures/fig-05-menelaut-3.svg' | relative_url }}" alt="Hình 3 — Chứng minh định lí Menelaut trong không gian cho tứ diện ABCD">
  <figcaption>Hình 3</figcaption>
</figure>

Ta có:
$$\frac{\overline{OA'}}{\overline{OB'}}\cdot\frac{\overline{OB'}}{\overline{OC'}}\cdot\frac{\overline{OC'}}{\overline{OD'}}\cdot\frac{\overline{OD'}}{\overline{OA'}} = 1.$$

Theo định lí Talet ta có:
$$\begin{cases}
\dfrac{\overline{OA'}}{\overline{OB'}} = \dfrac{\overline{MA}}{\overline{MB}} \\
\dfrac{\overline{OB'}}{\overline{OC'}} = \dfrac{\overline{NB}}{\overline{NC}} \\
\dfrac{\overline{OC'}}{\overline{OD'}} = \dfrac{\overline{PC}}{\overline{PD}} \\
\dfrac{\overline{OD'}}{\overline{OA'}} = \dfrac{\overline{QD}}{\overline{QA}}
\end{cases} \Rightarrow \frac{\overline{MA}}{\overline{MB}}\cdot\frac{\overline{NB}}{\overline{NC}}\cdot\frac{\overline{PC}}{\overline{PD}}\cdot\frac{\overline{QD}}{\overline{QA}} = 1. \tag{1}$$

*Phần đảo:* Mặt phẳng $(MNP)$ cắt $AD$ tại $Q'$. Theo chứng minh trên ta có:
$$\frac{\overline{MA}}{\overline{MB}}\cdot\frac{\overline{NB}}{\overline{NC}}\cdot\frac{\overline{PC}}{\overline{PD}}\cdot\frac{\overline{Q'D}}{\overline{Q'A}} = 1. \tag{2}$$

So sánh $(1)$ và $(2)$ suy ra $\dfrac{\overline{Q'D}}{\overline{Q'A}} = \dfrac{\overline{QD}}{\overline{QA}} \Rightarrow Q' \equiv Q \Rightarrow M, N, P, Q$ đồng phẳng.

### Áp dụng

Áp dụng các kết quả trên, ta có lời giải gọn cho các bài toán sau:

#### Bài toán 1

Cho tứ diện $ABCD$. Gọi $M, N, P, Q$ lần lượt là các điểm nằm trên các cạnh $AB, BC, CD, DA$. Chứng minh rằng: nếu $\dfrac{\overline{MA}}{\overline{MB}} = \dfrac{\overline{PD}}{\overline{PC}}$ và $\dfrac{\overline{NB}}{\overline{NC}} = \dfrac{\overline{QA}}{\overline{QD}}$ thì $M, N, P, Q$ đồng phẳng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/235/figures/fig-05-menelaut-4.svg' | relative_url }}" alt="Hình 4 — Tứ diện ABCD với bốn điểm M, N, P, Q đồng phẳng">
  <figcaption>Hình 4</figcaption>
</figure>

**Giải.** Ta có:
$$\frac{\overline{MA}}{\overline{MB}} = \frac{\overline{PD}}{\overline{PC}} \Rightarrow \frac{\overline{MA}}{\overline{MB}}\cdot\frac{\overline{PC}}{\overline{PD}} = 1. \tag{1}$$
Tương tự:
$$\frac{\overline{NB}}{\overline{NC}}\cdot\frac{\overline{QD}}{\overline{QA}} = 1. \tag{2}$$
Từ $(1)$ và $(2)$ suy ra:
$$\frac{\overline{MA}}{\overline{MB}}\cdot\frac{\overline{NB}}{\overline{NC}}\cdot\frac{\overline{PC}}{\overline{PD}}\cdot\frac{\overline{QD}}{\overline{QA}} = 1 \Rightarrow M, N, P, Q \text{ đồng phẳng}.$$

#### Bài toán 2

Cho $4$ điểm $A, B, C, D$ không đồng phẳng và điểm $O$ bất kì trong không gian. Chứng minh rằng chân các đường phân giác trong vạch từ đỉnh $O$ của các tam giác $OAB, OBC, OCD, ODA$ là đồng phẳng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/235/figures/fig-05-menelaut-5.svg' | relative_url }}" alt="Hình 5 — Chân bốn đường phân giác trong E, F, I, K xuất phát từ O">
  <figcaption>Hình 5</figcaption>
</figure>

**Giải.** Gọi $E, F, I, K$ lần lượt là chân các đường phân giác trong của các tam giác $OAB, OBC, OCD, ODA$. Ta có:
$$\frac{\overline{EA}}{\overline{EB}} = -\frac{OA}{OB}; \quad \frac{\overline{FB}}{\overline{FC}} = -\frac{OB}{OC}; \quad \frac{\overline{IC}}{\overline{ID}} = -\frac{OC}{OD}; \quad \frac{\overline{KD}}{\overline{KA}} = -\frac{OD}{OA}.$$

Do đó:
$$\frac{\overline{EA}}{\overline{EB}}\cdot\frac{\overline{FB}}{\overline{FC}}\cdot\frac{\overline{IC}}{\overline{ID}}\cdot\frac{\overline{KD}}{\overline{KA}} = \frac{OA}{OB}\cdot\frac{OB}{OC}\cdot\frac{OC}{OD}\cdot\frac{OD}{OA} = 1 \Rightarrow E, F, I, K \text{ đồng phẳng}.$$

#### Bài toán 3

Cho $3$ đường thẳng $a, b, c$ không đồng phẳng, cùng song song với một mặt phẳng. Một đường thẳng $(d)$ di động luôn cắt $3$ đường thẳng nói trên. Chứng minh rằng $(d)$ luôn song song với một mặt phẳng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/235/figures/fig-05-menelaut-6.svg' | relative_url }}" alt="Hình 6 — Ba đường thẳng chéo nhau a, b, c bị cắt bởi (d), (d'), (d'')">
  <figcaption>Hình 6</figcaption>
</figure>

**Giải.** Giả sử $MNP$ là một vị trí xác định của $(d)$ và $M'N'P'$; $M''N''P''$ là hai vị trí bất kì của $(d)$ (kí hiệu $(d')$ và $(d'')$). Rõ ràng $N, M', N'', P'$ đồng phẳng *(xét tứ diện tạo bởi bốn điểm $M, P, M'', P''$ với các điểm $N \in MP$, $P' \in PP''$, $N'' \in P''M''$, $M' \in M''M$)*, suy ra:
$$\frac{\overline{NM}}{\overline{NP}}\cdot\frac{\overline{P'P}}{\overline{P'P''}}\cdot\frac{\overline{N''P''}}{\overline{N''M''}}\cdot\frac{\overline{M'M''}}{\overline{M'M}} = 1. \tag{1}$$

Vì $a, b, c$ cùng song song với $1$ mặt phẳng nên theo định lí Talet ta có:
$$\frac{\overline{NM}}{\overline{NP}} = \frac{\overline{N''M''}}{\overline{N''P''}} \Rightarrow \frac{\overline{NM}}{\overline{NP}}\cdot\frac{\overline{N''P''}}{\overline{N''M''}} = 1. \tag{2}$$

Từ $(1)$ và $(2)$ suy ra:
$$\frac{\overline{P'P}}{\overline{P'P''}}\cdot\frac{\overline{M'M''}}{\overline{M'M}} = 1 \Rightarrow \frac{\overline{P'P}}{\overline{P'P''}} = \frac{\overline{M'M}}{\overline{M'M''}} \Rightarrow (d), (d'), (d'') \text{ cùng song song với } 1 \text{ mặt phẳng} \quad (\text{đpcm}).$$

Chắc chắn rằng, còn rất nhiều điều thú vị xung quanh định lí. Mong các bạn tiếp tục nghiên cứu.
