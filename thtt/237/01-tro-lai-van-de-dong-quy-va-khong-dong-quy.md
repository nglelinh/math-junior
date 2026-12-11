---
layout: thtt_article
title: "Trở lại vấn đề «đồng quy» và «không đồng quy»"
slug: "01-tro-lai-van-de-dong-quy-va-khong-dong-quy"
section: "Chuyên đề hình học"
author: "Nguyễn Cảnh Toàn"
issue: 237
month: "03"
year: 1997
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/237/01-tro-lai-van-de-dong-quy-va-khong-dong-quy/
---

Tạp chí TH&TT số 2 (212), 1995 (trang 15–16) đã đề cập đến sự thống nhất giữa "đồng quy" và "không đồng quy": cho một tam giác $ABC$ và ba điểm $D, E, F$ theo thứ tự trên ba cạnh $BC, CA, AB$ và xác định bởi các tỉ số
$$\frac{\overrightarrow{DB}}{\overrightarrow{DC}} = k_1, \quad \frac{\overrightarrow{EC}}{\overrightarrow{EA}} = k_2, \quad \frac{\overrightarrow{FA}}{\overrightarrow{FB}} = k_3.$$

Ta gọi $L, M, N$ là các điểm $BE \times CF$, $AD \times CF$, $AD \times BE$ (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/237/figures/fig-01-dong-quy-1.svg' | relative_url }}" alt="Hình 1 — Tam giác ABC với ba đường thẳng AD, BE, CF tạo thành tam giác MNL">
  <figcaption>Hình 1</figcaption>
</figure>

Trong bài toán trên, ta đã tính ra:
$$\frac{\overrightarrow{MA}}{\overrightarrow{MD}} = (1 - k_1)k_3 \tag{1}$$
$$\frac{\overrightarrow{NA}}{\overrightarrow{ND}} = \frac{k_1 - 1}{k_1 k_2} \tag{2}$$

và thấy rằng nếu tỉ số $k$ giữa hai tỉ số trên:
$$k = \frac{\overrightarrow{MA}}{\overrightarrow{MD}} : \frac{\overrightarrow{NA}}{\overrightarrow{ND}} = -k_1 k_2 k_3$$
mà bằng $1$ thì $M$ và $N$ trùng nhau, nghĩa là $AD, BE, CF$ đồng quy; còn nếu $k \neq 1$ thì $M \neq N$ và ba đường đó không đồng quy.

Hoán vị vòng quanh trong các bộ ba $(ABC)$, $(DEF)$, $(LMN)$, $(1, 2, 3)$, dĩ nhiên, ta cũng có:
$$\frac{\overrightarrow{NB}}{\overrightarrow{NE}} : \frac{\overrightarrow{LB}}{\overrightarrow{LE}} = \frac{\overrightarrow{LC}}{\overrightarrow{LF}} : \frac{\overrightarrow{MC}}{\overrightarrow{MF}} = -k_1 k_2 k_3 = k$$
và từ đó, ta đã đi đến định nghĩa:

**Định nghĩa 1.** Ba đường thẳng $AD, BE, CF$ sẽ gọi là *$k$-cắt nhau* nếu ba tỉ số kép (tỉ số giữa hai tỉ số) nói trên bằng $k$. Và như vậy thì "đồng quy" là "$1$-cắt nhau".

Trong bài này, ta sẽ xét tỉ số $m$ giữa diện tích hai tam giác $MNL$ và $ABC$ bằng $m$ và đưa ra định nghĩa sau:

**Định nghĩa 2.** Ba đường thẳng $AD, BE, CF$ sẽ gọi là *"cắt nhau – $m$"* nếu tỉ số diện tích của hai tam giác $MNL$ và $ABC$ bằng $m$ và như vậy thì "đồng quy" là "cắt nhau – $0$".

Để làm sáng tỏ hơn định nghĩa mới này, ta hãy tính $m$. Để viết cho gọn, ta luôn luôn có thể coi diện tích của tam giác $ABC$ bằng $1$ (bằng cách chọn đơn vị diện tích thích hợp). Như vậy thì $m$ bằng diện tích của tam giác $MNL$. Sau đây, ta sẽ xét các tam giác có định hướng, nghĩa là có tính đến thứ tự các đỉnh của chúng. Nếu ta đi trên chu vi của một tam giác (theo thứ tự đã cho của các đỉnh) ngược chiều kim đồng hồ thì diện tích tam giác (có định hướng) đã cho là dương; nếu thuận chiều kim đồng hồ thì diện tích là âm.

Để cho tiện, ta sẽ kí hiệu diện tích đại số của một tam giác bằng các chữ chỉ các đỉnh sắp thứ tự của nó. Như vậy, áp dụng định lí về tỉ lệ diện tích của hai tam giác có chiều cao bằng nhau (tỉ lệ đó bằng tỉ lệ hai đáy) hoặc có một góc chung (tỉ lệ này bằng tỉ lệ tích các cạnh của góc chung), ta viết ngay được các đẳng thức sau đây ($ABC = 1$):
$$ABD = \frac{\overrightarrow{BD}}{\overrightarrow{BC}}; \qquad \frac{AFM}{ABD} = \frac{\overrightarrow{AF}}{\overrightarrow{AB}} \cdot \frac{\overrightarrow{AM}}{\overrightarrow{AD}}; \qquad \frac{m}{FMA} = \frac{\overrightarrow{ML}}{\overrightarrow{MF}} \cdot \frac{\overrightarrow{MN}}{\overrightarrow{MA}}.$$

Nhân vế với vế ba đẳng thức trên, ta có:
$$m = \frac{\overrightarrow{BD}}{\overrightarrow{BC}} \cdot \frac{\overrightarrow{AF}}{\overrightarrow{AB}} \cdot \frac{\overrightarrow{AM}}{\overrightarrow{AD}} \cdot \frac{\overrightarrow{ML}}{\overrightarrow{MF}} \cdot \frac{\overrightarrow{MN}}{\overrightarrow{MA}}. \tag{3}$$

Ta lần lượt tính 5 tỉ số ở vế sau của (3):

**1°)**
$$\frac{\overrightarrow{BD}}{\overrightarrow{BC}} = \frac{\overrightarrow{BD}}{\overrightarrow{BD} + \overrightarrow{DC}} = \frac{1}{1 - \dfrac{\overrightarrow{DC}}{\overrightarrow{DB}}} = \frac{1}{1 - \dfrac{1}{k_1}} = \frac{k_1}{k_1 - 1}. \tag{4}$$

