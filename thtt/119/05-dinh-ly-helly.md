---
layout: thtt_article
title: "Định lý Helly"
slug: "05-dinh-ly-helly"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Bùi Văn Thanh"
issue: 119
month: "5–6"
year: 1981
magazine_pages: "12–15"
lang: vi
permalink: /thtt/119/05-dinh-ly-helly/
---

**1.** Trong số các đề thi vô địch toán toàn Ba Lan năm 1959 – 1960 có bài toán sau đây:

**Bài toán 1.** Cho $n$ đoạn thẳng trong mặt phẳng. Giả sử rằng trong số này bất kỳ ba đoạn nào cũng cắt nhau tại một điểm chung. Chứng minh rằng cả $n$ đoạn đã cho cũng cắt nhau tại một điểm chung.

Để giải bài toán này ta hãy bắt đầu từ nhận xét đơn giản sau đây:

**Mệnh đề 1.** Trên một đường thẳng cố định lấy $n$ đoạn thẳng $I_1, I_2, \dots, I_n$ sao cho bất kỳ hai đoạn cũng có một điểm chung. Khi đó tất cả các đoạn thẳng đã cho cũng có ít nhất một điểm chung.

Chứng minh mệnh đề 1 khá đơn giản. Ta hãy xem đường thẳng cho trước như là trục số. Khi đó đầu mút của các đoạn $I_i$ được biểu diễn bằng cặp số $(a_i, b_i)$, $i = 1, \dots, n$, $a_i \le b_i$, $i = 1, \dots, n$. Vì bất kỳ hai đoạn $I_i$ và $I_j$ đều có một điểm chung nên $a_i \le b_j$ với mọi $i, j = 1, \dots, n$. Ký hiệu $a$ là số lớn nhất trong các số $a_1, a_2, \dots, a_n$ và $b$ là số nhỏ nhất trong các số $b_1, b_2, \dots, b_n$ ($a = \max a_i$, $b = \min b_i$) thì $a \le b$ (có thể $a < b$). Mọi điểm nằm giữa $a$ và $b$ là điểm chung của tất cả đoạn $I_i$, $i = 1, \dots, n$ (nếu $a = b$ thì điểm đó là điểm chung) vì $a_i \le a \le b_i$, $a_i \le b \le b_i$, $i = 1, 2, \dots, n$.

Trở lại bài toán 1, ta giả thiết rằng trong số $n$ đoạn thẳng đã cho có hai đoạn không nằm trên một đường thẳng. Khi đó chúng cắt nhau tại một điểm $A$ duy nhất. Theo giả thiết thì bất kỳ đoạn thẳng thứ ba nào cũng đều cắt hai đoạn trên tại $A$. Vậy $A$ là điểm chung duy nhất của $n$ đoạn thẳng đã cho. Ngoài ra nếu không có hai đoạn cắt nhau tại một điểm duy nhất thì tất cả $n$ đoạn đã cho sẽ nằm trên một đường thẳng. Do mệnh đề 1 ta lại thấy rằng chúng cũng cắt nhau tại một điểm chung (có thể không duy nhất).

**2.** Sử dụng mệnh đề 1 ta cũng giải quyết được bài toán sau.

**Bài toán 2.** Cho $n$ đoạn thẳng $I_1, I_2, \dots, I_n$ song song trên mặt phẳng. Giả thiết rằng qua hai đoạn thẳng bất kỳ trong số này đều có ít nhất một đường thẳng cắt vuông góc hai đoạn đó. Chứng tỏ rằng có ít nhất một đường thẳng cắt vuông góc mọi đoạn $I_1, I_2, \dots, I_n$.

Để chứng minh ta hãy kẻ một đường thẳng $l$ song song với các đoạn thẳng đã cho. Gọi $I'_i$ là hình chiếu vuông góc của $I_i$ trên $l$. Từ giả thiết ta suy ra bất kỳ hai đoạn $I'_i$ và $I'_j$ nào cũng đều có điểm chung. Vì vậy theo mệnh đề 1 các đoạn $I'_1, I'_2, \dots, I'_n$ có ít nhất một điểm chung. Điều này chứng tỏ có một đường thẳng cắt vuông góc tất cả các đoạn $I_1, \dots, I_n$.

**Bài toán 2'.** Cho $n$ đoạn thẳng $I_1, I_2, \dots, I_n$ song song trong mặt phẳng. Giả sử qua hai đoạn $I_i$ và $I_j$ nào cũng có ít nhất một đường thẳng cắt cả hai theo một góc $\alpha$. Chứng minh khi đó tồn tại một đường thẳng cắt mọi đoạn $I_1, I_2, \dots, I_n$ theo góc $\alpha$.

Phép chứng minh hoàn toàn tương tự như trên. Chỉ khác ở đây các đoạn $I'_i$ là hình chiếu của $I_i$ trên $l$ theo hướng hợp với $l$ một góc $\alpha$.

