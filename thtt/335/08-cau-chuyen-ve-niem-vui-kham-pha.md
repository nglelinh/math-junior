---
layout: thtt_article
title: "Câu chuyện về niềm vui khám phá"
slug: "08-cau-chuyen-ve-niem-vui-kham-pha"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Lưu Xuân Tình (GV trường THPT Lam Sơn, Thanh Hóa)"
issue: 335
month: "05"
year: 2005
magazine_pages: "12–13"
pages: "12–13"
lang: vi
permalink: /thtt/335/08-cau-chuyen-ve-niem-vui-kham-pha/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/335/photos/banner-tim-hieu-sau.webp' | relative_url }}" alt="Chuyên mục Tìm hiểu sâu thêm toán học sơ cấp">
</figure>

Tìm được lời giải một bài toán (đặc biệt là một bài toán khó) thật là tuyệt vời, tuy nhiên đôi khi chỉ dừng lại ở đó thì niềm vui chưa trọn vẹn. Còn biết bao điều ẩn dấu trong bài toán nếu ta biết khai thác, tìm tòi, khái quát hóa, tương tự hóa... Khi đó sẽ tìm ra nhiều điều mới lạ và niềm vui khám phá càng trọn vẹn hơn.

Tình cờ tôi đọc trong một tạp chí có giới thiệu bài toán của tác giả Paul Erdős (nhưng không đưa ra lời giải):

> *Cho tam giác $ABC$ nội tiếp đường tròn tâm $O$ bán kính $R$, lấy điểm $P$ trong tam giác đó, chứng minh rằng $PA \cdot PB \cdot PC < \dfrac{32R^3}{27}$.*

Tất nhiên, như mọi bạn trẻ yêu toán tôi đi tìm cách chứng minh..., Và xin được bắt đầu câu chuyện bằng cách đưa thêm một mệnh đề phụ.

### Bài toán 1

*Cho tam giác $ABC$ nội tiếp đường tròn tâm $O$ bán kính $R$ và điểm $P$ bất kì nằm trong tam giác $ABC$. Chứng minh rằng:*
1. $PA \cdot PB < R^2 - OP^2$ với $P$ nằm trong $\triangle ABO$.
2. $PA \cdot PB \cdot PC < \dfrac{32R^3}{27}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/335/figures/kham-pha-hinh-1.svg' | relative_url }}" alt="Hình 1 — Tam giác ABC nội tiếp (O) và điểm P">
  <figcaption>Hình 1</figcaption>
</figure>

**Chứng minh (h. 1).** Kéo dài $BP$ đến cắt đường tròn tại điểm thứ hai $Q$ (với $P$ khác $O, A$ và có thể $P$ thuộc $OA$), ta có $\widehat{PAQ} \ge \widehat{OAQ} = \widehat{OQA} > \widehat{PQA}$, nên trong $\triangle APQ$ có $PQ > PA$, suy ra $PQ \cdot PB > PA \cdot PB$, mặt khác $PQ \cdot PB = R^2 - OP^2$.

Vậy $PA \cdot PB < R^2 - OP^2$. Câu (1) được chứng minh xong.

Chú ý rằng nếu $P$ trùng với $O$ thì $PA \cdot PB = R^2$ và $PA \cdot PB \cdot PC = R^3 < \dfrac{32R^3}{27}$.

Nhưng bài toán cần giải quyết lại có biểu thức $PA \cdot PB \cdot PC$. Bây giờ xét thêm điểm $C$, nhưng yêu cầu điểm $P$ (khác $O$) thuộc một trong các tam giác $OAB, OBC, OCA$. Giả sử điểm $P$ thuộc $\triangle OAB$ thì từ kết quả câu (1), ta có:
$$PA \cdot PB \cdot PC < (R^2 - OP^2) \cdot PC \le (R^2 - OP^2)(OP + OC) = (R^2 - OP^2)(OP + R). \tag{1}$$
Mặt khác sử dụng BĐT Cô-si có:
$$(2R - 2OP)(R + OP)^2 = (2R - 2OP)(R + OP)(R + OP) \le \left(\frac{2R - 2OP + 2R + 2OP}{3}\right)^3 = \frac{64R^3}{27}.$$
Do đó:
$$(R^2 - OP^2)(R + OP) \le \frac{32R^3}{27}. \tag{2}$$
Từ (1) và (2) có $PA \cdot PB \cdot PC < \dfrac{32R^3}{27}$. Bài toán được chứng minh.