**2°)**
$$\frac{\overrightarrow{AF}}{\overrightarrow{AB}} = \frac{\overrightarrow{AF}}{\overrightarrow{AF} + \overrightarrow{FB}} = \frac{1}{1 - \dfrac{\overrightarrow{FB}}{\overrightarrow{FA}}} = \frac{1}{1 - \dfrac{1}{k_3}} = \frac{k_3}{k_3 - 1}. \tag{5}$$

**3°)**
$$\frac{\overrightarrow{AM}}{\overrightarrow{AD}} = \frac{\overrightarrow{AM}}{\overrightarrow{AM} + \overrightarrow{MD}} = \frac{1}{1 - \dfrac{\overrightarrow{MD}}{\overrightarrow{MA}}};$$
vậy, theo (1), ta có:
$$\frac{\overrightarrow{AM}}{\overrightarrow{AD}} = \frac{1}{1 - \dfrac{1}{(1 - k_1)k_3}} = \frac{(1 - k_1)k_3}{(1 - k_1)k_3 - 1}. \tag{6}$$

**4°)**
$$\frac{\overrightarrow{ML}}{\overrightarrow{MF}} = \left(\frac{\overrightarrow{ML}}{\overrightarrow{MF}} : \frac{\overrightarrow{CL}}{\overrightarrow{CF}}\right) \cdot \frac{\overrightarrow{CL}}{\overrightarrow{CF}}.$$
Ở đây, ta chia cho $\dfrac{\overrightarrow{CL}}{\overrightarrow{CF}}$ rồi lại nhân lên với $\dfrac{\overrightarrow{CL}}{\overrightarrow{CF}}$ nhằm mục đích tận dụng tỉ số kép $\dfrac{\overrightarrow{ML}}{\overrightarrow{MF}} : \dfrac{\overrightarrow{CL}}{\overrightarrow{CF}}$ vì tỉ số kép này có liên quan với tỉ số kép $\dfrac{\overrightarrow{LC}}{\overrightarrow{LF}} : \dfrac{\overrightarrow{MC}}{\overrightarrow{MF}} = k$; quả vậy:
$$\begin{aligned}
\frac{\overrightarrow{ML}}{\overrightarrow{MF}} : \frac{\overrightarrow{CL}}{\overrightarrow{CF}}
&= \frac{\overrightarrow{CF}}{\overrightarrow{CL}} \cdot \frac{\overrightarrow{ML}}{\overrightarrow{MF}} = \frac{\overrightarrow{CL} + \overrightarrow{LF}}{\overrightarrow{CL}} \cdot \frac{\overrightarrow{MF} + \overrightarrow{FL}}{\overrightarrow{MF}} \\
&= \left(1 + \frac{\overrightarrow{LF}}{\overrightarrow{CL}}\right)\left(1 + \frac{\overrightarrow{FL}}{\overrightarrow{MF}}\right) = 1 + \frac{\overrightarrow{LF}}{\overrightarrow{CL}} + \frac{\overrightarrow{FL}}{\overrightarrow{MF}} + \frac{\overrightarrow{LF}}{\overrightarrow{CL}} \cdot \frac{\overrightarrow{FL}}{\overrightarrow{MF}} \\
&= 1 + \frac{\overrightarrow{LF}}{\overrightarrow{CL}} \cdot \frac{\overrightarrow{MF}}{\overrightarrow{MF}} + \frac{\overrightarrow{FL}}{\overrightarrow{MF}} \cdot \frac{\overrightarrow{CL}}{\overrightarrow{CL}} + \frac{\overrightarrow{LF}}{\overrightarrow{CL}} \cdot \frac{\overrightarrow{FL}}{\overrightarrow{MF}} \\
&= 1 + \frac{\overrightarrow{LF}}{\overrightarrow{CL}} \cdot \frac{\overrightarrow{MF} + \overrightarrow{FL} + \overrightarrow{LC}}{\overrightarrow{MF}} = 1 - \frac{\overrightarrow{LF}}{\overrightarrow{LC}} \cdot \frac{\overrightarrow{MC}}{\overrightarrow{MF}} = 1 - \frac{1}{k} = \frac{k - 1}{k}.
\end{aligned}$$

