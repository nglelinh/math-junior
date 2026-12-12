---
layout: thtt_article
title: "Giải bài Chào IMO 2007 – Đợt 2 (Bài I-6 đến I-10)"
slug: "11-giai-bai-chao-imo-2007-dot-2"
section: "Giải bài Chào IMO 2007"
author: "Nguyễn Đăng Phất, Hồ Quang Vinh, Vũ Kim Thủy, Việt Hải, Nguyễn Khắc Minh"
issue: 358
month: "04"
year: 2007
magazine_pages: "28–30"
pages: "28–30"
lang: vi
permalink: /thtt/358/11-giai-bai-chao-imo-2007-dot-2/
---

## Bài I-6

*Cho tam giác $ABC$ vuông ở $A$. Hãy tìm tất cả các bộ sáu điểm phân biệt $(M, N, P, Q, R, S)$ thỏa mãn đồng thời các điều kiện sau:*
1) *$N, P$ nằm trên cạnh $AB$; $Q, R$ nằm trên cạnh $BC$; $S, M$ nằm trên cạnh $CA$;*
2) *$MN = PQ = RS$;*
3) *Lục giác $MNPQRS$ là một lục giác lồi nội tiếp và có ba đường chéo chính $MQ, NR, PS$ đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/358/figures/imo-i6.svg' | relative_url }}" alt="Hình bài I-6 — Tam giác vuông ABC và lục giác nội tiếp MNPQRS">
  <figcaption>Hình bài I-6</figcaption>
</figure>

**Lời giải.**
a) Giả sử ta đã tìm được một bộ sáu điểm phân biệt $(M, N, P, Q, R, S)$ thỏa mãn tất cả các điều kiện nêu trên. Gọi $L$ là điểm đồng quy của $MQ, NR$ và $PS$. Từ giả thiết của bài toán, dễ thấy rằng các tứ giác nội tiếp $MNPQ, PQRS$ và $RSMN$ đều là những hình thang cân có các đáy $MQ, PS$ và $RN$ tương ứng song song với các cạnh $AB, BC$ và $CA$ của tam giác $ABC$ (vuông ở $A$) đã cho. Từ đó ta được: $\widehat{AMN} = \widehat{SPN} = \widehat{CSR} (= \beta)$, $\widehat{ANM} = \widehat{BPQ} = \widehat{MSP} (= \gamma)$, trong đó $\beta$ và $\gamma$ lần lượt là độ lớn các góc $\widehat{B}$ và $\widehat{C}$ của tam giác vuông $ABC$ đã cho. Từ đó suy ra $PQRS$ là một hình chữ nhật. Cũng vậy, $AMLN$ là hình chữ nhật nên $AL = MN = PQ = LH$. Suy ra $L$ là trung điểm của đường cao $AH$ của tam giác $ABC$.

b) Đảo lại, qua trung điểm $L$ của đường cao $AH$ ta dựng các đường thẳng $MQ \parallel AB$, $NR \parallel AC$ và $PS \parallel BC$, trong đó các cặp điểm $N, P$; $Q, R$ và $S, M$ tương ứng nằm trên các cạnh $AB, BC$ và $CA$. Dễ dàng chứng minh được rằng $MNPQRS$ là một lục giác lồi nội tiếp, có ba đường chéo chính song song với các cạnh của tam giác $ABC$ và đồng quy ở $L$, đồng thời $MN = PQ = RS$.

c) Tóm lại, lục giác lồi $MNPQRS$ nhận được là duy nhất, thỏa mãn đầy đủ các điều kiện đặt ra của bài toán. $\square$

*Nhận xét:* Bài toán thuộc loại toán dựng hình gồm 3 phần: phân tích, cách dựng & chứng minh, biện luận. Khen ngợi các bạn trình bày chặt chẽ đầy đủ ở Phú Thọ, Hà Nội, Thái Bình, Phú Yên. — *NGUYỄN ĐĂNG PHÁT*

## Bài I-7

*Cho $k$ là một số thực thuộc khoảng $(-1; 2)$ và cho $a, b, c$ là ba số thực đôi một khác nhau. Chứng minh rằng ta có bất đẳng thức sau:*

