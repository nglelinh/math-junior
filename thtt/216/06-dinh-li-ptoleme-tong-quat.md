---
layout: thtt_article
title: "Định lí Ptôlêmê tổng quát"
slug: "06-dinh-li-ptoleme-tong-quat"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Nguyễn Minh Hà (Hải Phòng)"
issue: 216
month: "6"
year: 1995
magazine_pages: "12–13"
pages: "12–13"
lang: vi
permalink: /thtt/216/06-dinh-li-ptoleme-tong-quat/
---

Định lí Ptôlêmê là định lí nổi tiếng trong hình học phẳng:

**Định lí 1 (Ptôlêmê):** Cho $\triangle ABC$ nội tiếp đường tròn $(O)$. $M$ là một điểm thuộc cung $\overset{\frown}{BC}$ (không chứa $A$). Khi đó:
$$AB \cdot MC + CA \cdot MB = BC \cdot MA.$$

Người ta đã tổng quát hóa định lí 1 thành bất đẳng thức Ptôlêmê. Trong bài báo này tôi xin giới thiệu một hướng tổng quát hóa khác của nó.

Hãy cứ xem định lí 1 là định lí Ptôlêmê cho tam giác (nội tiếp). Vậy có hay không một định lí Ptôlêmê cho đa giác nội tiếp? Để giải quyết vấn đề này, trước hết hãy bắt đầu từ một trường hợp đơn giản mà ta có thể xem nó là định lí Ptôlêmê cho đa giác đều (nội tiếp) với số cạnh lẻ.

---

### Định lí 2

Cho đa giác đều $A_0 A_1 \dots A_{2n}$ nội tiếp đường tròn $(O)$, $M$ là một điểm thuộc cung $\overset{\frown}{A_0 A_{2n}}$ (không chứa $A_1, \dots, A_{2n-1}$). Khi đó:
$$\sum_{0 \le k \le n} MA_{2k} = \sum_{1 \le k \le n} MA_{2k-1}.$$

**Chứng minh.** Với mọi $i = 0, 1, \dots, 2n$ ta có *(h.1)*:
$$R^2 = OA_i^2 = (\overrightarrow{OM} + \overrightarrow{MA_i})^2 = OM^2 + MA_i^2 + 2\overrightarrow{OM}\cdot\overrightarrow{MA_i} = R^2 + MA_i^2 + 2\overrightarrow{OM}\cdot\overrightarrow{MA_i}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/216/figures/fig-11-ptoleme-h1.svg' | relative_url }}" alt="Hình 1 — Đa giác đều nội tiếp đường tròn (O) và điểm M">
  <figcaption>Hình 1</figcaption>
</figure>

Suy ra $MA_i^2 + 2\overrightarrow{OM}\cdot\overrightarrow{MA_i} = 0 \Rightarrow MA_i + 2\overrightarrow{OM}\cdot\dfrac{\overrightarrow{MA_i}}{MA_i} = 0$.

Suy ra:
$$\sum_{0 \le k \le n} MA_{2k} - \sum_{1 \le k \le n} MA_{2k-1} + 2\overrightarrow{OM}\cdot\left(\sum_{0 \le k \le n} \frac{\overrightarrow{MA_{2k}}}{MA_{2k}} - \sum_{1 \le k \le n} \frac{\overrightarrow{MA_{2k-1}}}{MA_{2k-1}}\right) = 0.$$

Nhờ giả thiết $A_0 A_1 \dots A_{2n}$ là đa giác đều nội tiếp đường tròn $(O)$, ta có:
$$\sum_{0 \le k \le n} \frac{\overrightarrow{MA_{2k}}}{MA_{2k}} - \sum_{1 \le k \le n} \frac{\overrightarrow{MA_{2k-1}}}{MA_{2k-1}} = \overrightarrow{0}. \tag{*}$$
Vậy:
$$\sum_{0 \le k \le n} MA_{2k} - \sum_{1 \le k \le n} MA_{2k-1} = 0 \Rightarrow \sum_{0 \le k \le n} MA_{2k} = \sum_{1 \le k \le n} MA_{2k-1}.$$

Định lí 2 đã được chứng minh. Trong phép chứng minh trên ta thấy đẳng thức $(*)$ đóng vai trò quyết định. Nhận xét này gợi cho ta hướng phát biểu và chứng minh một định lí tổng quát hơn.

---

### Định lí 3 (Ptôlêmê tổng quát)