Nếu dừng ở đây ta đã có một niềm vui nho nhỏ là giải được bài toán trên (điều đó cũng đáng tự hào lắm chứ!). Nhưng chắc các bạn cũng như tôi sẽ không dừng lại ở đó và suy nghĩ: Nếu khái quát bài toán trên từ tam giác thành đa giác thì sẽ như thế nào? Dưới đây là câu trả lời.

### Bài toán 2

*Cho đa giác lồi $A_1 A_2 \dots A_n$ ($n \ge 3$) nội tiếp trong đường tròn tâm $O$ bán kính $R$ và điểm $P$ bất kì nằm trong đa giác đó. Chứng minh rằng:*
$$\prod_{i=1}^{n} PA_i < \left(\frac{2}{n}\right)^n (n - 1)^{n-1} R^n. \tag{*}$$

**Chứng minh.** Dễ thấy nếu $P$ trùng với tâm $O$ thì bất đẳng thức $(*)$ trở thành:
$$\left(\frac{2}{n}\right)^n (n - 1)^{n-1} > 1 \Leftrightarrow \left(\frac{2n - 2}{n}\right)^n > n - 1. \tag{3}$$
Với $n = 3$ thì (3) đúng. Với $n \ge 4$ thì dễ chứng minh được $\left(\dfrac{2n - 2}{n}\right)^n \ge \left(\dfrac{3}{2}\right)^n > n - 1$ nên (3) đúng.

Giả sử $P$ khác điểm $O$. Do điểm $P$ nằm trong đa giác nên tồn tại chỉ số $k$ sao cho điểm $P$ thuộc miền tam giác $A_k O A_{k+1}$, không mất tính tổng quát giả sử $k = 1$. Áp dụng bài toán 1, ta có $PA_1 \cdot PA_2 < R^2 - x^2$, với $x = OP$. Mặt khác $PA_i < PO + OA_i = x + R$ ($i = 3, 4, \dots, n$) nên:
$$\prod_{i=1}^{n} PA_i < (R^2 - x^2)(R + x)^{n-2} = (R - x)(R + x)^{n-1}.$$
Sử dụng BĐT Cô-si ta có:
$$(R - x)(R + x)^{n-1} = (n - 1)^{n-1} (R - x)\left(\frac{R + x}{n - 1}\right)^{n-1} \le (n - 1)^{n-1}\left(\frac{R - x + R + x}{n}\right)^n = (n - 1)^{n-1}\left(\frac{2}{n}\right)^n R^n.$$
Vậy $\displaystyle\prod_{i=1}^{n} PA_i < \left(\frac{2}{n}\right)^n (n - 1)^{n-1} R^n$. Bài toán 2 đã được chứng minh xong.

Một ý nghĩ táo bạo là liệu mở rộng ra không gian thì sao? Hoàn toàn tương tự ta cũng có bài toán trong không gian như sau:

### Bài toán 3

*Cho khối đa diện lồi $A_1 A_2 \dots A_n$ ($n \ge 4$) nội tiếp trong mặt cầu tâm $O$ bán kính $R$ và một điểm $P$ nằm trong khối đa diện đó. Chứng minh rằng:*
$$\prod_{i=1}^{n} PA_i < 4\left(\frac{2}{n - 1}\right)^{n-1} (n - 2)^{n-2} R^n. \tag{**}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/335/figures/kham-pha-hinh-2.svg' | relative_url }}" alt="Hình 2 — Hình chóp O.A1A2... và điểm P trong không gian">
  <figcaption>Hình 2</figcaption>
</figure>

**Chứng minh (h. 2).** Nếu $P$ trùng với tâm $O$, chứng minh tương tự bài toán 2 thì BĐT $(**)$ đúng. Giả sử $P$ khác điểm $O$, chia khối đa diện thành các hình chóp đỉnh $O$, đáy là các mặt của khối đa diện đã cho. Vì điểm $P$ nằm trong khối đa diện, nên $P$ phải thuộc một trong các hình chóp đã được chia.