Còn phải tính $\dfrac{\overrightarrow{CL}}{\overrightarrow{CF}}$:
$$\frac{\overrightarrow{CL}}{\overrightarrow{CF}} = \frac{\overrightarrow{CL}}{\overrightarrow{CL} + \overrightarrow{LF}} = \frac{1}{1 - \dfrac{\overrightarrow{LF}}{\overrightarrow{LC}}};$$
thực hiện hai lần hoán vị vòng quanh trong các bộ ba $(ABC)$, $(DEF)$, $(LMN)$, $(1, 2, 3)$, từ (1) suy ra $\dfrac{\overrightarrow{LC}}{\overrightarrow{LF}} = (1 - k_3)k_2$; do đó:
$$\frac{\overrightarrow{CL}}{\overrightarrow{CF}} = \frac{1}{1 - \dfrac{1}{(1 - k_3)k_2}} = \frac{(1 - k_3)k_2}{(1 - k_3)k_2 - 1}.$$

Vậy:
$$\frac{\overrightarrow{ML}}{\overrightarrow{MF}} = \frac{k - 1}{k} \cdot \frac{(1 - k_3)k_2}{(1 - k_3)k_2 - 1}. \tag{7}$$

*(Chú thích: trong bản in gốc ở công thức (7) in nhầm vế trái là $\dfrac{\overrightarrow{MF}}{\overrightarrow{ML}}$.)*

**5°)** Tương tự như ở phần 4°) ta tính được:
$$\frac{\overrightarrow{MN}}{\overrightarrow{MA}} = \frac{k - 1}{k} \cdot \frac{-k_1 k_2}{k_1(1 - k_2) - 1}. \tag{8}$$

Cuối cùng, ta được:
$$\begin{aligned}
m &= \frac{k_1}{k_1 - 1} \cdot \frac{k_3}{k_3 - 1} \cdot \frac{(1 - k_1)k_3}{(1 - k_1)k_3 - 1} \cdot \frac{(1 - k_3)k_2}{(1 - k_3)k_2 - 1} \cdot \frac{-k_1 k_2}{k_1(1 - k_2) - 1} \cdot \frac{(k - 1)^2}{k^2} \\
&= \frac{-(k_1 k_2 k_3)(k_1 k_2 k_3)}{(1 - k_1)(1 - k_3)[(1 - k_1)k_3 - 1]} \cdot \frac{(1 - k_1)(1 - k_3)(k - 1)^2}{[(1 - k_3)k_2 - 1][k_1(1 - k_2) - 1]k^2}
\end{aligned}$$
hay:
$$m = \frac{(1 + k_1 k_2 k_3)^2}{[1 + k_1(k_2 - 1)][1 + k_2(k_3 - 1)][1 + k_3(k_1 - 1)]}.$$

Ta thấy ngay: $m = 0 \Leftrightarrow k = 1$.

Xét mẫu số, ta thấy rằng nếu một trong ba thừa số triệt tiêu thì $m = \infty$; ta dự đoán, khi đó hai trong ba đường $AD, BE, CF$ song song với nhau. Quả vậy, giả sử $k_1 + \dfrac{1}{k_2 - 1} = 0$ tức $k_1 = \dfrac{1}{1 - k_2}$; để $AD$ song song với $BE$ thì cần và đủ là:
$$\frac{\overrightarrow{DB}}{\overrightarrow{DC}} = \frac{\overrightarrow{AE}}{\overrightarrow{AC}} = \frac{\overrightarrow{AE}}{\overrightarrow{AE} + \overrightarrow{EC}} = \frac{1}{1 - \dfrac{\overrightarrow{EC}}{\overrightarrow{EA}}}$$
tức
$$k_1 = \frac{1}{1 - k_2}. \tag{9}$$

Tương tự như vậy, nếu $BE \parallel CF$ thì:
$$k_2 = \frac{1}{1 - k_3}. \tag{10}$$

Nếu (9) và (10) đều thỏa mãn thì $AD \parallel BE \parallel CF$, tức là từ (9) và (10) rút ra:
$$k_3 = \frac{1}{1 - k_1}, \tag{11}$$
điều mà ta có thể thấy ngay khi rút $k_3$ từ (10) rồi thay $k_2$ theo (9). Khi đó:
$$k_1 k_2 k_3 = k_1 \left(1 - \frac{1}{k_1}\right)\left(\frac{1}{1 - k_1}\right) = -1,$$
vậy $m = \dfrac{0}{0}$ tức là diện tích tam giác $MNL$ vô định ($M, N, L$ đều xa vô tận).