**3.** Ta hãy mở rộng mệnh đề 1 một chút. Trên mặt phẳng, tương ứng với đoạn thẳng trên đường thẳng có thể là đoạn thẳng, hình vuông, hình tròn. Mệnh đề 2 sau đây là một dạng tương tự của mệnh đề 1.

**Mệnh đề 2.** Trên mặt phẳng cho $n$ hình tròn. Giả thiết trong số này bất kỳ ba hình tròn nào cũng có ít nhất một điểm chung. Khi đó tất cả $n$ hình tròn đã cho có ít nhất một điểm chung.

Một điểm cần lưu ý là trong mệnh đề 2 ta xét *hình tròn* chứ không phải *đường tròn*! Mặt khác nếu ta chỉ giả thiết mọi cặp *hai* hình tròn có điểm chung thôi thì mệnh đề không đúng. Các bạn dễ lấy được phản thí dụ.

Trước khi chứng minh mệnh đề 2, ta có nhận xét sau. Cho bốn điểm $A, B, C, D$ trong mặt phẳng. Khi đó chỉ có hai trường hợp xảy ra: hoặc một trong bốn điểm nằm bên trong tam giác do ba điểm kia tạo thành, hoặc có thể chia bốn điểm đã cho thành hai cặp điểm sao cho hai đoạn thẳng nối mỗi cặp cắt nhau (Hình 1). Các bạn hãy tự kiểm chứng điều này.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/119/figures/fig-05-h1.svg' | relative_url }}" alt="Hình 1: Hai vị trí tương đối của bốn điểm A, B, C, D trong mặt phẳng">
  <figcaption>Hình 1</figcaption>
</figure>

Bây giờ ta chứng minh Mệnh đề 2 bằng qui nạp. Cụ thể ta sẽ chứng tỏ trong số $n$ hình tròn đã cho, bất kỳ $k$ hình nào cũng đều có điểm chung ($3 \le k \le n$).

Với $k = 3$ điều này có theo giả thiết. Giả sử mệnh đề đã đúng với $k = m - 1$. Ta sẽ chứng minh mệnh đề đúng cho $k = m$. Trong số $n$ hình tròn đã cho ta lấy $m$ hình tròn $S_1, S_2, \dots, S_m$. Từ $m$ hình tròn này ta hãy chọn bốn bộ hình tròn sau:

- $S_2, S_3, \dots, S_m$
- $S_1, S_3, S_4, \dots, S_m$
- $S_1, S_2, S_4, S_5, \dots, S_m$
- $S_1, S_2, S_3, S_5, \dots, S_m$.

(Bộ thứ $i$ gồm tất cả các hình tròn $S_j$, $j = 1, \dots, m$ trừ $j = i$. Mỗi bộ gồm $m - 1$ hình tròn). Theo giả thiết qui nạp mỗi bộ này có ít nhất một điểm chung. Ta hãy ký hiệu các điểm chung là $A_1, A_2, A_3, A_4$ ($A_i$ là điểm chung của $S_j$, $j = 1, \dots, m$, $j \ne i$, $i = 1, 2, 3, 4$). Nếu bốn điểm này khác nhau thì có thể xảy ra hai trường hợp như ở hình 1a và 1b. Ta xét trường hợp 1a: $A_1$ nằm trong tam giác $A_2A_3A_4$. Vì $A_2, A_3, A_4$ nằm trong $S_1$ nên cả tam giác $A_2A_3A_4$ nằm trong hình tròn $S_1$. Suy ra $A_1$ nằm trong $S_1$. Mặt khác $A_1$ là điểm chung của $S_2, S_3, \dots, S_m$. Vậy $A_1$ là điểm chung của $m$ hình tròn $S_1, S_2, \dots, S_m$.

Trong trường hợp 1b bốn điểm $A_1, A_2, A_3, A_4$ có thể tách làm hai cặp, chẳng hạn $A_1, A_2$ và $A_3, A_4$, trong đó các đoạn thẳng $A_1A_2$ và $A_3A_4$ cắt nhau tại điểm $I$. Theo cách chọn $A_1, A_2$ nằm trong các hình tròn $S_3, S_4, \dots, S_m$ nên cả đoạn $A_1A_2$ nằm trong $S_3, S_4, \dots, S_m$. Vậy điểm $I$ là điểm chung của các hình tròn $S_3, S_4, \dots, S_m$. Tương tự điểm $I$ là điểm chung của $S_1, S_2$. Vậy $I$ là điểm chung của $m$ hình tròn $S_1, S_2, \dots, S_m$.

Trường hợp trong số bốn điểm $A_1, A_2, A_3, A_4$ có các điểm trùng nhau ta cũng lập luận tương tự. Vậy điều khẳng định đúng cho $k = m$ (đ.p.c.m).

