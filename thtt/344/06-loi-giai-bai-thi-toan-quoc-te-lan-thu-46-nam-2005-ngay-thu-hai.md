---
layout: thtt_article
title: "Lời giải bài thi Toán Quốc tế lần thứ 46 năm 2005 (Ngày thứ hai)"
slug: "06-loi-giai-bai-thi-toan-quoc-te-lan-thu-46-nam-2005-ngay-thu-hai"
section: "Olympic Quốc tế"
author: "Vũ Đình Hòa (GV trường ĐHSP Hà Nội)"
issue: 344
month: "02"
year: 2006
magazine_pages: "9–10"
pages: "9–10"
lang: vi
permalink: /thtt/344/06-loi-giai-bai-thi-toan-quoc-te-lan-thu-46-nam-2005-ngay-thu-hai/
---

*(Tiếp theo kì trước)*

### NGÀY THỨ HAI

#### Bài 4

*Xét dãy số $a_1, a_2, \ldots$ được xác định như sau: $a_n = 2^n + 3^n + 6^n - 1$ ($n = 1, 2, \ldots$). Tìm tất cả các số nguyên dương nguyên tố cùng nhau với mọi số hạng của dãy số trên.*

**Lời giải.** Ta khẳng định số $1$ là số cần tìm duy nhất. Ta chỉ cần chứng minh rằng mỗi số nguyên tố $p$ là ước của một số hạng $a_n$ nào đó là đủ. Khẳng định đúng cho $p = 2$ và $p = 3$ vì $a_2 = 48$.

Xét một số nguyên tố $p > 3$ bất kì. Theo định lí Fermat nhỏ, số dư của $2^{p-1}, 3^{p-1}$ và $6^{p-1}$ trong phép chia cho $p$ đều là $1$. Suy ra số dư của tổng $3 \cdot 2^{p-1} + 2 \cdot 3^{p-1} + 6^{p-1}$ trong phép chia cho $p$ là $3 + 2 + 1 = 6$. Do đó tổng $6 \cdot 2^{p-2} + 6 \cdot 3^{p-2} + 6 \cdot 6^{p-2}$ có số dư $6$ trong phép chia cho $p$. Suy ra $a_{p-2} = 2^{p-2} + 3^{p-2} + 6^{p-2} - 1$ chia hết cho $p$, bài toán được chứng minh.

#### Bài 5

*Cho $ABCD$ là một tứ giác lồi có các cạnh $BC$ và $AD$ bằng nhau và không song song với nhau. $E$ và $F$ lần lượt là các điểm nằm ở phần trong các cạnh $BC$ và $AD$ sao cho $BE = DF$. Các đường thẳng $AC$ và $BD$ cắt nhau tại $P$, các đường thẳng $BD$ và $EF$ cắt nhau tại $Q$, các đường thẳng $EF$ và $AC$ cắt nhau tại $R$. Chứng minh rằng khi $E$ và $F$ thay đổi, đường tròn ngoại tiếp tam giác $PQR$ luôn đi qua một điểm cố định thứ hai khác $P$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/344/figures/imo-2005-bai-5.svg' | relative_url }}" alt="Hình vẽ lời giải Bài 5 IMO 2005">
  <figcaption>Hình vẽ Bài 5 — IMO 2005</figcaption>
</figure>

**Lời giải.** *(Lời giải của tác giả).* Ta có hai bổ đề quen biết sau (bạn đọc tự chứng minh như bài tập):