Trong mặt phẳng định hướng cho đa giác $A_0 A_1 \dots A_{2n}$ nội tiếp đường tròn $(O)$. $M$ là một điểm thuộc cung $\overset{\frown}{A_0 A_{2n}}$ (không chứa $A_1, \dots, A_{2n-1}$). Khi đó:
$$\sum_{0 \le k \le n} \left\{\operatorname{tg}\left[\frac{1}{4}(OA_{2k-2}, OA_{2k})\right] + \operatorname{tg}\left[\frac{1}{4}(OA_{2k}, OA_{2k+2})\right]\right\} MA_{2k}$$
$$= \sum_{1 \le k \le n} \left\{\operatorname{tg}\left[\frac{1}{4}(OA_{2k-3}, OA_{2k-1})\right] + \operatorname{tg}\left[\frac{1}{4}(OA_{2k-1}, OA_{2k+1})\right]\right\} MA_{2k-1},$$
trong đó $A_{-1} = A_{2n}$, $A_{-2} = A_{2n-1}$, $A_{2n+1} = A_0$, $A_{2n+2} = A_1$.

*(Trong định lí trên cũng như trong các định lí tiếp theo, kí hiệu $(Ox, Oy)$ chỉ góc định hướng giữa hai tia $Ox, Oy$.)*

Để chứng minh định lí 3, trước hết ta phát biểu và chứng minh bổ đề sau:

#### Bổ đề 4 (Định lí «Con nhím»)

Trong mặt phẳng định hướng cho đa giác $A_1 A_2 \dots A_n$ và hệ véctơ đơn vị $\vec{e}_1, \vec{e}_2, \dots, \vec{e}_n$ xác định như sau:
$$\vec{e}_i = R^{-90^\circ}\left(\frac{\overrightarrow{A_i A_{i+1}}}{A_i A_{i+1}}\right), \qquad i = 1, 2, \dots, n,$$
trong đó $A_{n+1} = A_1$; $R^{-90^\circ}$ là phép quay véctơ góc quay $-90^\circ$. Khi đó:
$$\sum_{1 \le i \le n} A_i A_{i+1}\,\vec{e}_i = \overrightarrow{0}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/216/figures/fig-12-ptoleme-h2.svg' | relative_url }}" alt="Hình 2 — Định lí Con nhím cho đa giác A1...An">
  <figcaption>Hình 2</figcaption>
</figure>

**Chứng minh.** Ta có *(h.2)*:
$$\sum_{1 \le i \le n} A_i A_{i+1}\,\vec{e}_i = \sum_{1 \le i \le n} A_i A_{i+1}\, R^{-90^\circ}\left(\frac{\overrightarrow{A_i A_{i+1}}}{A_i A_{i+1}}\right) = \sum_{1 \le i \le n} R^{-90^\circ}\left(\overrightarrow{A_i A_{i+1}}\right)$$
$$= R^{-90^\circ}\left(\sum_{1 \le i \le n} \overrightarrow{A_i A_{i+1}}\right) = R^{-90^\circ}(\overrightarrow{0}) = \overrightarrow{0}.$$

#### Hệ quả 5

Trong mặt phẳng định hướng cho đa giác $A_1 A_2 \dots A_n$ nội tiếp đường tròn $(O)$ sao cho $O$ nằm trong $A_1 A_2 \dots A_n$. Khi đó:
$$\sum_{1 \le k \le n} \left\{\operatorname{tg}\left[\frac{1}{2}(OA_{k-1}, OA_k)\right] + \operatorname{tg}\left[\frac{1}{2}(OA_k, OA_{k+1})\right]\right\} \overrightarrow{OA_k} = \overrightarrow{0},$$
trong đó $A_0 = A_n$, $A_{n+1} = A_1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/216/figures/fig-13-ptoleme-h3.svg' | relative_url }}" alt="Hình 3 — Đa giác nội tiếp A1...An và đa giác ngoại tiếp B1...Bn">
  <figcaption>Hình 3</figcaption>
</figure>

**Chứng minh.** Với mỗi $k = 1, 2, \dots, n$ dựng các đường thẳng $d_k$ tiếp xúc với $(O)$ tại $A_k$ *(h.3)*. Đặt $B_k = d_k \cap d_{k+1}$ (ở đây $d_{n+1} = d_1$). Xét đa giác $B_1 B_2 \dots B_n$. Giả sử $R$ là bán kính của $(O)$, ta thấy:
$$B_{k-1} B_k = R\left\{\operatorname{tg}\left[\frac{1}{2}(OA_{k-1}, OA_k)\right] + \operatorname{tg}\left[\frac{1}{2}(OA_k, OA_{k+1})\right]\right\}$$
(ở đây $B_{n+1} = B_1$). Áp dụng bổ đề 4 cho đa giác $B_1 B_2 \dots B_n$ và hệ véctơ $\overrightarrow{OA_1}, \overrightarrow{OA_2}, \dots, \overrightarrow{OA_n}$, dễ dàng nhận được hệ quả 5.

Nhờ hệ quả 5 và phương pháp chứng minh định lí 2, ta dễ dàng chứng minh được định lí 3. Việc thực hiện chi tiết xin dành cho bạn đọc.