Nếu bạn nào chú ý một chút thì thấy rằng phép chứng minh trên sử dụng rất ít tính chất của hình tròn. Điều duy nhất cần ở đây là nếu có hai điểm $A$ và $B$ thuộc hình tròn $S$ nào đó thì cả đoạn $AB$ cũng thuộc hình tròn $S$. (Do đó nếu có ba điểm $A, B, C$ thuộc $S$ thì cả tam giác $ABC$ cũng thuộc $S$). Rất nhiều hình có tính chất này, chẳng hạn hình vuông, tam giác, hình bình hành, đa giác đều hay đoạn thẳng, đường thẳng, nửa mặt phẳng đều có tính chất trên. Ta hãy gọi hình $S$ là một hình *lồi* nếu với hai điểm $A, B$ thuộc $S$ thì cả đoạn $AB$ cũng thuộc $S$. Theo nhận xét trên, mệnh đề 2 có thể phát biểu cho $n$ hình lồi:

**Định lý H.** *Trên mặt phẳng cho $n$ hình lồi tùy ý. Nếu trong số này ba hình bất kỳ đều có ít nhất một điểm chung thì tất cả $n$ hình lồi cho trước đều có ít nhất một điểm chung.*

**4.** Bây giờ ta hãy áp dụng định lý H để giải các bài toán sau:

**Bài toán 3.** Cho $n$ đoạn thẳng $I_1, I_2, \dots, I_n$ song song trên mặt phẳng. Giả sử với bất kỳ ba đoạn nào cũng có ít nhất một đường thẳng cắt chúng. Chứng minh rằng khi đó có ít nhất một đường thẳng cắt tất cả $n$ đoạn đã cho.

Hãy chú ý rằng nếu chỉ đòi hỏi có đường thẳng cắt *hai* đoạn bất kỳ thì bài toán không đúng nữa. Các bạn hãy cho phản ví dụ!

Để chứng minh ta hãy chọn một hệ tọa độ vuông góc sao cho các đoạn $I_1, I_2, \dots, I_n$ song song với trục tung. Nếu các đoạn thẳng đã cho cùng nằm trên một đường thẳng thì bài toán là hiển nhiên; do đó ta hãy giả sử chúng nằm trên những đường thẳng song song khác nhau. Mỗi đường thẳng cắt các đoạn $I_i$ không song song với trục tung, do đó được xác định bằng hai tham số: hệ số góc $a$ và tọa độ điểm cắt trục tung $b$. Với mỗi đoạn $I_i$ ta xét tất cả các đường thẳng cắt $I_i$, mỗi đường thẳng ứng với một cặp $(a, b)$. Nếu biểu diễn các điểm $(a, b)$ trên một hệ tọa độ vuông góc khác ta sẽ được một dải $U_i$ là phần mặt phẳng nằm giữa hai đường thẳng song song. Dải này là một hình lồi. Ứng với mỗi đoạn $I_i$ có một hình lồi $U_i$, $i = 1, \dots, n$. Từ giả thiết suy ra ba hình $U_i, U_j, U_k$ bất kỳ đều có điểm chung. Theo định lý H toàn bộ $n$ hình $U_i$, $i = 1, 2, \dots, n$ có ít nhất một điểm chung $(a, b)$ nào đấy. Các số $a$ và $b$ chính là hệ số góc và tọa độ điểm cắt trục tung của đường thẳng cắt mọi đoạn $I_i$, $i = 1, 2, \dots, n$.

**Bài toán 4.** Cho $n$ hình tròn trong mặt phẳng. Giả sử trong số đó với ba hình bất kỳ có ít nhất một hình tròn bán kính $r$ cắt tất cả ba hình. Chứng minh rằng có ít nhất một hình tròn bán kính $r$ cắt tất cả $n$ hình tròn đã cho.

Để giải bài toán 4 ta ký hiệu $S_i$ là hình tròn tâm $A_i$ bán kính $r_i$, $i = 1, 2, \dots, n$. Tâm của những hình tròn bán kính $r$ và cắt hình tròn $S_i$ tạo thành một hình tròn $O_i$ có tâm là $A_i$ và bán kính $r_i + r$, $i = 1, 2, \dots, n$. Từ giả thiết với ba hình $S_i, S_j, S_k$ có một hình tròn bán kính $r$ cắt cả ba hình đó, suy ra các hình tròn $O_i, O_j, O_k$ có ít nhất một điểm chung. Theo định lý H, $n$ hình tròn $O_1, O_2, \dots, O_n$ có ít nhất một điểm chung. Điểm chung này là tâm của hình tròn bán kính $r$ cắt $S_1, S_2, \dots, S_n$.