$$\bigl(a^2 + b^2 + c^2 + k(ab + bc + ca)\bigr)\left(\frac{1}{(a-b)^2} + \frac{1}{(b-c)^2} + \frac{1}{(c-a)^2}\right) \ge \frac{9(2 - k)}{4}.$$

*Hỏi đẳng thức xảy ra khi và chỉ khi nào?*

**Lời giải.** Áp dụng bất đẳng thức $\dfrac{1}{x^2} + \dfrac{1}{y^2} \ge \dfrac{8}{(x+y)^2}$ ($x \neq 0, y \neq 0$), ta thấy

$$\frac{1}{(a-b)^2} + \frac{1}{(b-c)^2} + \frac{1}{(c-a)^2} \ge \frac{1}{(a-b)^2} + \frac{8}{((b-c)+(c-a))^2} = \frac{9}{(a-b)^2} \qquad (1).$$

Chúng ta chỉ cần chứng minh bất đẳng thức

$$a^2 + b^2 + c^2 + k(ab + bc + ca) \ge \frac{(2 - k)(a - b)^2}{4}$$

hay $(k + 2)(a + b)^2 + 4kc(a + b) + 4c^2 \ge 0$ (2).

Xét tam thức bậc hai, ẩn là $(a + b)$: $f(a + b) = (k + 2)(a + b)^2 + 4kc(a + b) + 4c^2$, ta có biệt thức $\Delta' = 4k^2 c^2 - 4c^2(k + 2) = 4(k - 2)(k + 1)c^2$. Theo giả thiết $k \in (-1; 2)$, suy ra $\Delta' \le 0$. Kết hợp với $k + 2 > 0$, ta đi đến $f(a + b) \ge 0$ với mọi $k \in (-1; 2)$. Nghĩa là bất đẳng thức (2) được chứng minh.

Từ (1) và (2) ta thấy bất đẳng thức ở đầu bài được chứng minh. Đẳng thức xảy ra khi và chỉ khi trong ba số $a, b, c$ có một số bằng $0$, hai số còn lại khác $0$ và đối nhau. $\square$

*Nhận xét:* Các bạn có lời giải tốt đến từ Hải Dương, Hà Nội, Phú Thọ, TP. Hồ Chí Minh. — *HỒ QUANG VINH*

## Bài I-8

*Hỏi có tồn tại hay không số nguyên dương $a$ sao cho trong dãy số $(a_n)$, xác định bởi $a_n = n^3 + a^3$, với mọi $n = 1, 2, 3, \dots$, thì bất kì hai số hạng liên tiếp nào cũng là hai số nguyên tố cùng nhau?*

**Lời giải.** Giả sử tồn tại số nguyên dương $a$ thỏa mãn điều kiện bài toán. Xét $n = 3a^2 + 2a$, ta có:

- $a_{n+1} = a^3 + (n + 1)^3 = (a + n + 1)[a^2 + (n + 1)^2 - a(n + 1)] \vdots (a + n + 1)$, hay

$$a_{n+1} \vdots (3a^2 + 3a + 1) \qquad (1).$$

- $a_n = n^3 + a^3 = (3a^2 + 2a)^3 + (a + 1)^3 - (a + 1)^3 + a^3 = [(3a^2 + 2a)^3 + (a + 1)^3] - (3a^2 + 3a + 1)$. Mà $[(3a^2 + 2a)^3 + (a + 1)^3] \vdots ((3a^2 + 2a) + (a + 1)) = 3a^2 + 3a + 1$, nên

$$a_n \vdots (3a^2 + 3a + 1) \qquad (2).$$

Từ (1) và (2) suy ra $(a_n, a_{n+1}) \ge 3a^2 + 3a + 1 > 1$, mâu thuẫn. Điều này chứng tỏ không có số nguyên dương $a$ nào thỏa mãn điều kiện đề bài. $\square$

*Nhận xét:* Không có nhiều bạn gửi lời giải; khen ngợi 4 bạn giải đúng và gọn ở Phú Thọ, Hòa Bình, Hà Nội, Nghệ An. — *VŨ KIM THỦY*

## Bài I-9