---

### Kiểm tra định lí 3 với trường hợp tam giác

Định lí 3 có đúng là sự tổng quát của định lí 1 hay không? Ta hãy kiểm tra điều đó *(h.4)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/216/figures/fig-14-ptoleme-h4.svg' | relative_url }}" alt="Hình 4 — Kiểm tra Định lí 3 với tam giác ABC nội tiếp">
  <figcaption>Hình 4</figcaption>
</figure>

Theo định lí 3 ta có:
$$\left\{\operatorname{tg}\left[\frac{1}{4}(OC, OB)\right] + \operatorname{tg}\left[\frac{1}{4}(OA, OC)\right]\right\} MC + \left\{\operatorname{tg}\left[\frac{1}{4}(OB, OA)\right] + \operatorname{tg}\left[\frac{1}{4}(OC, OB)\right]\right\} MB$$
$$= \left\{\operatorname{tg}\left[\frac{1}{4}(OA, OC)\right] + \operatorname{tg}\left[\frac{1}{4}(OB, OA)\right]\right\} MA$$
$$\Rightarrow \left(\operatorname{tg}\frac{C + B}{2} + \operatorname{tg}\frac{A + C}{2}\right) MC + \left(\operatorname{tg}\frac{B + A}{2} + \operatorname{tg}\frac{C + B}{2}\right) MB = \left(\operatorname{tg}\frac{A + C}{2} + \operatorname{tg}\frac{B + A}{2}\right) MA.$$
Từ đó dễ dàng suy ra:
$$\sin C \cdot MC + \sin B \cdot MB = \sin A \cdot MA \Rightarrow AB \cdot MC + CA \cdot MB = BC \cdot MA.$$

Như vậy, mục tiêu ban đầu của ta đã được thực hiện. Tuy nhiên để cho hoàn chỉnh vấn đề đang xét, xin giới thiệu một định lí nữa. Nó là sự tương tự của định lí 3 cho trường hợp đa giác nội tiếp với số cạnh chẵn.

---

### Định lí 6

Trên mặt phẳng định hướng cho đa giác $A_0 A_1 \dots A_{2n-1}$ nội tiếp đường tròn $(O)$. $M$ là một điểm thuộc cung $\overset{\frown}{A_0 A_{2n-1}}$ (không chứa $A_1, \dots, A_{2n-2}$). Khi đó:
$$\left\{\operatorname{tg}\left[\frac{1}{4}(OA_{2n-1}, OA_0)\right] + \operatorname{tg}\left[\frac{1}{4}(OA_0, OA_2)\right]\right\} MA_0 + \sum_{1 \le k \le n-2} \left\{\operatorname{tg}\left[\frac{1}{4}(OA_{2k-2}, OA_{2k})\right] + \operatorname{tg}\left[\frac{1}{4}(OA_{2k}, OA_{2k+2})\right]\right\} MA_{2k}$$
$$+ \left\{\operatorname{tg}\left[\frac{1}{4}(OA_{2n-4}, OA_{2n-2})\right] + \operatorname{tg}\left[\frac{1}{4}(OA_{2n-2}, OA_1)\right]\right\} MA_{2n-2}$$
$$= \left\{\operatorname{tg}\left[\frac{1}{4}(OA_{2n-2}, OA_1)\right] + \operatorname{tg}\left[\frac{1}{4}(OA_1, OA_3)\right]\right\} MA_1 + \sum_{2 \le k \le n-1} \left\{\operatorname{tg}\left[\frac{1}{4}(OA_{2k-3}, OA_{2k-1})\right] + \operatorname{tg}\left[\frac{1}{4}(OA_{2k-1}, OA_{2k+1})\right]\right\} MA_{2k-1}$$
$$+ \left\{\operatorname{tg}\left[\frac{1}{4}(OA_{2n-3}, OA_{2n-1})\right] + \operatorname{tg}\left[\frac{1}{4}(OA_{2n-1}, OA_0)\right]\right\} MA_{2n-1}.$$

Để bạn đọc hiểu rõ ý nghĩa của định lí này xin phát biểu một hệ quả đơn giản nhất của nó:

**Hệ quả 7:** Cho hình vuông $ABCD$ nội tiếp đường tròn $(O)$. $M$ là một điểm thuộc cung $\overset{\frown}{AD}$ (không chứa $B, C$). Khi đó:
$$MA - MD = (\sqrt{2} + 1)(MB - MC).$$

Trước khi kết thúc xin nêu một câu hỏi: *Liệu có hay không các bất đẳng thức Ptôlêmê tổng quát mà các định lí 3 và 6 chỉ là trường hợp đẳng thức của chúng?* Mong bạn đọc cùng quan tâm suy nghĩ về vấn đề này.