Nếu thay giả thiết có hình tròn bán kính $r$ cắt $3$ hình tròn tùy ý bằng giả thiết có hình tròn bán kính $r$ nằm trong (hoặc chứa) ba hình tròn tùy ý thì bài toán vẫn đúng tức là có ít nhất một hình tròn bán kính $r$ nằm trong (hoặc chứa) cả $n$ hình tròn cho trước. Các bạn hãy tự giải với các giả thiết mới này.

**Bài toán 5.** Trong mặt phẳng cho $n$ điểm $A_1, A_2, \dots, A_n$ trong đó khoảng cách giữa các điểm nhỏ hơn hoặc bằng $2$. Chứng minh rằng khi đó các điểm $A_1, A_2, \dots, A_n$ nằm trong một hình tròn bán kính $2/\sqrt{3}$.

Trường hợp $n = 1, 2$ là hiển nhiên. Ta chứng minh cho $n = 3$. Giả sử khoảng cách giữa ba điểm $A_1, A_2, A_3$ nhỏ hơn hoặc bằng $2$. Ta chọn hai điểm có khoảng cách xa nhất, giả sử đó là $A_1, A_2$. Lấy $A_1$ và $A_2$ làm tâm vẽ các đường tròn bán kính bằng độ dài $A_1A_2$. Hai đường tròn này cắt nhau tại $B$ và $B'$. Giả sử $A_3$ nằm ở phía trên $A_1A_2$. Khi đó theo giả thiết $A_3$ nằm trong hình giới hạn bởi $A_1A_2$ và hai cung $A_1B$ và $A_2B$. Nhưng hình đó lại nằm trong hình tròn ngoại tiếp tam giác $A_1A_2B$ có bán kính bằng $d/\sqrt{3}$ ($d$ là độ dài $A_1A_2$). Nhưng $d \le 2$ nên $A_1, A_2, A_3$ nằm trong hình tròn có bán kính $\le 2/\sqrt{3}$.

Bây giờ ta xét $n$ điểm $A_1, A_2, \dots, A_n$ thỏa mãn giả thiết bài toán. Ta vẽ hình tròn $S_i$ tâm $A_i$ bán kính $2/\sqrt{3}$, $i = 1, 2, \dots, n$. Theo trường hợp $n = 3$ vừa chứng minh ba điểm bất kỳ $A_i, A_j, A_k$ nằm trong hình tròn $O_{ijk}$ bán kính $2/\sqrt{3}$. Vì vậy ba hình tròn tùy ý $S_i, S_j, S_k$ có ít nhất một điểm chung (chẳng hạn đó là tâm hình tròn $O_{ijk}$). Theo định lý H các hình tròn $S_1, S_2, \dots, S_n$ có ít nhất một điểm chung. Điểm đó chính là tâm hình tròn bán kính $2/\sqrt{3}$ chứa mọi điểm đã cho $A_1, A_2, \dots, A_n$.

Cuối cùng ta hãy giải một bài toán thi vô địch Hung-ga-ri.

**Bài toán 6.** Cho bốn nửa mặt phẳng và giả sử rằng chúng phủ hết cả mặt phẳng. Hãy chứng minh rằng có thể chọn trong số đó ba nửa mặt phẳng sao cho chúng vẫn phủ hết mặt phẳng.

Ta hãy ký hiệu bốn nửa mặt phẳng đã cho là $P_1, P_2, P_3, P_4$ đồng thời ký hiệu $P'_i$ là nửa mặt phẳng bù của $P_i$ kể cả đường thẳng biên $i = 1, 2, 3, 4$. Theo giả thiết thì mỗi điểm $A$ trên mặt phẳng nằm trong một số các nửa mặt phẳng $P_i$, $i = 1, 2, 3, 4$. Vì vậy $P'_1, P'_2, P'_3, P'_4$ không có điểm chung. Theo định lý H thì tồn tại ba trong số các nửa mặt phẳng $P'_1, P'_2, P'_3, P'_4$ sao cho chúng cũng không có điểm chung. Giả sử đó là $P'_1, P'_2$ và $P'_3$. Vậy $P_1, P_2$ và $P_3$ là ba nửa mặt phẳng vẫn còn phủ cả mặt phẳng.

**5.** Các bạn thân mến! Chúng ta vừa xét một số bài toán thoạt đầu thấy khó, song giải được dễ dàng nhờ định lý H. Áp dụng định lý đó các bạn có thể giải được nhiều bài toán thú vị khác. Để kết thúc xin có nhận xét thêm là định lý H là trường hợp đặc biệt của định lý Helly do nhà Toán học Áo E. Helly chứng minh năm 1913. Điều thú vị là *giả thiết chỉ đòi hỏi các hình lồi* nên ta có thể tự phát biểu các bài toán cho những hình lồi trong không gian. Nào, xin mời các bạn thử làm việc đó!