*Hỏi có tồn tại hay không số nguyên dương $n$ sao cho ta có thể ghi lên $n$ đỉnh $A_1, A_2, \dots, A_n$ của $n$-giác lồi $A_1 A_2 \dots A_n$ $n$ số nguyên (không nhất thiết đôi một khác nhau) để các điều kiện sau được đồng thời thỏa mãn:*
1) *Tổng của $n$ số được ghi bằng $2007$;*
2) *Với mỗi $i = 1, 2, \dots, n$, số được ghi tại đỉnh $A_i$ bằng giá trị tuyệt đối của hiệu hai số được ghi tại hai đỉnh $A_{i+1}$ và $A_{i+2}$ (quy ước $A_{n+1} \equiv A_1$ và $A_{n+2} \equiv A_2$)?*

**Lời giải** *(Theo bạn Nguyễn Khắc Tuyền, Thanh Hóa và Nguyễn Lưu Bách, Hà Nội).*

Kí hiệu $a_i$ là số ghi tại đỉnh $A_i$ ($i = 1, 2, \dots, n+2$), trong đó $a_{n+1} = a_1, a_{n+2} = a_2$. Chú ý rằng với số nguyên $a$ tùy ý thì $|a| \equiv a \pmod{2}$, do đó

$$\sum_{i=1}^n a_i = \sum_{i=1}^n |a_{i+1} - a_{i+2}| \equiv \sum_{i=1}^n (a_{i+1} - a_{i+2}) = 0 \pmod{2}.$$

Nhưng theo giả thiết thì $\displaystyle\sum_{i=1}^n a_i = 2007$ là số lẻ. Điều mâu thuẫn này chứng tỏ không tồn tại số nguyên dương $n$ thỏa mãn yêu cầu đề bài. $\square$

*Nhận xét:* Nhiều bạn giải đúng bằng cách xét bình phương tổng hoặc xét phần tử lớn nhất. Khen ngợi các bạn giải gọn ở Phú Thọ, Hà Nội, Hòa Bình, Bắc Giang, Thái Bình, Nghệ An, Đắk Lắk, TP. Hồ Chí Minh, Bà Rịa – Vũng Tàu. — *VIỆT HẢI*

## Bài I-10

*Trong mặt phẳng tọa độ, mỗi điểm có tọa độ nguyên được tô bởi một trong hai màu cho trước. Chứng minh rằng tồn tại một tập hợp gồm vô số điểm có tọa độ nguyên là một hình có tâm đối xứng và đồng thời tất cả các điểm thuộc tập hợp đó được tô bởi cùng một màu.*

**Lời giải.** Ta quy ước, khi nói tới điểm ta hiểu đó là điểm có tọa độ nguyên. Hiển nhiên, yêu cầu chứng minh của bài toán tương đương với yêu cầu chứng minh tồn tại một phép đối xứng tâm biến vô hạn các điểm cùng màu thành chính các điểm đó. Ta sẽ chứng minh điều vừa nêu bằng phương pháp phản chứng.

Thật vậy, giả sử ngược lại, bất kì phép đối xứng tâm nào cũng làm đổi màu tất cả các điểm, có thể trừ ra một số hữu hạn điểm mà ta sẽ gọi là *điểm đặc biệt*.

Xét phép đối xứng $Đ_1$ tâm $O_1$ và phép đối xứng $Đ_2$ tâm $O_2$. Xét hai đường thẳng $l_1$ và $l_2$ mà $l_1 \parallel l_2$, $Đ_1(l_1) = Đ_2(l_1) = l_2$ và tất cả các điểm đặc biệt của $Đ_1, Đ_2$ đều nằm trong dải $L$ giới hạn bởi $l_1$ và $l_2$. Khi đó, phép biến hình tích $Đ_1 \circ Đ_2$ là một phép tịnh tiến biến mỗi điểm nằm ngoài dải $L$ thành điểm cùng màu với nó. Từ đó suy ra phép đối xứng tâm $X$, với $X$ là một điểm tùy ý nằm ngoài dải $L$, sẽ biến mỗi điểm $Y$ mà vectơ $\overrightarrow{XY} = 2k\cdot\overrightarrow{O_1 O_2}$, $k \in \mathbb{Z}$, thành điểm cùng màu với nó. Mâu thuẫn nhận được cho ta điều cần chứng minh. $\square$

*Nhận xét:* Tòa soạn nhận được lời giải của ba bạn gửi tới, đều có ý tưởng tương tự nhưng chưa chuyển đổi gọn cách phát biểu yêu cầu nên còn dài và chưa chính xác. — *NGUYỄN KHẮC MINH*