Giả sử $P$ nằm trong hình chóp $O A_1 A_2 \dots A_k$. Do khối đa diện nội tiếp mặt cầu, nên đa giác $A_1 A_2 \dots A_k$ nội tiếp trong đường tròn $(O_1; R_1)$. Ta có $OO_1 \perp \text{mp}(A_1 A_2 \dots A_k)$. Gọi $P_1$ là giao điểm của đường thẳng $OP$ với $\text{mp}(A_1 A_2 \dots A_k)$. Vì điểm $P$ nằm trong hình chóp $O A_1 A_2 \dots A_k$ nên điểm $P_1$ thuộc đa giác $A_1 A_2 \dots A_k$. Suy ra tồn tại chỉ số $i$ sao cho điểm $P_1$ thuộc $\triangle O_1 A_i A_{i+1}$, không mất tính tổng quát giả sử $P_1$ nằm trong $\triangle O_1 A_1 A_2$. Đặt $OP = x$, $O_1 P_1 = x_1$, ta có:
$$R^2 - R_1^2 = A_1 O^2 - A_1 O_1^2 = OO_1^2 = OP_1^2 - O_1 P_1^2 \ge OP^2 - O_1 P_1^2.$$
Vậy:
$$R^2 - x^2 \ge R_1^2 - x_1^2. \tag{4}$$
Lại có $A_1 P \le A_1 P_1 + P_1 P = A_1 P_1 + OP_1 - OP < A_1 P_1 + R - x$, tương tự $A_2 P < A_2 P_1 + R - x$. Từ đó suy ra:
$$A_1 P \cdot A_2 P < (A_1 P_1 + R - x)(A_2 P_1 + R - x) = A_1 P_1 \cdot A_2 P_1 + (R - x)(A_1 P_1 + A_2 P_1) + (R - x)^2. \tag{5}$$
Do điểm $P_1$ nằm trong $\triangle O_1 A_1 A_2$ nên $\widehat{A_1 P_1 A_2} \ge \widehat{A_1 O_1 A_2}$. Lấy điểm $B$ trên tia đối của tia $P_1 A_2$ sao cho $A_1 P_1 = P_1 B$, khi đó $\triangle P_1 A_1 B$ cân tại $P_1$, suy ra $\widehat{A_1 B A_2} = \dfrac{1}{2}\widehat{A_1 P_1 A_2} \ge \dfrac{1}{2}\widehat{A_1 O_1 A_2}$. Điều này chứng tỏ rằng điểm $B$ nằm trong đường tròn $(O_1)$, nên $A_2 B \le 2R_1$. Hơn nữa, ta có:
$$A_1 P_1 + P_1 A_2 = A_2 B \le 2R_1 < 2R \tag{6}$$
và sử dụng bài toán 1 thì:
$$A_1 P_1 \cdot P_1 A_2 < R_1^2 - x_1^2 \le R^2 - x^2. \tag{7}$$
Thay (4), (6), (7) vào (5) ta được:
$$PA_1 \cdot PA_2 < (R^2 - x^2) + (R - x)2R + (R - x)^2 = 4R(R - x).$$
Ta có $PA_i < OA_i + OP = R + x$ với mọi $i \ge 3$. Suy ra:
$$\prod_{i=1}^{n} PA_i < (R + x)^{n-2} \cdot 4R(R - x).$$
Áp dụng BĐT Cô-si cho $(n - 1)$ số trong đó $(n - 2)$ số $\dfrac{R + x}{n - 2}$ và số $R - x$, ta được:
$$(R - x)\left(\frac{R + x}{n - 2}\right)^{n-2} \le \left(\frac{2R}{n - 1}\right)^{n-1}.$$
Vậy $\displaystyle\prod_{i=1}^{n} PA_i < 4\left(\frac{2}{n - 1}\right)^{n-1} (n - 2)^{n-2} R^n$. Bài toán 3 được chứng minh.

Cuối cùng để kết thúc bài viết, còn một điều băn khoăn là các BĐT trên đánh giá còn chưa thật chặt, mong các bạn đã đọc bài viết này tiếp tục đánh giá cho tốt hơn.