- *Bổ đề 1 (Điểm Miquel).* Tứ giác lồi $ABCD$ có giao điểm các cặp cạnh đối diện là $E$ và $F$. Khi đó bốn đường tròn ngoại tiếp các tam giác $ABF, ADE, DCF$ và $BCE$ đồng quy.
- *Bổ đề 2.* Trong một phép quay tâm $O$, góc quay $\alpha$ tùy ý, điểm $X$ biến thành $X'$ và điểm $Y$ biến thành $Y'$. Khi đó $O$ nằm trên đường tròn $(PXY)$ với $P$ là giao điểm của $XX'$ và $YY'$ (suy ra từ bổ đề 1 áp dụng cho tứ giác $IY'PX$, với $I$ là giao điểm của $XY$ và $X'Y'$).

Trở lại bài toán, gọi $O$ là tâm của phép quay biến $A$ thành $C$ và $D$ thành $B$ (từ giả thiết $BC = AD$ và không song song, luôn tồn tại phép quay như vậy). Trong phép quay này $F$ biến thành $E$. Ta có $O$ nằm trên các đường tròn $(FQD)$ và $(ARF)$ theo bổ đề 2. Theo bổ đề 1, $O$ nằm trên đường tròn $(PQR)$ cố định (đpcm).

#### Bài 6

*Trong một kì thi học sinh giỏi, các thí sinh phải giải $6$ bài toán. Biết rằng với hai bài toán bất kì luôn có nhiều hơn $\dfrac{2}{5}$ số thí sinh dự thi giải được cả hai bài này. Ngoài ra, không có thí sinh nào giải được cả $6$ bài toán. Chứng minh rằng có ít nhất $2$ thí sinh sao cho mỗi người trong họ giải được đúng $5$ bài toán.*

**Lời giải.** *(Lời giải của tác giả).* Gọi các thí sinh là $C_1, C_2, \ldots, C_n$ và các bài thi là $P_1, P_2, \ldots, P_6$. Kí hiệu $a_i$ là số bài giải được của $C_i$ và $b_j$ là số thí sinh giải được bài $P_j$. Giả sử phản chứng không có đến 2 thí sinh giải đúng 5 bài; không mất tính tổng quát giả sử $a_1 = a_2 = \ldots = a_{n-1} = 4$ và $a_n = 5$.

Với mỗi bộ $(P_i, P_j, C_t)$ ($P_i \ne P_j$), đặt $\chi(P_i, P_j, C_t) = 1$ nếu $C_t$ giải được cả $P_i$ và $P_j$, ngược lại bằng $0$. Xét tổng $N = \sum \chi(P_i, P_j, C_t)$. Với mỗi cặp $P_i, P_j$ cố định, có $a_{ij} := \sum_{t=1}^n \chi(P_i, P_j, C_t) \ge \dfrac{2n + 1}{5}$, nên:

$$N \ge C_6^2 \cdot \left\lceil \frac{2n + 1}{5} \right\rceil \qquad (1)$$

(trong đó $\lceil a \rceil$ là phần nguyên trên của $a$). Mặt khác:

$$N = \sum_{t=1}^n C_{a_t}^2 = (n - 1)C_4^2 + C_5^2 = 6n + 4 \qquad (2).$$

Kết hợp (1) và (2) ta có:

$$6n + 4 \ge 15 \cdot \left\lceil \frac{2n + 1}{5} \right\rceil \qquad (3).$$

Bất đẳng thức (3) chỉ thỏa mãn khi $2n + 1$ chia hết cho $5$. Khi đó, trong các $a_{ij}$ này, chỉ có đúng một số bằng $\dfrac{2n + 1}{5} + 1$, còn các số khác bằng $\dfrac{2n + 1}{5}$ (4).

Dễ thấy $\sum b_k = \sum a_k = 4(n - 1) + 5 = 4n + 1$, suy ra tồn tại $k_1, k_2$ sao cho $b_{k_1} \le \dfrac{4n + 1}{6} \le b_{k_2}$. Do $\dfrac{4n + 1}{6}$ không nguyên nên $b_{k_1} + 1 \le b_{k_2}$.

Với mỗi $j$ cố định, xét $N_j = \sum_{i \ne j} a_{ij} = \sum_{t=1}^n b_{jt}$, với $b_{jt} = \sum_{i \ne j} \chi(P_i, P_j, C_t)$. Lưu ý $b_{jt}$ bằng $0$ nếu $C_t$ không giải được $P_j$, bằng $3$ nếu $C_t$ giải được 4 bài có $P_j$, và bằng $4$ nếu $C_n$ giải được $P_j$. Như vậy $N_j = 3b_j$ hoặc $3b_j + 1$. Mặt khác theo (4), $N_j$ bằng $5 \cdot \dfrac{2n + 1}{5} = 2n + 1$ hoặc $2n + 2$.

Từ đó ta có $2n \le 3b_t \le 2n + 2$ với mọi $t \le 6$, không thể đồng thời thỏa mãn cho $b_{k_1}$ và $b_{k_2} \ge b_{k_1} + 1$. Mâu thuẫn! Bài toán được chứng minh.

*LTS.* Tòa soạn cảm ơn các bạn ở Vĩnh Phúc, Hà Nội, Huế, Phú Yên đã gửi lời giải và lời bình cho kì thi IMO 46 (năm 2005).
